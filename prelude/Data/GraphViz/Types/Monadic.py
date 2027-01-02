#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x8662bf2a

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../../prelude-source/Data/GraphViz/Types/Monadic.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.GraphViz.Types.Monadic: generalised graphs from do blocks that have one
statement after another, like Dot code does:

    @do
    async def example() -> DotM[str, Unit]:
        await graphAttrs([RankDir(FromLeft())])
        await cluster(Num(Int(0)), inner)
        await node("start", [shape(MDiamond())])
        await ("start" --> "a0")
        return DotM.__pure__(())

    graph = digraph(Str("G"), example())

mapM_ over a list of actions does the same for a graph without any await.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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



if TYPE_CHECKING:  #18 (line in Coconut source)
    import typing as T  #18 (line in Coconut source)
else:  #18 (line in Coconut source)
    try:  #18 (line in Coconut source)
        T = _coconut.typing  #18 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #18 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #18 (line in Coconut source)

from prelude.base.types import Just  #20 (line in Coconut source)
from prelude.base.types import Maybe  #20 (line in Coconut source)
from prelude.base.types import Nothing  #20 (line in Coconut source)
from prelude.base.types import Unit  #20 (line in Coconut source)
from prelude.Control.Monad.Newtype import MonadNewtype  #21 (line in Coconut source)
from prelude.Control.Monad.Writer import Writer  #22 (line in Coconut source)
from prelude.Control.Monad.Writer import runWriter  #22 (line in Coconut source)
from prelude.Control.Monad.Writer import tell  #22 (line in Coconut source)
from prelude.Data.GraphViz.Attributes.Complete import Attribute  #23 (line in Coconut source)
from prelude.Data.GraphViz.Types import DotEdge  #24 (line in Coconut source)
from prelude.Data.GraphViz.Types import DotNode  #24 (line in Coconut source)
from prelude.Data.GraphViz.Types import EdgeAttrs  #24 (line in Coconut source)
from prelude.Data.GraphViz.Types import GraphAttrs  #24 (line in Coconut source)
from prelude.Data.GraphViz.Types import GraphID  #24 (line in Coconut source)
from prelude.Data.GraphViz.Types import NodeAttrs  #24 (line in Coconut source)
from prelude.Data.GraphViz.Types import Num  #24 (line in Coconut source)
from prelude.Data.GraphViz.Types import Str  #24 (line in Coconut source)
from prelude.Data.GraphViz.Types.Generalised import DE  #34 (line in Coconut source)
from prelude.Data.GraphViz.Types.Generalised import DN  #34 (line in Coconut source)
from prelude.Data.GraphViz.Types.Generalised import GA  #34 (line in Coconut source)
from prelude.Data.GraphViz.Types.Generalised import SG  #34 (line in Coconut source)
from prelude.Data.GraphViz.Types.Generalised import DotGraph  #34 (line in Coconut source)
from prelude.Data.GraphViz.Types.Generalised import DotSG  #34 (line in Coconut source)
from prelude.Data.GraphViz.Types.Generalised import DotStatement  #34 (line in Coconut source)



