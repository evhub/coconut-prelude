#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x534f01f1

# Compiled with Coconut version 3.4.0-post_dev141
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
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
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



if TYPE_CHECKING:  #25 (line in Coconut source)
    import typing as T  #25 (line in Coconut source)
else:  #25 (line in Coconut source)
    try:  #25 (line in Coconut source)
        T = _coconut.typing  #25 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #25 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #25 (line in Coconut source)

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


if TYPE_CHECKING:  #49 (line in Coconut source)
    UNode = _coconut.TypeAliasType("UNode", 'LNode[Unit]')  # type: _coconut.typing.TypeAlias  #49 (line in Coconut source)
else:  #49 (line in Coconut source)
    UNode = _coconut_type_alias('UNode', 'LNode[Unit]', _coconut.globals())  #49 (line in Coconut source)

if TYPE_CHECKING:  #50 (line in Coconut source)
    Edge = _coconut.TypeAliasType("Edge", '(_coconut.typing.Tuple[int, int])')  # type: _coconut.typing.TypeAlias  #50 (line in Coconut source)
else:  #50 (line in Coconut source)
    Edge = _coconut_type_alias('Edge', '(_coconut.typing.Tuple[int, int])', _coconut.globals())  #50 (line in Coconut source)

if TYPE_CHECKING:  #51 (line in Coconut source)
    UEdge = _coconut.TypeAliasType("UEdge", 'LEdge[Unit]')  # type: _coconut.typing.TypeAlias  #51 (line in Coconut source)
else:  #51 (line in Coconut source)
    UEdge = _coconut_type_alias('UEdge', 'LEdge[Unit]', _coconut.globals())  #51 (line in Coconut source)

_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #52 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #52 (line in Coconut source)
if TYPE_CHECKING:  #52 (line in Coconut source)
    MContext = _coconut.TypeAliasType("MContext", 'Maybe[Context[_coconut_typevar_A_0, _coconut_typevar_B_0]]', type_params=(_coconut_typevar_A_0, _coconut_typevar_B_0,))  # type: _coconut.typing.TypeAlias  #52 (line in Coconut source)
else:  #52 (line in Coconut source)
    MContext = _coconut_type_alias('MContext', 'Maybe[Context[_coconut_typevar_A_0, _coconut_typevar_B_0]]', _coconut.globals(), None, None, (_coconut_typevar_A_0, _coconut_typevar_B_0,))  #52 (line in Coconut source)

_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #53 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #53 (line in Coconut source)
if TYPE_CHECKING:  #53 (line in Coconut source)
    Decomp = _coconut.TypeAliasType("Decomp", '(_coconut.typing.Tuple[MContext[_coconut_typevar_A_1, _coconut_typevar_B_1], Gr[_coconut_typevar_A_1, _coconut_typevar_B_1]])', type_params=(_coconut_typevar_A_1, _coconut_typevar_B_1,))  # type: _coconut.typing.TypeAlias  #53 (line in Coconut source)
else:  #53 (line in Coconut source)
    Decomp = _coconut_type_alias('Decomp', '(_coconut.typing.Tuple[MContext[_coconut_typevar_A_1, _coconut_typevar_B_1], Gr[_coconut_typevar_A_1, _coconut_typevar_B_1]])', _coconut.globals(), None, None, (_coconut_typevar_A_1, _coconut_typevar_B_1,))  #53 (line in Coconut source)

_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #54 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #54 (line in Coconut source)
if TYPE_CHECKING:  #54 (line in Coconut source)
    GDecomp = _coconut.TypeAliasType("GDecomp", '(_coconut.typing.Tuple[Context[_coconut_typevar_A_2, _coconut_typevar_B_2], Gr[_coconut_typevar_A_2, _coconut_typevar_B_2]])', type_params=(_coconut_typevar_A_2, _coconut_typevar_B_2,))  # type: _coconut.typing.TypeAlias  #54 (line in Coconut source)
else:  #54 (line in Coconut source)
    GDecomp = _coconut_type_alias('GDecomp', '(_coconut.typing.Tuple[Context[_coconut_typevar_A_2, _coconut_typevar_B_2], Gr[_coconut_typevar_A_2, _coconut_typevar_B_2]])', _coconut.globals(), None, None, (_coconut_typevar_A_2, _coconut_typevar_B_2,))  #54 (line in Coconut source)

if TYPE_CHECKING:  #55 (line in Coconut source)
    UContext = _coconut.TypeAliasType("UContext", '(_coconut.typing.Tuple[T.List[int], int, T.List[int]])')  # type: _coconut.typing.TypeAlias  #55 (line in Coconut source)
else:  #55 (line in Coconut source)
    UContext = _coconut_type_alias('UContext', '(_coconut.typing.Tuple[T.List[int], int, T.List[int]])', _coconut.globals())  #55 (line in Coconut source)

if TYPE_CHECKING:  #56 (line in Coconut source)
    UDecomp = _coconut.TypeAliasType("UDecomp", '(_coconut.typing.Tuple[Maybe[UContext], Gr])')  # type: _coconut.typing.TypeAlias  #56 (line in Coconut source)
else:  #56 (line in Coconut source)
    UDecomp = _coconut_type_alias('UDecomp', '(_coconut.typing.Tuple[Maybe[UContext], Gr])', _coconut.globals())  #56 (line in Coconut source)

if TYPE_CHECKING:  #57 (line in Coconut source)
    Path = _coconut.TypeAliasType("Path", 'T.List[int]')  # type: _coconut.typing.TypeAlias  #57 (line in Coconut source)
else:  #57 (line in Coconut source)
    Path = _coconut_type_alias('Path', 'T.List[int]', _coconut.globals())  #57 (line in Coconut source)

if TYPE_CHECKING:  #58 (line in Coconut source)
    UPath = _coconut.TypeAliasType("UPath", 'T.List[UNode]')  # type: _coconut.typing.TypeAlias  #58 (line in Coconut source)
else:  #58 (line in Coconut source)
    UPath = _coconut_type_alias('UPath', 'T.List[UNode]', _coconut.globals())  #58 (line in Coconut source)



_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #61 (line in Coconut source)
if TYPE_CHECKING:  #61 (line in Coconut source)
    class _coconut_data_fields_LPath(_coconut.data_own.lt, _coconut.data_own.le, _coconut.data_own.gt, _coconut.data_own.ge, _coconut.typing.Tuple['T.List[LNode[_coconut_typevar_B_3]]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_B_3]):  #61 (line in Coconut source)
        __match_args__ = ('unLPath',)  #61 (line in Coconut source)
        def __new__(cls, unLPath: 'T.List[LNode[_coconut_typevar_B_3]]'):  #61 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #61 (line in Coconut source)
        @_coconut.property  #61 (line in Coconut source)
        def unLPath(self) -> 'T.List[LNode[_coconut_typevar_B_3]]':  #61 (line in Coconut source)
            raise _coconut.NotImplementedError()  #61 (line in Coconut source)
else:  #61 (line in Coconut source)
    class _coconut_data_fields_LPath(_coconut.NamedTuple("LPath", [("unLPath", 'T.List[LNode[_coconut_typevar_B_3]]')]), _coconut.typing.Generic[_coconut_typevar_B_3]):  #61 (line in Coconut source)
        __slots__ = ()  #61 (line in Coconut source)
class LPath(_coconut_data_fields_LPath[_coconut_typevar_B_3], _coconut.typing.Generic[_coconut_typevar_B_3]):  #61 (line in Coconut source)
    """
    newtype LPath a = LP {unLPath :: [LNode a]}
    -- a path whose nodes are labeled with those of the edges to them. As in
    --  fgl, paths are compared by their first labels alone, since that's
    --  what the shortest path algorithms need
    """  #67 (line in Coconut source)

    __slots__ = ()  #61 (line in Coconut source)
    _coconut_is_data = True  #61 (line in Coconut source)
    __match_args__ = ('unLPath',)  #61 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #61 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #61 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #61 (line in Coconut source)
    if not TYPE_CHECKING:  #61 (line in Coconut source)
        unLPath: T.List[LNode[_coconut_typevar_B_3]]  #61 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #61 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #61 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #61 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #61 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #61 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #61 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (unLPath,) = _coconut.data_field_getters(1)  #61 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #61 (line in Coconut source)

    def __eq__(self, other: T.Any) -> bool:  #69 (line in Coconut source)
        return (_coconut.isinstance)(other, LPath) and [l for _, l in self.unLPath[:1]] == [  #70 (line in Coconut source)
            l for _, l in other.unLPath[:1]]  #71 (line in Coconut source)


    def __ne__(self, other: T.Any) -> bool:  #74 (line in Coconut source)
        return not self == other  #74 (line in Coconut source)


    def __hash__(self) -> int:  #76 (line in Coconut source)
        return hash(tuple((l for _, l in self.unLPath[:1])))  #76 (line in Coconut source)


    def __lt__(self, other: T.Any) -> bool:  #78 (line in Coconut source)
        return self.unLPath[0][1] < other.unLPath[0][1]  #78 (line in Coconut source)


    def __le__(self, other: T.Any) -> bool:  #80 (line in Coconut source)
        return self.unLPath[0][1] <= other.unLPath[0][1]  #80 (line in Coconut source)


    def __gt__(self, other: T.Any) -> bool:  #82 (line in Coconut source)
        return self.unLPath[0][1] > other.unLPath[0][1]  #82 (line in Coconut source)


    def __ge__(self, other: T.Any) -> bool:  #84 (line in Coconut source)
        return self.unLPath[0][1] >= other.unLPath[0][1]  #84 (line in Coconut source)


    @_coconut_tco  #86 (line in Coconut source)
    def __showsPrec__(self, d: int) -> ShowS:  #86 (line in Coconut source)
        return _coconut_tail_call_of(showsPrec)(d, self.unLPath)  #86 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('unLPath',))  #86 (line in Coconut source)

LP = LPath  #89 (line in Coconut source)


# The classes Graph and DynGraph:

#: empty :: Graph gr => gr a b
empty: Gr[T.Any, T.Any] = Gr(None)  #95 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #95 (line in Coconut source)


def isEmpty(g: Gr[T.Any, T.Any]) -> bool:  #98 (line in Coconut source)
    """
    isEmpty :: Graph gr => gr a b -> Bool
    """  #101 (line in Coconut source)
    return not g  #102 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isEmpty)  #98 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #105 (line in Coconut source)
_coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #105 (line in Coconut source)

@_coconut_tco  #111 (line in Coconut source)
def match(v: int, g: Gr[_coconut_typevar_A_3, _coconut_typevar_B_4]) -> Decomp[_coconut_typevar_A_3, _coconut_typevar_B_4]:  #105 (line in Coconut source)
    """
    match :: Graph gr => Node -> gr a b -> Decomp gr a b
    -- takes v out of g: Just its context (its predecessors, itself, its label,
    --  and its successors, which any edges to itself are only in) and the rest
    --  of the graph, or Nothing and the same graph if it isn't there
    """  #111 (line in Coconut source)
    return _coconut_tail_call_of(_match)(v, g)  #112 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(match)  #105 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #115 (line in Coconut source)

@_coconut_tco  #119 (line in Coconut source)
def labNodes(g: Gr[_coconut_typevar_A_4, T.Any]) -> T.List[LNode[_coconut_typevar_A_4]]:  #115 (line in Coconut source)
    """
    labNodes :: Graph gr => gr a b -> [LNode a]
    -- in order
    """  #119 (line in Coconut source)
    return _coconut_tail_call_of(_lab_nodes)(g)  #120 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(labNodes)  #115 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #123 (line in Coconut source)
_coconut_typevar_B_5 = _coconut.typing.TypeVar("_coconut_typevar_B_5", infer_variance=True)  #123 (line in Coconut source)

@_coconut_tco  #127 (line in Coconut source)
def matchAny(g: Gr[_coconut_typevar_A_5, _coconut_typevar_B_5]) -> GDecomp[_coconut_typevar_A_5, _coconut_typevar_B_5]:  #123 (line in Coconut source)
    """
    matchAny :: Graph gr => gr a b -> GDecomp gr a b
    -- takes out some node of a graph that isn't empty (the first)
    """  #127 (line in Coconut source)
    _coconut_case_match_to_0 = _match(firstKey(g.tree) if g else 0, g)  #128 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #129 (line in Coconut source)
    if not TYPE_CHECKING:  #129 (line in Coconut source)
        _coconut_case_fact_0 = _coconut.len(_coconut_case_match_to_0) if (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0)) else -1  #129 (line in Coconut source)
    if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #129 (line in Coconut source)
        if TYPE_CHECKING:  #129 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #129 (line in Coconut source)
            _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #129 (line in Coconut source)
            _coconut_match_set_name_c = _coconut.unmatched  #129 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut.unmatched  #129 (line in Coconut source)
            c = _coconut.unmatched  #129 (line in Coconut source)
            rest = _coconut.unmatched  #129 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 2):  #129 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_case_match_to_0[0]  #129 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_case_match_to_0[1]  #129 (line in Coconut source)
            if _coconut.isinstance(_coconut_match_temp_0, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #129 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #129 (line in Coconut source)
                if _coconut_match_temp_1 is not None:  #129 (line in Coconut source)
                    _coconut_match_set_name_c = _coconut_match_temp_1[0]  #129 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #129 (line in Coconut source)
        if _coconut_case_match_check_0:  #129 (line in Coconut source)
            c = _coconut_match_set_name_c  #129 (line in Coconut source)
            rest = _coconut_match_set_name_rest  #129 (line in Coconut source)
        if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #129 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (Just(c), rest)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #129 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #129 (line in Coconut source)
        return (c, rest)  #130 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #131 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #131 (line in Coconut source)
            if TYPE_CHECKING:  #131 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #131 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #131 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 2):  #131 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_case_match_to_0[0]  #131 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #131 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #131 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #131 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #131 (line in Coconut source)
            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #131 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (Nothing(), _)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #131 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #131 (line in Coconut source)
            return _coconut_tail_call_of(error)("Match Exception, Empty Graph")  #132 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #128 (line in Coconut source)
        if TYPE_CHECKING:  #128 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #128 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) and _coconut.len(_coconut_case_match_to_0) == 2:  #128 (line in Coconut source)
                _coconut_exhaustiveness_field_0 = _coconut_case_match_to_0[0]  #128 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #128 (line in Coconut source)
                    _coconut.match_already_handled()  #128 (line in Coconut source)
                else:  #128 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_exhaustiveness_field_0)  #128 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_exhaustiveness_field_0)  #128 (line in Coconut source)
            else:  #128 (line in Coconut source)
                _coconut.match_must_be_total(_coconut.tuple_leftover(_coconut_case_match_to_0, _coconut_case_match_to_0 if not _coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #128 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #128 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(matchAny)  #123 (line in Coconut source)


def noNodes(g: Gr[T.Any, T.Any]) -> int:  #135 (line in Coconut source)
    """
    noNodes :: Graph gr => gr a b -> Int
    """  #138 (line in Coconut source)
    return len(g)  #139 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(noNodes)  #135 (line in Coconut source)


@_coconut_tco  #142 (line in Coconut source)
def nodeRange(g: Gr[T.Any, T.Any]) -> (_coconut.typing.Tuple[int, int]):  #142 (line in Coconut source)
    """
    nodeRange :: Graph gr => gr a b -> (Node, Node)
    -- the first and the last
    """  #146 (line in Coconut source)
    ns = nodes(g)  #147 (line in Coconut source)
    if ns:  #148 (line in Coconut source)
        return (ns[0], ns[-1])  #148 (line in Coconut source)
    return _coconut_tail_call_of(error)("nodeRange of empty graph")  #148 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nodeRange)  #142 (line in Coconut source)


_coconut_typevar_B_6 = _coconut.typing.TypeVar("_coconut_typevar_B_6", infer_variance=True)  #151 (line in Coconut source)

@_coconut_tco  #154 (line in Coconut source)
def labEdges(g: Gr[T.Any, _coconut_typevar_B_6]) -> T.List[LEdge[_coconut_typevar_B_6]]:  #151 (line in Coconut source)
    """
    labEdges :: Graph gr => gr a b -> [LEdge b]
    """  #154 (line in Coconut source)
    return _coconut_tail_call_of(_lab_edges)(g)  #155 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(labEdges)  #151 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #158 (line in Coconut source)
_coconut_typevar_B_7 = _coconut.typing.TypeVar("_coconut_typevar_B_7", infer_variance=True)  #158 (line in Coconut source)
_coconut_typevar_C_0 = _coconut.typing.TypeVar("_coconut_typevar_C_0", infer_variance=True)  #158 (line in Coconut source)
_coconut_typevar_D_0 = _coconut.typing.TypeVar("_coconut_typevar_D_0", infer_variance=True)  #158 (line in Coconut source)

@_coconut_tco  #164 (line in Coconut source)
def insert(c: Context[_coconut_typevar_A_6, _coconut_typevar_B_7], g: Gr[_coconut_typevar_C_0, _coconut_typevar_D_0]) -> Gr[_coconut.Union[_coconut_typevar_A_6, _coconut_typevar_C_0], _coconut.Union[_coconut_typevar_B_7, _coconut_typevar_D_0]]:  #158 (line in Coconut source)
    """
    insert :: DynGraph gr => Context a b -> gr a b -> gr a b
    insert = (&)
    -- puts in a node that isn't there yet, with edges between it and ones
    --  that are (or itself); it's the inverse of match
    """  #164 (line in Coconut source)
    return _coconut_tail_call_of(g.__rand__)(c)  #165 (line in Coconut source)


# Folds and maps:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insert)  #158 (line in Coconut source)


def order(g: Gr[T.Any, T.Any]) -> int:  #171 (line in Coconut source)
    """
    order :: Graph gr => gr a b -> Int
    -- the number of nodes
    """  #175 (line in Coconut source)
    return len(g)  #176 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(order)  #171 (line in Coconut source)


def size(g: Gr[T.Any, T.Any]) -> int:  #179 (line in Coconut source)
    """
    size :: Graph gr => gr a b -> Int
    -- the number of edges
    """  #183 (line in Coconut source)
    return len(labEdges(g))  #184 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(size)  #179 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #187 (line in Coconut source)
_coconut_typevar_B_8 = _coconut.typing.TypeVar("_coconut_typevar_B_8", infer_variance=True)  #187 (line in Coconut source)

def _decompose(g: Gr[_coconut_typevar_A_7, _coconut_typevar_B_8]) -> T.List[Context[_coconut_typevar_A_7, _coconut_typevar_B_8]]:  #187 (line in Coconut source)
    """The contexts that matchAny gives until the graph is empty."""  #188 (line in Coconut source)
    return (list)(unfold((lambda h: matchAny(h) if h else None), g))  #189 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_decompose)  #187 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #192 (line in Coconut source)
_coconut_typevar_B_9 = _coconut.typing.TypeVar("_coconut_typevar_B_9", infer_variance=True)  #192 (line in Coconut source)
_coconut_typevar_C_1 = _coconut.typing.TypeVar("_coconut_typevar_C_1", infer_variance=True)  #192 (line in Coconut source)

@_coconut_tco  #197 (line in Coconut source)
def ufold(func: _coconut.typing.Callable[[Context[_coconut_typevar_A_8, _coconut_typevar_B_9], _coconut_typevar_C_1], _coconut_typevar_C_1], unit_: _coconut_typevar_C_1, g: Gr[_coconut_typevar_A_8, _coconut_typevar_B_9]) -> _coconut_typevar_C_1:  #192 (line in Coconut source)
    """
    ufold :: Graph gr => (Context a b -> c -> c) -> c -> gr a b -> c
    -- folds over the contexts of a graph that's taken apart node by node, so
    --  each has only the edges between it and the nodes after it
    """  #197 (line in Coconut source)
    return _coconut_tail_call_of(foldr)(func, unit_, _decompose(g))  #198 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ufold)  #192 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #201 (line in Coconut source)
_coconut_typevar_B_10 = _coconut.typing.TypeVar("_coconut_typevar_B_10", infer_variance=True)  #201 (line in Coconut source)
_coconut_typevar_C_2 = _coconut.typing.TypeVar("_coconut_typevar_C_2", infer_variance=True)  #201 (line in Coconut source)
_coconut_typevar_D_1 = _coconut.typing.TypeVar("_coconut_typevar_D_1", infer_variance=True)  #201 (line in Coconut source)

@_coconut_tco  #204 (line in Coconut source)
def gmap(func: _coconut.typing.Callable[[Context[_coconut_typevar_A_9, _coconut_typevar_B_10]], Context[_coconut_typevar_C_2, _coconut_typevar_D_1]], g: Gr[_coconut_typevar_A_9, _coconut_typevar_B_10]) -> Gr[_coconut_typevar_C_2, _coconut_typevar_D_1]:  #201 (line in Coconut source)
    """
    gmap :: DynGraph gr => (Context a b -> Context c d) -> gr a b -> gr c d
    """  #204 (line in Coconut source)
    return _coconut_tail_call_of(ufold)(lambda c, h: insert(func(c), h), empty, g)  #205 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(gmap)  #201 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #208 (line in Coconut source)
_coconut_typevar_B_11 = _coconut.typing.TypeVar("_coconut_typevar_B_11", infer_variance=True)  #208 (line in Coconut source)
_coconut_typevar_C_3 = _coconut.typing.TypeVar("_coconut_typevar_C_3", infer_variance=True)  #208 (line in Coconut source)

@_coconut_tco  #212 (line in Coconut source)
def nmap(func: _coconut.typing.Callable[[_coconut_typevar_A_10], _coconut_typevar_C_3], g: Gr[_coconut_typevar_A_10, _coconut_typevar_B_11]) -> Gr[_coconut_typevar_C_3, _coconut_typevar_B_11]:  #208 (line in Coconut source)
    """
    nmap :: DynGraph gr => (a -> c) -> gr a b -> gr c b
    -- maps over the labels of the nodes
    """  #212 (line in Coconut source)
    return _coconut_tail_call_of(g.__bimap__)(func, ident)  #213 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nmap)  #208 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #216 (line in Coconut source)
_coconut_typevar_B_12 = _coconut.typing.TypeVar("_coconut_typevar_B_12", infer_variance=True)  #216 (line in Coconut source)
_coconut_typevar_C_4 = _coconut.typing.TypeVar("_coconut_typevar_C_4", infer_variance=True)  #216 (line in Coconut source)

@_coconut_tco  #220 (line in Coconut source)
def emap(func: _coconut.typing.Callable[[_coconut_typevar_B_12], _coconut_typevar_C_4], g: Gr[_coconut_typevar_A_11, _coconut_typevar_B_12]) -> Gr[_coconut_typevar_A_11, _coconut_typevar_C_4]:  #216 (line in Coconut source)
    """
    emap :: DynGraph gr => (b -> c) -> gr a b -> gr a c
    -- maps over the labels of the edges (as fmap does)
    """  #220 (line in Coconut source)
    return _coconut_tail_call_of(g.__bimap__)(ident, func)  #221 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(emap)  #216 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #224 (line in Coconut source)
_coconut_typevar_B_13 = _coconut.typing.TypeVar("_coconut_typevar_B_13", infer_variance=True)  #224 (line in Coconut source)
_coconut_typevar_C_5 = _coconut.typing.TypeVar("_coconut_typevar_C_5", infer_variance=True)  #224 (line in Coconut source)
_coconut_typevar_D_2 = _coconut.typing.TypeVar("_coconut_typevar_D_2", infer_variance=True)  #224 (line in Coconut source)

@_coconut_tco  #227 (line in Coconut source)
def nemap(on_nodes: _coconut.typing.Callable[[_coconut_typevar_A_12], _coconut_typevar_C_5], on_edges: _coconut.typing.Callable[[_coconut_typevar_B_13], _coconut_typevar_D_2], g: Gr[_coconut_typevar_A_12, _coconut_typevar_B_13]) -> Gr[_coconut_typevar_C_5, _coconut_typevar_D_2]:  #224 (line in Coconut source)
    """
    nemap :: DynGraph gr => (a -> c) -> (b -> d) -> gr a b -> gr c d
    """  #227 (line in Coconut source)
    return _coconut_tail_call_of(g.__bimap__)(on_nodes, on_edges)  #228 (line in Coconut source)


# Projections:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nemap)  #224 (line in Coconut source)


def nodes(g: Gr[T.Any, T.Any]) -> T.List[int]:  #234 (line in Coconut source)
    """
    nodes :: Graph gr => gr a b -> [Node]
    """  #237 (line in Coconut source)
    return [v for v, _ in labNodes(g)]  #238 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nodes)  #234 (line in Coconut source)


def edges(g: Gr[T.Any, T.Any]) -> T.List[Edge]:  #241 (line in Coconut source)
    """
    edges :: Graph gr => gr a b -> [Edge]
    """  #244 (line in Coconut source)
    return [(v, w) for v, w, _ in labEdges(g)]  #245 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(edges)  #241 (line in Coconut source)


def toEdge(e: LEdge[T.Any]) -> Edge:  #248 (line in Coconut source)
    """
    toEdge :: LEdge b -> Edge
    """  #251 (line in Coconut source)
    return e[:2]  #252 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toEdge)  #248 (line in Coconut source)


_coconut_typevar_B_14 = _coconut.typing.TypeVar("_coconut_typevar_B_14", infer_variance=True)  #255 (line in Coconut source)

def edgeLabel(e: LEdge[_coconut_typevar_B_14]) -> _coconut_typevar_B_14:  #255 (line in Coconut source)
    """
    edgeLabel :: LEdge b -> b
    """  #258 (line in Coconut source)
    return e[2]  #259 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(edgeLabel)  #255 (line in Coconut source)


_coconut_typevar_B_15 = _coconut.typing.TypeVar("_coconut_typevar_B_15", infer_variance=True)  #262 (line in Coconut source)

def toLEdge(e: Edge, l: _coconut_typevar_B_15) -> LEdge[_coconut_typevar_B_15]:  #262 (line in Coconut source)
    """
    toLEdge :: Edge -> b -> LEdge b
    """  #265 (line in Coconut source)
    return (e[0], e[1], l)  #266 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toLEdge)  #262 (line in Coconut source)


def newNodes(n: int, g: Gr[T.Any, T.Any]) -> T.List[int]:  #269 (line in Coconut source)
    """
    newNodes :: Graph gr => Int -> gr a b -> [Node]
    -- n nodes that aren't in g
    """  #273 (line in Coconut source)
    _coconut_where_start_0 = nodeRange(g)[1] + 1 if g else 0  #275 (line in Coconut source)


    return list(range(_coconut_where_start_0, _coconut_where_start_0 + n))  #274 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(newNodes)  #269 (line in Coconut source)


def gelem(v: int, g: Gr[T.Any, T.Any]) -> bool:  #278 (line in Coconut source)
    """
    gelem :: Graph gr => Node -> gr a b -> Bool
    """  #281 (line in Coconut source)
    return v in g  #282 (line in Coconut source)


# Construction and destruction:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(gelem)  #278 (line in Coconut source)


_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #288 (line in Coconut source)
_coconut_typevar_B_16 = _coconut.typing.TypeVar("_coconut_typevar_B_16", infer_variance=True)  #288 (line in Coconut source)
_coconut_typevar_C_6 = _coconut.typing.TypeVar("_coconut_typevar_C_6", infer_variance=True)  #288 (line in Coconut source)

@_coconut_tco  #293 (line in Coconut source)
def insNode(node: LNode[_coconut_typevar_A_13], g: Gr[_coconut_typevar_C_6, _coconut_typevar_B_16]) -> Gr[_coconut.Union[_coconut_typevar_A_13, _coconut_typevar_C_6], _coconut_typevar_B_16]:  #288 (line in Coconut source)
    """
    insNode :: DynGraph gr => LNode a -> gr a b -> gr a b
    -- if the node is already there, this only changes its label (in fgl it
    --  isn't defined)
    """  #293 (line in Coconut source)
    return _coconut_tail_call_of(_ins_node)(node, g)  #294 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insNode)  #288 (line in Coconut source)


_coconut_typevar_A_14 = _coconut.typing.TypeVar("_coconut_typevar_A_14", infer_variance=True)  #297 (line in Coconut source)
_coconut_typevar_B_17 = _coconut.typing.TypeVar("_coconut_typevar_B_17", infer_variance=True)  #297 (line in Coconut source)
_coconut_typevar_D_3 = _coconut.typing.TypeVar("_coconut_typevar_D_3", infer_variance=True)  #297 (line in Coconut source)

@_coconut_tco  #301 (line in Coconut source)
def insEdge(edge: LEdge[_coconut_typevar_B_17], g: Gr[_coconut_typevar_A_14, _coconut_typevar_D_3]) -> Gr[_coconut_typevar_A_14, _coconut.Union[_coconut_typevar_B_17, _coconut_typevar_D_3]]:  #297 (line in Coconut source)
    """
    insEdge :: DynGraph gr => LEdge b -> gr a b -> gr a b
    -- between nodes that are there; it doesn't replace any other edge
    """  #301 (line in Coconut source)
    return _coconut_tail_call_of(_ins_edge)(edge, g)  #302 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insEdge)  #297 (line in Coconut source)


_coconut_typevar_A_15 = _coconut.typing.TypeVar("_coconut_typevar_A_15", infer_variance=True)  #305 (line in Coconut source)
_coconut_typevar_B_18 = _coconut.typing.TypeVar("_coconut_typevar_B_18", infer_variance=True)  #305 (line in Coconut source)

def delNode(v: int, g: Gr[_coconut_typevar_A_15, _coconut_typevar_B_18]) -> Gr[_coconut_typevar_A_15, _coconut_typevar_B_18]:  #305 (line in Coconut source)
    """
    delNode :: Graph gr => Node -> gr a b -> gr a b
    """  #308 (line in Coconut source)
    return _match(v, g)[1]  #309 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(delNode)  #305 (line in Coconut source)


_coconut_typevar_A_16 = _coconut.typing.TypeVar("_coconut_typevar_A_16", infer_variance=True)  #312 (line in Coconut source)
_coconut_typevar_B_19 = _coconut.typing.TypeVar("_coconut_typevar_B_19", infer_variance=True)  #312 (line in Coconut source)

@_coconut_tco  #316 (line in Coconut source)
def delEdge(edge: Edge, g: Gr[_coconut_typevar_A_16, _coconut_typevar_B_19]) -> Gr[_coconut_typevar_A_16, _coconut_typevar_B_19]:  #312 (line in Coconut source)
    """
    delEdge :: DynGraph gr => Edge -> gr a b -> gr a b
    -- deletes every edge from one node to another
    """  #316 (line in Coconut source)
    return _coconut_tail_call_of(_del_edges_to)(*edge, const(()), g)  #317 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(delEdge)  #312 (line in Coconut source)


_coconut_typevar_A_17 = _coconut.typing.TypeVar("_coconut_typevar_A_17", infer_variance=True)  #320 (line in Coconut source)
_coconut_typevar_B_20 = _coconut.typing.TypeVar("_coconut_typevar_B_20", infer_variance=True)  #320 (line in Coconut source)

@_coconut_tco  #324 (line in Coconut source)
def delLEdge(edge: LEdge[_coconut_typevar_B_20], g: Gr[_coconut_typevar_A_17, _coconut_typevar_B_20]) -> Gr[_coconut_typevar_A_17, _coconut_typevar_B_20]:  #320 (line in Coconut source)
    """
    delLEdge :: (DynGraph gr, Eq b) => LEdge b -> gr a b -> gr a b
    -- deletes one edge with this label, even if there are others
    """  #324 (line in Coconut source)
    _coconut_where_v_0, _coconut_where_w_0, _coconut_where_l_0 = edge  #328 (line in Coconut source)


    return _coconut_tail_call_of(_del_edges_to)(  #325 (line in Coconut source)
        _coconut_where_v_0, _coconut_where_w_0, (lambda ls: ls if _coconut_where_l_0 not in ls else ls[:ls.index(_coconut_where_l_0)] + ls[ls.index(_coconut_where_l_0) + 1:]), g)  #326 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(delLEdge)  #320 (line in Coconut source)


_coconut_typevar_A_18 = _coconut.typing.TypeVar("_coconut_typevar_A_18", infer_variance=True)  #331 (line in Coconut source)
_coconut_typevar_B_21 = _coconut.typing.TypeVar("_coconut_typevar_B_21", infer_variance=True)  #331 (line in Coconut source)

@_coconut_tco  #334 (line in Coconut source)
def delAllLEdge(edge: LEdge[_coconut_typevar_B_21], g: Gr[_coconut_typevar_A_18, _coconut_typevar_B_21]) -> Gr[_coconut_typevar_A_18, _coconut_typevar_B_21]:  #331 (line in Coconut source)
    """
    delAllLEdge :: (DynGraph gr, Eq b) => LEdge b -> gr a b -> gr a b
    """  #334 (line in Coconut source)
    _coconut_where_v_1, _coconut_where_w_1, _coconut_where_l_1 = edge  #336 (line in Coconut source)


    return _coconut_tail_call_of(_del_edges_to)(_coconut_where_v_1, _coconut_where_w_1, (lambda ls: tuple((m for m in ls if m != _coconut_where_l_1))), g)  #335 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(delAllLEdge)  #331 (line in Coconut source)


_coconut_typevar_A_19 = _coconut.typing.TypeVar("_coconut_typevar_A_19", infer_variance=True)  #339 (line in Coconut source)
_coconut_typevar_B_22 = _coconut.typing.TypeVar("_coconut_typevar_B_22", infer_variance=True)  #339 (line in Coconut source)
_coconut_typevar_C_7 = _coconut.typing.TypeVar("_coconut_typevar_C_7", infer_variance=True)  #339 (line in Coconut source)

def insNodes(ns: _coconut.typing.Iterable[LNode[_coconut_typevar_A_19]], g: Gr[_coconut_typevar_C_7, _coconut_typevar_B_22]) -> Gr[_coconut.Union[_coconut_typevar_A_19, _coconut_typevar_C_7], _coconut_typevar_B_22]:  #339 (line in Coconut source)
    """
    insNodes :: DynGraph gr => [LNode a] -> gr a b -> gr a b
    """  #342 (line in Coconut source)
    return reduce(lambda h, n: _ins_node(n, h), ns, g)  #343 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insNodes)  #339 (line in Coconut source)


_coconut_typevar_A_20 = _coconut.typing.TypeVar("_coconut_typevar_A_20", infer_variance=True)  #346 (line in Coconut source)
_coconut_typevar_B_23 = _coconut.typing.TypeVar("_coconut_typevar_B_23", infer_variance=True)  #346 (line in Coconut source)
_coconut_typevar_D_4 = _coconut.typing.TypeVar("_coconut_typevar_D_4", infer_variance=True)  #346 (line in Coconut source)

def insEdges(es: _coconut.typing.Iterable[LEdge[_coconut_typevar_B_23]], g: Gr[_coconut_typevar_A_20, _coconut_typevar_D_4]) -> Gr[_coconut_typevar_A_20, _coconut.Union[_coconut_typevar_B_23, _coconut_typevar_D_4]]:  #346 (line in Coconut source)
    """
    insEdges :: DynGraph gr => [LEdge b] -> gr a b -> gr a b
    """  #349 (line in Coconut source)
    return reduce(lambda h, e: _ins_edge(e, h), es, g)  #350 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insEdges)  #346 (line in Coconut source)


_coconut_typevar_A_21 = _coconut.typing.TypeVar("_coconut_typevar_A_21", infer_variance=True)  #353 (line in Coconut source)
_coconut_typevar_B_24 = _coconut.typing.TypeVar("_coconut_typevar_B_24", infer_variance=True)  #353 (line in Coconut source)

def delNodes(vs: _coconut.typing.Iterable[int], g: Gr[_coconut_typevar_A_21, _coconut_typevar_B_24]) -> Gr[_coconut_typevar_A_21, _coconut_typevar_B_24]:  #353 (line in Coconut source)
    """
    delNodes :: Graph gr => [Node] -> gr a b -> gr a b
    """  #356 (line in Coconut source)
    return reduce(lambda h, v: delNode(v, h), vs, g)  #357 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(delNodes)  #353 (line in Coconut source)


_coconut_typevar_A_22 = _coconut.typing.TypeVar("_coconut_typevar_A_22", infer_variance=True)  #360 (line in Coconut source)
_coconut_typevar_B_25 = _coconut.typing.TypeVar("_coconut_typevar_B_25", infer_variance=True)  #360 (line in Coconut source)

def delEdges(es: _coconut.typing.Iterable[Edge], g: Gr[_coconut_typevar_A_22, _coconut_typevar_B_25]) -> Gr[_coconut_typevar_A_22, _coconut_typevar_B_25]:  #360 (line in Coconut source)
    """
    delEdges :: DynGraph gr => [Edge] -> gr a b -> gr a b
    """  #363 (line in Coconut source)
    return reduce(lambda h, e: delEdge(e, h), es, g)  #364 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(delEdges)  #360 (line in Coconut source)


_coconut_typevar_A_23 = _coconut.typing.TypeVar("_coconut_typevar_A_23", infer_variance=True)  #367 (line in Coconut source)
_coconut_typevar_B_26 = _coconut.typing.TypeVar("_coconut_typevar_B_26", infer_variance=True)  #367 (line in Coconut source)

@_coconut_tco  #371 (line in Coconut source)
def buildGr(cs: _coconut.typing.Sequence[Context[_coconut_typevar_A_23, _coconut_typevar_B_26]]) -> Gr[_coconut_typevar_A_23, _coconut_typevar_B_26]:  #367 (line in Coconut source)
    """
    buildGr :: DynGraph gr => [Context a b] -> gr a b
    -- the last context goes in first
    """  #371 (line in Coconut source)
    return _coconut_tail_call_of(foldr)(insert, empty, cs)  #372 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(buildGr)  #367 (line in Coconut source)


@_coconut_tco  #375 (line in Coconut source)
def mkUGraph(vs: _coconut.typing.Iterable[int], es: _coconut.typing.Iterable[Edge]) -> Gr[Unit, Unit]:  #375 (line in Coconut source)
    """
    mkUGraph :: Graph gr => [Node] -> [Edge] -> gr () ()
    -- a graph without labels
    """  #379 (line in Coconut source)
    return _coconut_tail_call_of(mkGraph)([(v, ()) for v in vs], [(v, w, ()) for v, w in es])  #380 (line in Coconut source)


# Subgraphs:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkUGraph)  #375 (line in Coconut source)


_coconut_typevar_A_24 = _coconut.typing.TypeVar("_coconut_typevar_A_24", infer_variance=True)  #386 (line in Coconut source)
_coconut_typevar_B_27 = _coconut.typing.TypeVar("_coconut_typevar_B_27", infer_variance=True)  #386 (line in Coconut source)
_coconut_typevar_C_8 = _coconut.typing.TypeVar("_coconut_typevar_C_8", infer_variance=True)  #386 (line in Coconut source)
_coconut_typevar_D_5 = _coconut.typing.TypeVar("_coconut_typevar_D_5", infer_variance=True)  #386 (line in Coconut source)

@_coconut_tco  #392 (line in Coconut source)
def gfiltermap(  #386 (line in Coconut source)
    func: _coconut.typing.Callable[[Context[_coconut_typevar_A_24, _coconut_typevar_B_27]], MContext[_coconut_typevar_C_8, _coconut_typevar_D_5]],  #387 (line in Coconut source)
    g: Gr[_coconut_typevar_A_24, _coconut_typevar_B_27]  #388 (line in Coconut source)
    ) -> Gr[_coconut_typevar_C_8, _coconut_typevar_D_5]:  #389 (line in Coconut source)
    """
    gfiltermap :: DynGraph gr => (Context a b -> MContext c d) -> gr a b -> gr c d
    """  #392 (line in Coconut source)
    # (without the edges to nodes that were left out)
    return _coconut_tail_call_of(ufold)(lambda c, h: maybe(h, lambda d: insert(_context_in(d, h), h), func(c)), empty, g)  #394 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(gfiltermap)  #386 (line in Coconut source)


_coconut_typevar_A_25 = _coconut.typing.TypeVar("_coconut_typevar_A_25", infer_variance=True)  #397 (line in Coconut source)
_coconut_typevar_B_28 = _coconut.typing.TypeVar("_coconut_typevar_B_28", infer_variance=True)  #397 (line in Coconut source)

def _context_in(c: Context[_coconut_typevar_A_25, _coconut_typevar_B_28], g: Gr[T.Any, T.Any]) -> Context[_coconut_typevar_A_25, _coconut_typevar_B_28]:  #397 (line in Coconut source)
    """A context with only the edges to and from a graph, and any loops."""  #398 (line in Coconut source)
    _coconut_where_ps_0, _coconut_where_v_2, _coconut_where_a_0, _coconut_where_ss_0 = c  #405 (line in Coconut source)


    return (  #399 (line in Coconut source)
        [(l, w) for l, w in _coconut_where_ps_0 if w in g or w == _coconut_where_v_2],  #400 (line in Coconut source)
        _coconut_where_v_2, _coconut_where_a_0,  #402 (line in Coconut source)
        [(l, w) for l, w in _coconut_where_ss_0 if w in g or w == _coconut_where_v_2])  #403 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_context_in)  #397 (line in Coconut source)


_coconut_typevar_A_26 = _coconut.typing.TypeVar("_coconut_typevar_A_26", infer_variance=True)  #408 (line in Coconut source)
_coconut_typevar_B_29 = _coconut.typing.TypeVar("_coconut_typevar_B_29", infer_variance=True)  #408 (line in Coconut source)

@_coconut_tco  #412 (line in Coconut source)
def labnfilter(pred: _coconut.typing.Callable[[LNode[_coconut_typevar_A_26]], bool], g: Gr[_coconut_typevar_A_26, _coconut_typevar_B_29]) -> Gr[_coconut_typevar_A_26, _coconut_typevar_B_29]:  #408 (line in Coconut source)
    """
    labnfilter :: Graph gr => (LNode a -> Bool) -> gr a b -> gr a b
    -- the subgraph of the labeled nodes that satisfy pred
    """  #412 (line in Coconut source)
    return _coconut_tail_call_of(delNodes)([v for v, l in labNodes(g) if not pred((v, l))], g)  #413 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(labnfilter)  #408 (line in Coconut source)


_coconut_typevar_A_27 = _coconut.typing.TypeVar("_coconut_typevar_A_27", infer_variance=True)  #416 (line in Coconut source)
_coconut_typevar_B_30 = _coconut.typing.TypeVar("_coconut_typevar_B_30", infer_variance=True)  #416 (line in Coconut source)

@_coconut_tco  #419 (line in Coconut source)
def nfilter(pred: _coconut.typing.Callable[[int], bool], g: Gr[_coconut_typevar_A_27, _coconut_typevar_B_30]) -> Gr[_coconut_typevar_A_27, _coconut_typevar_B_30]:  #416 (line in Coconut source)
    """
    nfilter :: DynGraph gr => (Node -> Bool) -> gr a b -> gr a b
    """  #419 (line in Coconut source)
    return _coconut_tail_call_of(delNodes)([v for v in nodes(g) if not pred(v)], g)  #420 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nfilter)  #416 (line in Coconut source)


_coconut_typevar_A_28 = _coconut.typing.TypeVar("_coconut_typevar_A_28", infer_variance=True)  #423 (line in Coconut source)
_coconut_typevar_B_31 = _coconut.typing.TypeVar("_coconut_typevar_B_31", infer_variance=True)  #423 (line in Coconut source)

@_coconut_tco  #426 (line in Coconut source)
def labfilter(pred: _coconut.typing.Callable[[_coconut_typevar_A_28], bool], g: Gr[_coconut_typevar_A_28, _coconut_typevar_B_31]) -> Gr[_coconut_typevar_A_28, _coconut_typevar_B_31]:  #423 (line in Coconut source)
    """
    labfilter :: DynGraph gr => (a -> Bool) -> gr a b -> gr a b
    """  #426 (line in Coconut source)
    return _coconut_tail_call_of(delNodes)([v for v, l in labNodes(g) if not pred(l)], g)  #427 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(labfilter)  #423 (line in Coconut source)


_coconut_typevar_A_29 = _coconut.typing.TypeVar("_coconut_typevar_A_29", infer_variance=True)  #430 (line in Coconut source)
_coconut_typevar_B_32 = _coconut.typing.TypeVar("_coconut_typevar_B_32", infer_variance=True)  #430 (line in Coconut source)

@_coconut_tco  #433 (line in Coconut source)
def subgraph(vs: _coconut.typing.Iterable[int], g: Gr[_coconut_typevar_A_29, _coconut_typevar_B_32]) -> Gr[_coconut_typevar_A_29, _coconut_typevar_B_32]:  #430 (line in Coconut source)
    """
    subgraph :: DynGraph gr => [Node] -> gr a b -> gr a b
    """  #433 (line in Coconut source)
    _coconut_where_kept_0 = frozenset(vs)  #435 (line in Coconut source)


    # Inspection:


    return _coconut_tail_call_of(nfilter)((_coconut_complex_partial(_coconut_in, {1: _coconut_where_kept_0}, 2, ())), g)  #434 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(subgraph)  #430 (line in Coconut source)


_coconut_typevar_A_30 = _coconut.typing.TypeVar("_coconut_typevar_A_30", infer_variance=True)  #441 (line in Coconut source)
_coconut_typevar_B_33 = _coconut.typing.TypeVar("_coconut_typevar_B_33", infer_variance=True)  #441 (line in Coconut source)

@_coconut_tco  #444 (line in Coconut source)
def context(g: Gr[_coconut_typevar_A_30, _coconut_typevar_B_33], v: int) -> Context[_coconut_typevar_A_30, _coconut_typevar_B_33]:  #441 (line in Coconut source)
    """
    context :: Graph gr => gr a b -> Node -> Context a b
    """  #444 (line in Coconut source)
    _coconut_case_match_to_1 = _match(v, g)[0]  #445 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #446 (line in Coconut source)
    if TYPE_CHECKING:  #446 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #446 (line in Coconut source)
        _coconut_match_set_name_c = _coconut.unmatched  #446 (line in Coconut source)
        c = _coconut.unmatched  #446 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #446 (line in Coconut source)
        _coconut_match_temp_4 = _coconut_match_fields(_coconut_case_match_to_1, Just, 'Just', 1)  # type: _coconut_matched_fields  #446 (line in Coconut source)
        if _coconut_match_temp_4 is not None:  #446 (line in Coconut source)
            _coconut_match_set_name_c = _coconut_match_temp_4[0]  #446 (line in Coconut source)
            _coconut_case_match_check_1 = True  #446 (line in Coconut source)
    if _coconut_case_match_check_1:  #446 (line in Coconut source)
        c = _coconut_match_set_name_c  #446 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #446 (line in Coconut source)
        return c  #447 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #448 (line in Coconut source)
        if TYPE_CHECKING:  #448 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #448 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #448 (line in Coconut source)
            _coconut_match_temp_5 = _coconut_match_fields(_coconut_case_match_to_1, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #448 (line in Coconut source)
            if _coconut_match_temp_5 is not None:  #448 (line in Coconut source)
                _coconut_case_match_check_1 = True  #448 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #448 (line in Coconut source)
            return _coconut_tail_call_of(error)(f"Match Exception, Node: {v}")  #449 (line in Coconut source)


    if _coconut_case_match_check_1 is False:  #445 (line in Coconut source)
        if TYPE_CHECKING:  #445 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #445 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #445 (line in Coconut source)
                _coconut.match_already_handled()  #445 (line in Coconut source)
            else:  #445 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_1)  #445 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_1)  #445 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(context)  #441 (line in Coconut source)


_coconut_typevar_R_0 = _coconut.typing.TypeVar("_coconut_typevar_R_0", infer_variance=True)  #452 (line in Coconut source)

@_coconut_tco  #458 (line in Coconut source)
def _context_or(  #452 (line in Coconut source)
    func: _coconut.typing.Callable[[Context[T.Any, T.Any]], _coconut_typevar_R_0],  #453 (line in Coconut source)
    default: _coconut_typevar_R_0,  #454 (line in Coconut source)
    g: Gr[T.Any, T.Any],  #455 (line in Coconut source)
    v: int) -> _coconut_typevar_R_0:  #456 (line in Coconut source)
    _coconut_case_match_to_2 = _match(v, g)[0]  #458 (line in Coconut source)
    _coconut_case_match_check_2 = False  # type: _coconut.bool  #459 (line in Coconut source)
    if TYPE_CHECKING:  #459 (line in Coconut source)
        _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #459 (line in Coconut source)
        _coconut_match_set_name_c = _coconut.unmatched  #459 (line in Coconut source)
        c = _coconut.unmatched  #459 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_2, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #459 (line in Coconut source)
        _coconut_match_temp_6 = _coconut_match_fields(_coconut_case_match_to_2, Just, 'Just', 1)  # type: _coconut_matched_fields  #459 (line in Coconut source)
        if _coconut_match_temp_6 is not None:  #459 (line in Coconut source)
            _coconut_match_set_name_c = _coconut_match_temp_6[0]  #459 (line in Coconut source)
            _coconut_case_match_check_2 = True  #459 (line in Coconut source)
    if _coconut_case_match_check_2:  #459 (line in Coconut source)
        c = _coconut_match_set_name_c  #459 (line in Coconut source)
    if _coconut_case_match_check_2 is True:  #459 (line in Coconut source)
        return _coconut_tail_call_of(func)(c)  #460 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #461 (line in Coconut source)
        if TYPE_CHECKING:  #461 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #461 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #461 (line in Coconut source)
            _coconut_match_temp_7 = _coconut_match_fields(_coconut_case_match_to_2, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #461 (line in Coconut source)
            if _coconut_match_temp_7 is not None:  #461 (line in Coconut source)
                _coconut_case_match_check_2 = True  #461 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #461 (line in Coconut source)
            return default  #462 (line in Coconut source)


    if _coconut_case_match_check_2 is False:  #458 (line in Coconut source)
        if TYPE_CHECKING:  #458 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #458 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #458 (line in Coconut source)
                _coconut.match_already_handled()  #458 (line in Coconut source)
            else:  #458 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_2)  #458 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_2)  #458 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_context_or)  #452 (line in Coconut source)


_coconut_typevar_A_31 = _coconut.typing.TypeVar("_coconut_typevar_A_31", infer_variance=True)  #465 (line in Coconut source)

@_coconut_tco  #468 (line in Coconut source)
def lab(g: Gr[_coconut_typevar_A_31, T.Any], v: int) -> Maybe[_coconut_typevar_A_31]:  #465 (line in Coconut source)
    """
    lab :: Graph gr => gr a b -> Node -> Maybe a
    """  #468 (line in Coconut source)
    if v in g:  #469 (line in Coconut source)
        return _coconut_tail_call_of(Just)(g[v])  #469 (line in Coconut source)
    return nothing  #469 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lab)  #465 (line in Coconut source)


@_coconut_tco  #472 (line in Coconut source)
def neighbors(g: Gr[T.Any, T.Any], v: int) -> T.List[int]:  #472 (line in Coconut source)
    """
    neighbors :: Graph gr => gr a b -> Node -> [Node]
    -- the nodes with an edge to or from v (once for each)
    """  #476 (line in Coconut source)
    return _coconut_tail_call_of(_context_or)(neighbors_, [], g, v)  #477 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(neighbors)  #472 (line in Coconut source)


_coconut_typevar_B_34 = _coconut.typing.TypeVar("_coconut_typevar_B_34", infer_variance=True)  #480 (line in Coconut source)

@_coconut_tco  #483 (line in Coconut source)
def lneighbors(g: Gr[T.Any, _coconut_typevar_B_34], v: int) -> Adj[_coconut_typevar_B_34]:  #480 (line in Coconut source)
    """
    lneighbors :: Graph gr => gr a b -> Node -> Adj b
    """  #483 (line in Coconut source)
    return _coconut_tail_call_of(_context_or)(lneighbors_, [], g, v)  #484 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lneighbors)  #480 (line in Coconut source)


@_coconut_tco  #487 (line in Coconut source)
def suc(g: Gr[T.Any, T.Any], v: int) -> T.List[int]:  #487 (line in Coconut source)
    """
    suc :: Graph gr => gr a b -> Node -> [Node]
    -- the nodes that v has edges to
    """  #491 (line in Coconut source)
    return _coconut_tail_call_of(_context_or)(suc_, [], g, v)  #492 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(suc)  #487 (line in Coconut source)


@_coconut_tco  #495 (line in Coconut source)
def pre(g: Gr[T.Any, T.Any], v: int) -> T.List[int]:  #495 (line in Coconut source)
    """
    pre :: Graph gr => gr a b -> Node -> [Node]
    -- the nodes that have edges to v
    """  #499 (line in Coconut source)
    return _coconut_tail_call_of(_context_or)(pre_, [], g, v)  #500 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pre)  #495 (line in Coconut source)


_coconut_typevar_B_35 = _coconut.typing.TypeVar("_coconut_typevar_B_35", infer_variance=True)  #503 (line in Coconut source)

@_coconut_tco  #506 (line in Coconut source)
def lsuc(g: Gr[T.Any, _coconut_typevar_B_35], v: int) -> T.List[(_coconut.typing.Tuple[int, _coconut_typevar_B_35])]:  #503 (line in Coconut source)
    """
    lsuc :: Graph gr => gr a b -> Node -> [(Node, b)]
    """  #506 (line in Coconut source)
    return _coconut_tail_call_of(_context_or)(lsuc_, [], g, v)  #507 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lsuc)  #503 (line in Coconut source)


_coconut_typevar_B_36 = _coconut.typing.TypeVar("_coconut_typevar_B_36", infer_variance=True)  #510 (line in Coconut source)

@_coconut_tco  #513 (line in Coconut source)
def lpre(g: Gr[T.Any, _coconut_typevar_B_36], v: int) -> T.List[(_coconut.typing.Tuple[int, _coconut_typevar_B_36])]:  #510 (line in Coconut source)
    """
    lpre :: Graph gr => gr a b -> Node -> [(Node, b)]
    """  #513 (line in Coconut source)
    return _coconut_tail_call_of(_context_or)(lpre_, [], g, v)  #514 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lpre)  #510 (line in Coconut source)


_coconut_typevar_B_37 = _coconut.typing.TypeVar("_coconut_typevar_B_37", infer_variance=True)  #517 (line in Coconut source)

@_coconut_tco  #521 (line in Coconut source)
def out(g: Gr[T.Any, _coconut_typevar_B_37], v: int) -> T.List[LEdge[_coconut_typevar_B_37]]:  #517 (line in Coconut source)
    """
    out :: Graph gr => gr a b -> Node -> [LEdge b]
    -- the edges from v
    """  #521 (line in Coconut source)
    return _coconut_tail_call_of(_context_or)(out_, [], g, v)  #522 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(out)  #517 (line in Coconut source)


_coconut_typevar_B_38 = _coconut.typing.TypeVar("_coconut_typevar_B_38", infer_variance=True)  #525 (line in Coconut source)

@_coconut_tco  #529 (line in Coconut source)
def inn(g: Gr[T.Any, _coconut_typevar_B_38], v: int) -> T.List[LEdge[_coconut_typevar_B_38]]:  #525 (line in Coconut source)
    """
    inn :: Graph gr => gr a b -> Node -> [LEdge b]
    -- the edges to v
    """  #529 (line in Coconut source)
    return _coconut_tail_call_of(_context_or)(inn_, [], g, v)  #530 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(inn)  #525 (line in Coconut source)


def outdeg(g: Gr[T.Any, T.Any], v: int) -> int:  #533 (line in Coconut source)
    """
    outdeg :: Graph gr => gr a b -> Node -> Int
    """  #536 (line in Coconut source)
    return len(suc(g, v))  #537 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(outdeg)  #533 (line in Coconut source)


def indeg(g: Gr[T.Any, T.Any], v: int) -> int:  #540 (line in Coconut source)
    """
    indeg :: Graph gr => gr a b -> Node -> Int
    """  #543 (line in Coconut source)
    return len(pre(g, v))  #544 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(indeg)  #540 (line in Coconut source)


@_coconut_tco  #547 (line in Coconut source)
def deg(g: Gr[T.Any, T.Any], v: int) -> int:  #547 (line in Coconut source)
    """
    deg :: Graph gr => gr a b -> Node -> Int
    """  #550 (line in Coconut source)
    return _coconut_tail_call_of(deg_)(context(g, v))  #551 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(deg)  #547 (line in Coconut source)


def hasEdge(g: Gr[T.Any, T.Any], edge: Edge) -> bool:  #554 (line in Coconut source)
    """
    hasEdge :: Graph gr => gr a b -> Edge -> Bool
    """  #557 (line in Coconut source)
    return edge[1] in suc(g, edge[0])  #558 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hasEdge)  #554 (line in Coconut source)


def hasNeighbor(g: Gr[T.Any, T.Any], v: int, w: int) -> bool:  #561 (line in Coconut source)
    """
    hasNeighbor :: Graph gr => gr a b -> Node -> Node -> Bool
    """  #564 (line in Coconut source)
    return w in neighbors(g, v)  #565 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hasNeighbor)  #561 (line in Coconut source)


_coconut_typevar_B_39 = _coconut.typing.TypeVar("_coconut_typevar_B_39", infer_variance=True)  #568 (line in Coconut source)

def hasLEdge(g: Gr[T.Any, _coconut_typevar_B_39], edge: LEdge[_coconut_typevar_B_39]) -> bool:  #568 (line in Coconut source)
    """
    hasLEdge :: (Graph gr, Eq b) => gr a b -> LEdge b -> Bool
    """  #571 (line in Coconut source)
    _coconut_where_v_3, _coconut_where_w_2, _coconut_where_l_2 = edge  #573 (line in Coconut source)


    return (_coconut_where_w_2, _coconut_where_l_2) in lsuc(g, _coconut_where_v_3)  #572 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(hasLEdge)  #568 (line in Coconut source)


_coconut_typevar_B_40 = _coconut.typing.TypeVar("_coconut_typevar_B_40", infer_variance=True)  #576 (line in Coconut source)

def hasNeighborAdj(g: Gr[T.Any, _coconut_typevar_B_40], v: int, adj: (_coconut.typing.Tuple[_coconut_typevar_B_40, int])) -> bool:  #576 (line in Coconut source)
    """
    hasNeighborAdj :: (Graph gr, Eq b) => gr a b -> Node -> (b, Node) -> Bool
    """  #579 (line in Coconut source)
    return adj in lneighbors(g, v)  #580 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hasNeighborAdj)  #576 (line in Coconut source)


def equal(g: Gr[T.Any, T.Any], h: Gr[T.Any, T.Any]) -> bool:  #583 (line in Coconut source)
    """
    equal :: (Eq a, Eq b, Graph gr) => gr a b -> gr a b -> Bool
    -- the same as ==
    """  #587 (line in Coconut source)
    return g == h  #588 (line in Coconut source)


# Inspecting contexts:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(equal)  #583 (line in Coconut source)


def node_(c: Context[T.Any, T.Any]) -> int:  #594 (line in Coconut source)
    """
    node' :: Context a b -> Node
    """  #597 (line in Coconut source)
    return c[1]  #598 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(node_)  #594 (line in Coconut source)


_coconut_typevar_A_32 = _coconut.typing.TypeVar("_coconut_typevar_A_32", infer_variance=True)  #601 (line in Coconut source)

def lab_(c: Context[_coconut_typevar_A_32, T.Any]) -> _coconut_typevar_A_32:  #601 (line in Coconut source)
    """
    lab' :: Context a b -> a
    """  #604 (line in Coconut source)
    return c[2]  #605 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lab_)  #601 (line in Coconut source)


_coconut_typevar_A_33 = _coconut.typing.TypeVar("_coconut_typevar_A_33", infer_variance=True)  #608 (line in Coconut source)

def labNode_(c: Context[_coconut_typevar_A_33, T.Any]) -> LNode[_coconut_typevar_A_33]:  #608 (line in Coconut source)
    """
    labNode' :: Context a b -> LNode a
    """  #611 (line in Coconut source)
    return (c[1], c[2])  #612 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(labNode_)  #608 (line in Coconut source)


def neighbors_(c: Context[T.Any, T.Any]) -> T.List[int]:  #615 (line in Coconut source)
    """
    neighbors' :: Context a b -> [Node]
    """  #618 (line in Coconut source)
    return [w for _, w in lneighbors_(c)]  #619 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(neighbors_)  #615 (line in Coconut source)


_coconut_typevar_B_41 = _coconut.typing.TypeVar("_coconut_typevar_B_41", infer_variance=True)  #622 (line in Coconut source)

def lneighbors_(c: Context[T.Any, _coconut_typevar_B_41]) -> Adj[_coconut_typevar_B_41]:  #622 (line in Coconut source)
    """
    lneighbors' :: Context a b -> Adj b
    """  #625 (line in Coconut source)
    return [*c[0], *c[3]]  #626 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lneighbors_)  #622 (line in Coconut source)


_coconut_typevar_B_42 = _coconut.typing.TypeVar("_coconut_typevar_B_42", infer_variance=True)  #629 (line in Coconut source)

def lsuc_(c: Context[T.Any, _coconut_typevar_B_42]) -> T.List[(_coconut.typing.Tuple[int, _coconut_typevar_B_42])]:  #629 (line in Coconut source)
    """
    lsuc' :: Context a b -> [(Node, b)]
    """  #632 (line in Coconut source)
    # (loops can be in either part of a context that wasn't made by match)
    _coconut_where_ps_1, _coconut_where_v_4, _coconut_where___0, _coconut_where_ss_1 = c  #635 (line in Coconut source)


    return [(w, l) for l, w in _coconut_where_ss_1] + [(w, l) for l, w in _coconut_where_ps_1 if w == _coconut_where_v_4]  #634 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(lsuc_)  #629 (line in Coconut source)


_coconut_typevar_B_43 = _coconut.typing.TypeVar("_coconut_typevar_B_43", infer_variance=True)  #638 (line in Coconut source)

def lpre_(c: Context[T.Any, _coconut_typevar_B_43]) -> T.List[(_coconut.typing.Tuple[int, _coconut_typevar_B_43])]:  #638 (line in Coconut source)
    """
    lpre' :: Context a b -> [(Node, b)]
    """  #641 (line in Coconut source)
    _coconut_where_ps_2, _coconut_where_v_5, _coconut_where___1, _coconut_where_ss_2 = c  #643 (line in Coconut source)


    return [(w, l) for l, w in _coconut_where_ps_2] + [(w, l) for l, w in _coconut_where_ss_2 if w == _coconut_where_v_5]  #642 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(lpre_)  #638 (line in Coconut source)


def suc_(c: Context[T.Any, T.Any]) -> T.List[int]:  #646 (line in Coconut source)
    """
    suc' :: Context a b -> [Node]
    """  #649 (line in Coconut source)
    return [w for w, _ in lsuc_(c)]  #650 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(suc_)  #646 (line in Coconut source)


def pre_(c: Context[T.Any, T.Any]) -> T.List[int]:  #653 (line in Coconut source)
    """
    pre' :: Context a b -> [Node]
    """  #656 (line in Coconut source)
    return [w for w, _ in lpre_(c)]  #657 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pre_)  #653 (line in Coconut source)


_coconut_typevar_B_44 = _coconut.typing.TypeVar("_coconut_typevar_B_44", infer_variance=True)  #660 (line in Coconut source)

def out_(c: Context[T.Any, _coconut_typevar_B_44]) -> T.List[LEdge[_coconut_typevar_B_44]]:  #660 (line in Coconut source)
    """
    out' :: Context a b -> [LEdge b]
    """  #663 (line in Coconut source)
    return [(c[1], w, l) for w, l in lsuc_(c)]  #664 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(out_)  #660 (line in Coconut source)


_coconut_typevar_B_45 = _coconut.typing.TypeVar("_coconut_typevar_B_45", infer_variance=True)  #667 (line in Coconut source)

def inn_(c: Context[T.Any, _coconut_typevar_B_45]) -> T.List[LEdge[_coconut_typevar_B_45]]:  #667 (line in Coconut source)
    """
    inn' :: Context a b -> [LEdge b]
    """  #670 (line in Coconut source)
    return [(w, c[1], l) for w, l in lpre_(c)]  #671 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(inn_)  #667 (line in Coconut source)


def outdeg_(c: Context[T.Any, T.Any]) -> int:  #674 (line in Coconut source)
    """
    outdeg' :: Context a b -> Int
    """  #677 (line in Coconut source)
    return len(lsuc_(c))  #678 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(outdeg_)  #674 (line in Coconut source)


def indeg_(c: Context[T.Any, T.Any]) -> int:  #681 (line in Coconut source)
    """
    indeg' :: Context a b -> Int
    """  #684 (line in Coconut source)
    return len(lpre_(c))  #685 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(indeg_)  #681 (line in Coconut source)


def deg_(c: Context[T.Any, T.Any]) -> int:  #688 (line in Coconut source)
    """
    deg' :: Context a b -> Int
    """  #691 (line in Coconut source)
    return len(c[0]) + len(c[3])  #692 (line in Coconut source)


# Printing and ordering:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(deg_)  #688 (line in Coconut source)


def prettify(g: Gr[T.Any, T.Any]) -> str:  #698 (line in Coconut source)
    """
    prettify :: (Graph gr, Show a, Show b) => gr a b -> String
    -- a line for each node, such as 1:'a'->[("edge",2)]
    """  #702 (line in Coconut source)
    return "".join([f"{v}:{show(l)}->{show(ss)}\n" for _, v, l, ss in map(_coconut_partial(context, g), nodes(g))])  #703 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(prettify)  #698 (line in Coconut source)


@_coconut_tco  #706 (line in Coconut source)
def prettyPrint(g: Gr[T.Any, T.Any]) -> IO[Unit]:  #706 (line in Coconut source)
    """
    prettyPrint :: (DynGraph gr, Show a, Show b) => gr a b -> IO ()
    """  #709 (line in Coconut source)
    return _coconut_tail_call_of(putStr)(prettify(g))  #710 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(prettyPrint)  #706 (line in Coconut source)


_coconut_typevar_A_34 = _coconut.typing.TypeVar("_coconut_typevar_A_34", infer_variance=True)  #713 (line in Coconut source)
_coconut_typevar_B_46 = _coconut.typing.TypeVar("_coconut_typevar_B_46", infer_variance=True)  #713 (line in Coconut source)
if TYPE_CHECKING:  #713 (line in Coconut source)
    class _coconut_data_fields_OrdGr(_coconut.data_own.lt, _coconut.data_own.le, _coconut.data_own.gt, _coconut.data_own.ge, _coconut.typing.Tuple['Gr[_coconut_typevar_A_34, _coconut_typevar_B_46]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_34, _coconut_typevar_B_46]):  #713 (line in Coconut source)
        __match_args__ = ('unOrdGr',)  #713 (line in Coconut source)
        def __new__(cls, unOrdGr: 'Gr[_coconut_typevar_A_34, _coconut_typevar_B_46]'):  #713 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #713 (line in Coconut source)
        @_coconut.property  #713 (line in Coconut source)
        def unOrdGr(self) -> 'Gr[_coconut_typevar_A_34, _coconut_typevar_B_46]':  #713 (line in Coconut source)
            raise _coconut.NotImplementedError()  #713 (line in Coconut source)
else:  #713 (line in Coconut source)
    class _coconut_data_fields_OrdGr(_coconut.NamedTuple("OrdGr", [("unOrdGr", 'Gr[_coconut_typevar_A_34, _coconut_typevar_B_46]')]), _coconut.typing.Generic[_coconut_typevar_A_34, _coconut_typevar_B_46]):  #713 (line in Coconut source)
        __slots__ = ()  #713 (line in Coconut source)
class OrdGr(_coconut_data_fields_OrdGr[_coconut_typevar_A_34, _coconut_typevar_B_46], _coconut.typing.Generic[_coconut_typevar_A_34, _coconut_typevar_B_46]):  #713 (line in Coconut source)
    """
    newtype OrdGr gr a b = OrdGr {unOrdGr :: gr a b}
    -- graphs ordered by their nodes and then their edges
    """  #717 (line in Coconut source)

    __slots__ = ()  #713 (line in Coconut source)
    _coconut_is_data = True  #713 (line in Coconut source)
    __match_args__ = ('unOrdGr',)  #713 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #713 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #713 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #713 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #713 (line in Coconut source)
    def __eq__(self, other):  #713 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #713 (line in Coconut source)
    def __hash__(self):  #713 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #713 (line in Coconut source)
    if not TYPE_CHECKING:  #713 (line in Coconut source)
        unOrdGr: Gr[_coconut_typevar_A_34, _coconut_typevar_B_46]  #713 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #713 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #713 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #713 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #713 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #713 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #713 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (unOrdGr,) = _coconut.data_field_getters(1)  #713 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #713 (line in Coconut source)

    def __lt__(self, other: T.Any) -> bool:  #719 (line in Coconut source)
        return _ordering_key(self) < _ordering_key(other)  #719 (line in Coconut source)


    def __le__(self, other: T.Any) -> bool:  #721 (line in Coconut source)
        return _ordering_key(self) <= _ordering_key(other)  #721 (line in Coconut source)


    def __gt__(self, other: T.Any) -> bool:  #723 (line in Coconut source)
        return _ordering_key(self) > _ordering_key(other)  #723 (line in Coconut source)


    def __ge__(self, other: T.Any) -> bool:  #725 (line in Coconut source)
        return _ordering_key(self) >= _ordering_key(other)  #725 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('unOrdGr',))  #725 (line in Coconut source)

def _ordering_key(g: OrdGr[T.Any, T.Any]) -> T.Any:  #728 (line in Coconut source)
    return (labNodes(g.unOrdGr), sorted(labEdges(g.unOrdGr)))  #729 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_ordering_key)  #728 (line in Coconut source)


__all__ = [  #733 (line in Coconut source)
    "UNode",  #734 (line in Coconut source)
    "Edge",  #735 (line in Coconut source)
    "UEdge",  #736 (line in Coconut source)
    "MContext",  #737 (line in Coconut source)
    "Decomp",  #738 (line in Coconut source)
    "GDecomp",  #739 (line in Coconut source)
    "UContext",  #740 (line in Coconut source)
    "UDecomp",  #741 (line in Coconut source)
    "Path",  #742 (line in Coconut source)
    "UPath",  #743 (line in Coconut source)
    "Gr",  #744 (line in Coconut source)
    "Node",  #745 (line in Coconut source)
    "LNode",  #746 (line in Coconut source)
    "LEdge",  #747 (line in Coconut source)
    "Adj",  #748 (line in Coconut source)
    "Context",  #749 (line in Coconut source)
    "LPath",  #750 (line in Coconut source)
    "LP",  #751 (line in Coconut source)
    "empty",  #752 (line in Coconut source)
    "isEmpty",  #753 (line in Coconut source)
    "match",  #754 (line in Coconut source)
    "mkGraph",  #755 (line in Coconut source)
    "labNodes",  #756 (line in Coconut source)
    "matchAny",  #757 (line in Coconut source)
    "noNodes",  #758 (line in Coconut source)
    "nodeRange",  #759 (line in Coconut source)
    "labEdges",  #760 (line in Coconut source)
    "insert",  #761 (line in Coconut source)
    "order",  #762 (line in Coconut source)
    "size",  #763 (line in Coconut source)
    "ufold",  #764 (line in Coconut source)
    "gmap",  #765 (line in Coconut source)
    "nmap",  #766 (line in Coconut source)
    "emap",  #767 (line in Coconut source)
    "nemap",  #768 (line in Coconut source)
    "nodes",  #769 (line in Coconut source)
    "edges",  #770 (line in Coconut source)
    "toEdge",  #771 (line in Coconut source)
    "edgeLabel",  #772 (line in Coconut source)
    "toLEdge",  #773 (line in Coconut source)
    "newNodes",  #774 (line in Coconut source)
    "gelem",  #775 (line in Coconut source)
    "insNode",  #776 (line in Coconut source)
    "insEdge",  #777 (line in Coconut source)
    "delNode",  #778 (line in Coconut source)
    "delEdge",  #779 (line in Coconut source)
    "delLEdge",  #780 (line in Coconut source)
    "delAllLEdge",  #781 (line in Coconut source)
    "insNodes",  #782 (line in Coconut source)
    "insEdges",  #783 (line in Coconut source)
    "delNodes",  #784 (line in Coconut source)
    "delEdges",  #785 (line in Coconut source)
    "buildGr",  #786 (line in Coconut source)
    "mkUGraph",  #787 (line in Coconut source)
    "gfiltermap",  #788 (line in Coconut source)
    "labnfilter",  #789 (line in Coconut source)
    "nfilter",  #790 (line in Coconut source)
    "labfilter",  #791 (line in Coconut source)
    "subgraph",  #792 (line in Coconut source)
    "context",  #793 (line in Coconut source)
    "lab",  #794 (line in Coconut source)
    "neighbors",  #795 (line in Coconut source)
    "lneighbors",  #796 (line in Coconut source)
    "suc",  #797 (line in Coconut source)
    "pre",  #798 (line in Coconut source)
    "lsuc",  #799 (line in Coconut source)
    "lpre",  #800 (line in Coconut source)
    "out",  #801 (line in Coconut source)
    "inn",  #802 (line in Coconut source)
    "outdeg",  #803 (line in Coconut source)
    "indeg",  #804 (line in Coconut source)
    "deg",  #805 (line in Coconut source)
    "hasEdge",  #806 (line in Coconut source)
    "hasNeighbor",  #807 (line in Coconut source)
    "hasLEdge",  #808 (line in Coconut source)
    "hasNeighborAdj",  #809 (line in Coconut source)
    "equal",  #810 (line in Coconut source)
    "node_",  #811 (line in Coconut source)
    "lab_",  #812 (line in Coconut source)
    "labNode_",  #813 (line in Coconut source)
    "neighbors_",  #814 (line in Coconut source)
    "lneighbors_",  #815 (line in Coconut source)
    "lsuc_",  #816 (line in Coconut source)
    "lpre_",  #817 (line in Coconut source)
    "suc_",  #818 (line in Coconut source)
    "pre_",  #819 (line in Coconut source)
    "out_",  #820 (line in Coconut source)
    "inn_",  #821 (line in Coconut source)
    "outdeg_",  #822 (line in Coconut source)
    "indeg_",  #823 (line in Coconut source)
    "deg_",  #824 (line in Coconut source)
    "prettify",  #825 (line in Coconut source)
    "prettyPrint",  #826 (line in Coconut source)
    "OrdGr"]  #827 (line in Coconut source)