_coconut_typevar_N_0 = _coconut.typing.TypeVar("_coconut_typevar_N_0", infer_variance=True)  #48 (line in Coconut source)
_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #48 (line in Coconut source)
if TYPE_CHECKING:  #48 (line in Coconut source)
    class _coconut_data_fields_DotM(_coconut.typing.Tuple['Writer[_coconut.typing.Sequence[DotStatement[_coconut_typevar_N_0]], _coconut_typevar_A_0]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_N_0, _coconut_typevar_A_0]):  #48 (line in Coconut source)
        __match_args__ = ('unDotM',)  #48 (line in Coconut source)
        def __new__(cls, unDotM: 'Writer[_coconut.typing.Sequence[DotStatement[_coconut_typevar_N_0]], _coconut_typevar_A_0]'):  #48 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #48 (line in Coconut source)
        @_coconut.property  #48 (line in Coconut source)
        def unDotM(self) -> 'Writer[_coconut.typing.Sequence[DotStatement[_coconut_typevar_N_0]], _coconut_typevar_A_0]':  #48 (line in Coconut source)
            raise _coconut.NotImplementedError()  #48 (line in Coconut source)
else:  #48 (line in Coconut source)
    class _coconut_data_fields_DotM(_coconut.NamedTuple("DotM", [("unDotM", 'Writer[_coconut.typing.Sequence[DotStatement[_coconut_typevar_N_0]], _coconut_typevar_A_0]')]), _coconut.typing.Generic[_coconut_typevar_N_0, _coconut_typevar_A_0]):  #48 (line in Coconut source)
        __slots__ = ()  #48 (line in Coconut source)
class DotM(_coconut_data_fields_DotM[_coconut_typevar_N_0, _coconut_typevar_A_0], MonadNewtype[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_N_0, _coconut_typevar_A_0]):  #48 (line in Coconut source)
    """
    newtype DotM n a = DotM { runDot :: (a, DotStmts n) }
    -- a monad that collects statements
    """  #52 (line in Coconut source)


    #: type Dot n = DotM n ()
    __slots__ = ()  #48 (line in Coconut source)
    _coconut_is_data = True  #48 (line in Coconut source)
    __match_args__ = ('unDotM',)  #48 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #48 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #48 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #48 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #48 (line in Coconut source)
    def __eq__(self, other):  #48 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #48 (line in Coconut source)
    def __hash__(self):  #48 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #48 (line in Coconut source)
    if not TYPE_CHECKING:  #48 (line in Coconut source)
        unDotM: Writer[_coconut.typing.Sequence[DotStatement[_coconut_typevar_N_0]], _coconut_typevar_A_0]  #48 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #48 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #48 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #48 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #48 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #48 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #48 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (unDotM,) = _coconut.data_field_getters(1)  #48 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #48 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #48 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #48 (line in Coconut source)
        __iter_getitem__ = None  #48 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('unDotM',))  #48 (line in Coconut source)

_coconut_typevar_N_1 = _coconut.typing.TypeVar("_coconut_typevar_N_1", infer_variance=True)  #56 (line in Coconut source)
if TYPE_CHECKING:  #56 (line in Coconut source)
    Dot = _coconut.TypeAliasType("Dot", 'DotM[_coconut_typevar_N_1, Unit]', type_params=(_coconut_typevar_N_1,))  # type: _coconut.typing.TypeAlias  #56 (line in Coconut source)
else:  #56 (line in Coconut source)
    Dot = _coconut_type_alias('Dot', 'DotM[_coconut_typevar_N_1, Unit]', _coconut.globals(), None, None, (_coconut_typevar_N_1,))  #56 (line in Coconut source)



_coconut_typevar_N_2 = _coconut.typing.TypeVar("_coconut_typevar_N_2", infer_variance=True)  #59 (line in Coconut source)

def _statements(dot: DotM[_coconut_typevar_N_2, T.Any]) -> T.List[DotStatement[_coconut_typevar_N_2]]:  #59 (line in Coconut source)
    _coconut_where___0, _coconut_where_statements_0 = runWriter(DotM.resolve(dot).unDotM)  #61 (line in Coconut source)


    return list(_coconut_where_statements_0) if _coconut_where_statements_0 else []  #60 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_statements)  #59 (line in Coconut source)


_coconut_typevar_N_3 = _coconut.typing.TypeVar("_coconut_typevar_N_3", infer_variance=True)  #64 (line in Coconut source)

@_coconut_tco  #64 (line in Coconut source)
def _statement(statement: DotStatement[_coconut_typevar_N_3]) -> DotM[_coconut_typevar_N_3, Unit]:  #64 (line in Coconut source)
    return _coconut_tail_call_of(DotM.over)(  #64 (line in Coconut source)
        tell([statement,]))  #65 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_statement)  #64 (line in Coconut source)


_coconut_typevar_N_4 = _coconut.typing.TypeVar("_coconut_typevar_N_4", infer_variance=True)  #69 (line in Coconut source)

@_coconut_tco  #70 (line in Coconut source)
def _make(directed: bool, name: Maybe[GraphID], dot: DotM[_coconut_typevar_N_4, T.Any]) -> DotGraph[_coconut_typevar_N_4]:  #69 (line in Coconut source)
    return _coconut_tail_call_of(DotGraph)(False, directed, name, _statements(dot))  #70 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_make)  #69 (line in Coconut source)


_coconut_typevar_N_5 = _coconut.typing.TypeVar("_coconut_typevar_N_5", infer_variance=True)  #73 (line in Coconut source)

@_coconut_tco  #77 (line in Coconut source)
def digraph(name: GraphID, dot: DotM[_coconut_typevar_N_5, T.Any]) -> DotGraph[_coconut_typevar_N_5]:  #73 (line in Coconut source)
    """
    digraph :: GraphID -> DotM n a -> DotGraph n
    -- a directed graph
    """  #77 (line in Coconut source)
    return _coconut_tail_call_of(_make)(True, Just(name), dot)  #78 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(digraph)  #73 (line in Coconut source)


_coconut_typevar_N_6 = _coconut.typing.TypeVar("_coconut_typevar_N_6", infer_variance=True)  #81 (line in Coconut source)

@_coconut_tco  #84 (line in Coconut source)
def digraph_(dot: DotM[_coconut_typevar_N_6, T.Any]) -> DotGraph[_coconut_typevar_N_6]:  #81 (line in Coconut source)
    """
    digraph' :: DotM n a -> DotGraph n
    """  #84 (line in Coconut source)
    return _coconut_tail_call_of(_make)(True, Nothing(), dot)  #85 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(digraph_)  #81 (line in Coconut source)


_coconut_typevar_N_7 = _coconut.typing.TypeVar("_coconut_typevar_N_7", infer_variance=True)  #88 (line in Coconut source)

@_coconut_tco  #92 (line in Coconut source)
def graph(name: GraphID, dot: DotM[_coconut_typevar_N_7, T.Any]) -> DotGraph[_coconut_typevar_N_7]:  #88 (line in Coconut source)
    """
    graph :: GraphID -> DotM n a -> DotGraph n
    -- an undirected graph
    """  #92 (line in Coconut source)
    return _coconut_tail_call_of(_make)(False, Just(name), dot)  #93 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(graph)  #88 (line in Coconut source)


_coconut_typevar_N_8 = _coconut.typing.TypeVar("_coconut_typevar_N_8", infer_variance=True)  #96 (line in Coconut source)

@_coconut_tco  #99 (line in Coconut source)
def graph_(dot: DotM[_coconut_typevar_N_8, T.Any]) -> DotGraph[_coconut_typevar_N_8]:  #96 (line in Coconut source)
    """
    graph' :: DotM n a -> DotGraph n
    """  #99 (line in Coconut source)
    return _coconut_tail_call_of(_make)(False, Nothing(), dot)  #100 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(graph_)  #96 (line in Coconut source)


@_coconut_tco  #103 (line in Coconut source)
def graphAttrs(attributes: _coconut.typing.Sequence[Attribute]) -> DotM[T.Any, Unit]:  #103 (line in Coconut source)
    """
    graphAttrs :: Attributes -> Dot n
    -- for the graph, or the subgraph that this is in
    """  #107 (line in Coconut source)
    return _coconut_tail_call_of(_statement)(GA(GraphAttrs(attributes)))  #108 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(graphAttrs)  #103 (line in Coconut source)


@_coconut_tco  #111 (line in Coconut source)
def nodeAttrs(attributes: _coconut.typing.Sequence[Attribute]) -> DotM[T.Any, Unit]:  #111 (line in Coconut source)
    """
    nodeAttrs :: Attributes -> Dot n
    -- for the nodes after this
    """  #115 (line in Coconut source)
    return _coconut_tail_call_of(_statement)(GA(NodeAttrs(attributes)))  #116 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nodeAttrs)  #111 (line in Coconut source)


@_coconut_tco  #119 (line in Coconut source)
def edgeAttrs(attributes: _coconut.typing.Sequence[Attribute]) -> DotM[T.Any, Unit]:  #119 (line in Coconut source)
    """
    edgeAttrs :: Attributes -> Dot n
    -- for the edges after this
    """  #123 (line in Coconut source)
    return _coconut_tail_call_of(_statement)(GA(EdgeAttrs(attributes)))  #124 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(edgeAttrs)  #119 (line in Coconut source)


_coconut_typevar_N_9 = _coconut.typing.TypeVar("_coconut_typevar_N_9", infer_variance=True)  #127 (line in Coconut source)

@_coconut_tco  #132 (line in Coconut source)
def _sub(  #127 (line in Coconut source)
    is_cluster: bool,  #128 (line in Coconut source)
    name: Maybe[GraphID],  #129 (line in Coconut source)
    dot: DotM[_coconut_typevar_N_9, T.Any]  #130 (line in Coconut source)
    ) -> DotM[_coconut_typevar_N_9, Unit]:  #131 (line in Coconut source)
    return _coconut_tail_call_of(_statement)(SG(DotSG(is_cluster, name, _statements(dot))))  #132 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sub)  #127 (line in Coconut source)


_coconut_typevar_N_10 = _coconut.typing.TypeVar("_coconut_typevar_N_10", infer_variance=True)  #135 (line in Coconut source)

@_coconut_tco  #138 (line in Coconut source)
def subgraph(name: GraphID, dot: DotM[_coconut_typevar_N_10, T.Any]) -> DotM[_coconut_typevar_N_10, Unit]:  #135 (line in Coconut source)
    """
    subgraph :: GraphID -> DotM n a -> Dot n
    """  #138 (line in Coconut source)
    return _coconut_tail_call_of(_sub)(False, Just(name), dot)  #139 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(subgraph)  #135 (line in Coconut source)


_coconut_typevar_N_11 = _coconut.typing.TypeVar("_coconut_typevar_N_11", infer_variance=True)  #142 (line in Coconut source)

@_coconut_tco  #145 (line in Coconut source)
def anonSubgraph(dot: DotM[_coconut_typevar_N_11, T.Any]) -> DotM[_coconut_typevar_N_11, Unit]:  #142 (line in Coconut source)
    """
    anonSubgraph :: DotM n a -> Dot n
    """  #145 (line in Coconut source)
    return _coconut_tail_call_of(_sub)(False, Nothing(), dot)  #146 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(anonSubgraph)  #142 (line in Coconut source)


_coconut_typevar_N_12 = _coconut.typing.TypeVar("_coconut_typevar_N_12", infer_variance=True)  #149 (line in Coconut source)

@_coconut_tco  #152 (line in Coconut source)
def cluster(name: GraphID, dot: DotM[_coconut_typevar_N_12, T.Any]) -> DotM[_coconut_typevar_N_12, Unit]:  #149 (line in Coconut source)
    """
    cluster :: GraphID -> DotM n a -> Dot n
    """  #152 (line in Coconut source)
    return _coconut_tail_call_of(_sub)(True, Just(name), dot)  #153 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cluster)  #149 (line in Coconut source)


_coconut_typevar_N_13 = _coconut.typing.TypeVar("_coconut_typevar_N_13", infer_variance=True)  #156 (line in Coconut source)

@_coconut_tco  #159 (line in Coconut source)
def node(n: _coconut_typevar_N_13, attributes: _coconut.typing.Sequence[Attribute]) -> DotM[_coconut_typevar_N_13, Unit]:  #156 (line in Coconut source)
    """
    node :: n -> Attributes -> Dot n
    """  #159 (line in Coconut source)
    return _coconut_tail_call_of(_statement)(DN(DotNode(n, attributes)))  #160 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(node)  #156 (line in Coconut source)


_coconut_typevar_N_14 = _coconut.typing.TypeVar("_coconut_typevar_N_14", infer_variance=True)  #163 (line in Coconut source)

@_coconut_tco  #166 (line in Coconut source)
def node_(n: _coconut_typevar_N_14) -> DotM[_coconut_typevar_N_14, Unit]:  #163 (line in Coconut source)
    """
    node' :: n -> Dot n
    """  #166 (line in Coconut source)
    return _coconut_tail_call_of(node)(n, [])  #167 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(node_)  #163 (line in Coconut source)


_coconut_typevar_N_15 = _coconut.typing.TypeVar("_coconut_typevar_N_15", infer_variance=True)  #170 (line in Coconut source)

@_coconut_tco  #173 (line in Coconut source)
def edge(start: _coconut_typevar_N_15, end: _coconut_typevar_N_15, attributes: _coconut.typing.Sequence[Attribute]) -> DotM[_coconut_typevar_N_15, Unit]:  #170 (line in Coconut source)
    """
    edge :: n -> n -> Attributes -> Dot n
    """  #173 (line in Coconut source)
    return _coconut_tail_call_of(_statement)(DE(DotEdge(start, end, attributes)))  #174 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(edge)  #170 (line in Coconut source)


@_coconut_tco  #177 (line in Coconut source)
def _coconut_op_U2d_U2d_U3e(start, end):  #177 (line in Coconut source)
    """
    (-->) :: n -> n -> Dot n
    -- an edge without attributes
    """  #181 (line in Coconut source)
    return _coconut_tail_call_of(edge)(start, end, [])  #182 (line in Coconut source)



@_coconut_tco  #185 (line in Coconut source)
def _coconut_op_U3c_U2d_U3e(start, end):  #185 (line in Coconut source)
    """
    (<->) :: n -> n -> Dot n
    -- (-->), for undirected graphs
    """  #189 (line in Coconut source)
    return _coconut_tail_call_of(edge)(start, end, [])  #190 (line in Coconut source)



__all__ = ["_coconut_op_U2d_U2d_U3e", "_coconut_op_U3c_U2d_U3e",  #193 (line in Coconut source)
    "DotEdge",  #196 (line in Coconut source)
    "DotNode",  #197 (line in Coconut source)
    "EdgeAttrs",  #198 (line in Coconut source)
    "GraphAttrs",  #199 (line in Coconut source)
    "GraphID",  #200 (line in Coconut source)
    "NodeAttrs",  #201 (line in Coconut source)
    "Num",  #202 (line in Coconut source)
    "Str",  #203 (line in Coconut source)
    "DotM",  #204 (line in Coconut source)
    "Dot",  #205 (line in Coconut source)
    "digraph",  #206 (line in Coconut source)
    "digraph_",  #207 (line in Coconut source)
    "graph",  #208 (line in Coconut source)
    "graph_",  #209 (line in Coconut source)
    "graphAttrs",  #210 (line in Coconut source)
    "nodeAttrs",  #211 (line in Coconut source)
    "edgeAttrs",  #212 (line in Coconut source)
    "subgraph",  #213 (line in Coconut source)
    "anonSubgraph",  #214 (line in Coconut source)
    "cluster",  #215 (line in Coconut source)
    "node",  #216 (line in Coconut source)
    "node_",  #217 (line in Coconut source)
    "edge"]  #218 (line in Coconut source)
