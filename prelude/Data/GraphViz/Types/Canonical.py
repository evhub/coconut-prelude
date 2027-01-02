#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xaf8be1fe

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../../prelude-source/Data/GraphViz/Types/Canonical.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.GraphViz.Types.Canonical: graphs whose statements are in an order: global
attributes, then subgraphs, then nodes, and then edges. It's what dot -Tcanon
prints, and what Data.GraphViz's functions make.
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



if TYPE_CHECKING:  #7 (line in Coconut source)
    import typing as T  #7 (line in Coconut source)
else:  #7 (line in Coconut source)
    try:  #7 (line in Coconut source)
        T = _coconut.typing  #7 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #7 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #7 (line in Coconut source)

from prelude.base.deriving import Ord  #9 (line in Coconut source)
from prelude.base.deriving import Read  #9 (line in Coconut source)
from prelude.base.deriving import deriving  #9 (line in Coconut source)
from prelude.base.do_notation import do  #10 (line in Coconut source)
from prelude.base.types import Maybe  #11 (line in Coconut source)
from prelude.Data.GraphViz.Internal.State import GraphAttribute  #12 (line in Coconut source)
from prelude.Data.GraphViz.Internal.Util import noItems  #13 (line in Coconut source)
from prelude.Data.GraphViz.Parsing import Parse  #14 (line in Coconut source)
from prelude.Data.GraphViz.Parsing import newline_  #14 (line in Coconut source)
from prelude.Data.GraphViz.Parsing import sepBy  #14 (line in Coconut source)
from prelude.Data.GraphViz.Parsing import then  #14 (line in Coconut source)
from prelude.Data.GraphViz.Parsing import tryParseList  #14 (line in Coconut source)
from prelude.Data.GraphViz.Parsing import whitespace  #14 (line in Coconut source)
from prelude.Data.GraphViz.Printing import DotCode  #22 (line in Coconut source)
from prelude.Data.GraphViz.Printing import unqtDot  #22 (line in Coconut source)
from prelude.Data.GraphViz.Printing import unqtListToDot  #22 (line in Coconut source)
from prelude.Data.GraphViz.Printing import vcat  #22 (line in Coconut source)
from prelude.Data.GraphViz.Types import DotEdge  #23 (line in Coconut source)
from prelude.Data.GraphViz.Types import DotNode  #23 (line in Coconut source)
from prelude.Data.GraphViz.Types import DotRepr  #23 (line in Coconut source)
from prelude.Data.GraphViz.Types import EdgeAttrs  #23 (line in Coconut source)
from prelude.Data.GraphViz.Types import GlobalAttributes  #23 (line in Coconut source)
from prelude.Data.GraphViz.Types import GraphAttrs  #23 (line in Coconut source)
from prelude.Data.GraphViz.Types import GraphID  #23 (line in Coconut source)
from prelude.Data.GraphViz.Types import NodeAttrs  #23 (line in Coconut source)
from prelude.Data.GraphViz.Types import Num  #23 (line in Coconut source)
from prelude.Data.GraphViz.Types import Str  #23 (line in Coconut source)
from prelude.Data.GraphViz.Types.Internal.Common import parseBracesBased  #35 (line in Coconut source)
from prelude.Data.GraphViz.Types.Internal.Common import parseGraphID  #35 (line in Coconut source)
from prelude.Data.GraphViz.Types.Internal.Common import parseSubGraph  #35 (line in Coconut source)
from prelude.Data.GraphViz.Types.Internal.Common import printGraphID  #35 (line in Coconut source)
from prelude.Data.GraphViz.Types.Internal.Common import printStmtBased  #35 (line in Coconut source)
from prelude.Data.GraphViz.Types.Internal.Common import printSubGraphID  #35 (line in Coconut source)
from prelude.Data.GraphViz.Types.Internal.Common import subGraphType  #35 (line in Coconut source)
from prelude.Data.GraphViz.Types.Internal.Renumber import renumber  #44 (line in Coconut source)
from prelude.typevars import TypeForm  #45 (line in Coconut source)


_coconut_typevar_N_0 = _coconut.typing.TypeVar("_coconut_typevar_N_0", infer_variance=True)  #49 (line in Coconut source)
_coconut_typevar_M_0 = _coconut.typing.TypeVar("_coconut_typevar_M_0", infer_variance=True)  #61 (line in Coconut source)
if TYPE_CHECKING:  #49 (line in Coconut source)
    class _coconut_data_fields_DotGraph(_coconut.typing.Tuple['bool', 'bool', 'Maybe[GraphID]', 'DotStmts[_coconut_typevar_N_0]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_N_0]):  #49 (line in Coconut source)
        __match_args__ = ('strictGraph', 'directedGraph', 'graphID', 'graphStatements')  #49 (line in Coconut source)
        def __new__(cls,  #49 (line in Coconut source)
            strictGraph: 'bool',  #50 (line in Coconut source)
            directedGraph: 'bool',  #51 (line in Coconut source)
            graphID: 'Maybe[GraphID]',  #52 (line in Coconut source)
            graphStatements: 'DotStmts[_coconut_typevar_N_0]'):  #53 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #49 (line in Coconut source)
        @_coconut.property  #49 (line in Coconut source)
        def strictGraph(self) -> 'bool':  #49 (line in Coconut source)
            raise _coconut.NotImplementedError()  #49 (line in Coconut source)
        @_coconut.property  #49 (line in Coconut source)
        def directedGraph(self) -> 'bool':  #49 (line in Coconut source)
            raise _coconut.NotImplementedError()  #49 (line in Coconut source)
        @_coconut.property  #49 (line in Coconut source)
        def graphID(self) -> 'Maybe[GraphID]':  #49 (line in Coconut source)
            raise _coconut.NotImplementedError()  #49 (line in Coconut source)
        @_coconut.property  #49 (line in Coconut source)
        def graphStatements(self) -> 'DotStmts[_coconut_typevar_N_0]':  #49 (line in Coconut source)
            raise _coconut.NotImplementedError()  #49 (line in Coconut source)
else:  #49 (line in Coconut source)
    class _coconut_data_fields_DotGraph(_coconut.NamedTuple("DotGraph", [("strictGraph", 'bool'), ("directedGraph", 'bool'), ("graphID", 'Maybe[GraphID]'), ("graphStatements", 'DotStmts[_coconut_typevar_N_0]')]), _coconut.typing.Generic[_coconut_typevar_N_0]):  #49 (line in Coconut source)
        __slots__ = ()  #49 (line in Coconut source)
@deriving(Ord, Read)  #48 (line in Coconut source)
class DotGraph(_coconut_data_fields_DotGraph[_coconut_typevar_N_0],  #49 (line in Coconut source)
    DotRepr[_coconut_typevar_N_0], _coconut.typing.Generic[_coconut_typevar_N_0]):  #54 (line in Coconut source)
    """
    data DotGraph n = DotGraph {strictGraph, directedGraph :: Bool,
                                graphID :: Maybe GraphID, graphStatements :: DotStatements n}
    """  #58 (line in Coconut source)
    __slots__ = ()  #49 (line in Coconut source)
    _coconut_is_data = True  #49 (line in Coconut source)
    __match_args__ = ('strictGraph', 'directedGraph', 'graphID', 'graphStatements')  #49 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #49 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #49 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #49 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #49 (line in Coconut source)
    def __eq__(self, other):  #49 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #49 (line in Coconut source)
    def __hash__(self):  #49 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #49 (line in Coconut source)
    if not TYPE_CHECKING:  #49 (line in Coconut source)
        strictGraph: bool  #49 (line in Coconut source)
        directedGraph: bool  #49 (line in Coconut source)
        graphID: Maybe[GraphID]  #49 (line in Coconut source)
        graphStatements: DotStmts[_coconut_typevar_N_0]  #49 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #49 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #49 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #49 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #49 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #49 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #49 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (strictGraph, directedGraph, graphID, graphStatements,) = _coconut.data_field_getters(4)  #49 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #49 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #49 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #49 (line in Coconut source)
        __iter_getitem__ = None  #49 (line in Coconut source)
    __record_syntax__ = True  #59 (line in Coconut source)

    @_coconut_tco  #61 (line in Coconut source)
    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_N_0], _coconut_typevar_M_0]) -> DotGraph[_coconut_typevar_M_0]:  #61 (line in Coconut source)
        return _coconut_tail_call_of(DotGraph)(  #62 (line in Coconut source)
            self.strictGraph,  #63 (line in Coconut source)
            self.directedGraph,  #64 (line in Coconut source)
            self.graphID,  #65 (line in Coconut source)
            self.graphStatements.__fmap__(func))  #66 (line in Coconut source)


    @_coconut_tco  #69 (line in Coconut source)
    def __items__(self) -> _coconut.typing.Iterable[T.Any]:  #69 (line in Coconut source)
        return _coconut_tail_call_of(self.graphStatements.__items__)()  #69 (line in Coconut source)


    @staticmethod  #71 (line in Coconut source)
    def __fromCanonical__(graph: DotGraph[T.Any]) -> DotGraph[T.Any]:  #72 (line in Coconut source)
        return graph  #72 (line in Coconut source)


    @staticmethod  #74 (line in Coconut source)
    @_coconut_tco  #75 (line in Coconut source)
    def __fromGeneralised__(graph: T.Any) -> DotGraph[T.Any]:  #75 (line in Coconut source)
        from prelude.Data.GraphViz.Algorithms import canonicalise  #76 (line in Coconut source)

        return _coconut_tail_call_of(canonicalise)(graph)  #78 (line in Coconut source)


    @_coconut_tco  #80 (line in Coconut source)
    def __unAnonymise__(self) -> DotGraph[_coconut_typevar_N_0]:  #80 (line in Coconut source)
        return _coconut_tail_call_of(renumber)(self)  #80 (line in Coconut source)


    @_coconut_tco  #82 (line in Coconut source)
    def __unqtDot__(self) -> DotCode:  #82 (line in Coconut source)
        return _coconut_tail_call_of(printStmtBased)(  #83 (line in Coconut source)
            GraphAttribute(),  #84 (line in Coconut source)
            printGraphID(self.strictGraph, self.directedGraph, self.graphID),  #85 (line in Coconut source)
            unqtDot(self.graphStatements))  #86 (line in Coconut source)


    @_coconut_tco  #89 (line in Coconut source)
    def __toDot__(self) -> DotCode:  #89 (line in Coconut source)
        return _coconut_tail_call_of(unqtDot)(self)  #89 (line in Coconut source)


    @staticmethod  #91 (line in Coconut source)
    @do  #92 (line in Coconut source)
    @_coconut_lazy_annotated_method  #93 (line in Coconut source)
    async def __parseUnqt__(tp: TypeForm[T.Any]=str) -> Parse[DotGraph[T.Any]]:  #93 (line in Coconut source)
        strict, directed, name = await parseGraphID()  #94 (line in Coconut source)
        statements = await parseBracesBased(GraphAttribute(), DotStmts.__parseUnqt__(tp))  #95 (line in Coconut source)
        return Parse.__pure__(DotGraph(strict, directed, name, statements))  #96 (line in Coconut source)


    @staticmethod  #98 (line in Coconut source)
    @_coconut_tco  #99 (line in Coconut source)
    def __parse__(tp: TypeForm[T.Any]=str) -> Parse[DotGraph[T.Any]]:  #99 (line in Coconut source)
        return _coconut_tail_call_of(DotGraph.__parseUnqt__)(tp)  #100 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('strictGraph', 'directedGraph', 'graphID', 'graphStatements'))  #100 (line in Coconut source)

_coconut_typevar_N_1 = _coconut.typing.TypeVar("_coconut_typevar_N_1", infer_variance=True)  #104 (line in Coconut source)
_coconut_typevar_M_1 = _coconut.typing.TypeVar("_coconut_typevar_M_1", infer_variance=True)  #116 (line in Coconut source)
if TYPE_CHECKING:  #104 (line in Coconut source)
    class _coconut_data_fields_DotStmts(_coconut.typing.Tuple['_coconut.typing.Sequence[GlobalAttributes]', '_coconut.typing.Sequence[DotSG[_coconut_typevar_N_1]]', '_coconut.typing.Sequence[DotNode[_coconut_typevar_N_1]]', '_coconut.typing.Sequence[DotEdge[_coconut_typevar_N_1]]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_N_1]):  #104 (line in Coconut source)
        __match_args__ = ('attrStmts', 'subGraphs', 'nodeStmts', 'edgeStmts')  #104 (line in Coconut source)
        def __new__(cls,  #104 (line in Coconut source)
            attrStmts: '_coconut.typing.Sequence[GlobalAttributes]',  #105 (line in Coconut source)
            subGraphs: '_coconut.typing.Sequence[DotSG[_coconut_typevar_N_1]]',  #106 (line in Coconut source)
            nodeStmts: '_coconut.typing.Sequence[DotNode[_coconut_typevar_N_1]]',  #107 (line in Coconut source)
            edgeStmts: '_coconut.typing.Sequence[DotEdge[_coconut_typevar_N_1]]'):  #108 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #104 (line in Coconut source)
        @_coconut.property  #104 (line in Coconut source)
        def attrStmts(self) -> '_coconut.typing.Sequence[GlobalAttributes]':  #104 (line in Coconut source)
            raise _coconut.NotImplementedError()  #104 (line in Coconut source)
        @_coconut.property  #104 (line in Coconut source)
        def subGraphs(self) -> '_coconut.typing.Sequence[DotSG[_coconut_typevar_N_1]]':  #104 (line in Coconut source)
            raise _coconut.NotImplementedError()  #104 (line in Coconut source)
        @_coconut.property  #104 (line in Coconut source)
        def nodeStmts(self) -> '_coconut.typing.Sequence[DotNode[_coconut_typevar_N_1]]':  #104 (line in Coconut source)
            raise _coconut.NotImplementedError()  #104 (line in Coconut source)
        @_coconut.property  #104 (line in Coconut source)
        def edgeStmts(self) -> '_coconut.typing.Sequence[DotEdge[_coconut_typevar_N_1]]':  #104 (line in Coconut source)
            raise _coconut.NotImplementedError()  #104 (line in Coconut source)
else:  #104 (line in Coconut source)
    class _coconut_data_fields_DotStmts(_coconut.NamedTuple("DotStmts", [("attrStmts", '_coconut.typing.Sequence[GlobalAttributes]'), ("subGraphs", '_coconut.typing.Sequence[DotSG[_coconut_typevar_N_1]]'), ("nodeStmts", '_coconut.typing.Sequence[DotNode[_coconut_typevar_N_1]]'), ("edgeStmts", '_coconut.typing.Sequence[DotEdge[_coconut_typevar_N_1]]')]), _coconut.typing.Generic[_coconut_typevar_N_1]):  #104 (line in Coconut source)
        __slots__ = ()  #104 (line in Coconut source)
@deriving(Ord, Read)  #103 (line in Coconut source)
class DotStmts(_coconut_data_fields_DotStmts[_coconut_typevar_N_1], _coconut.typing.Generic[_coconut_typevar_N_1]):  #104 (line in Coconut source)
    """
    data DotStatements n = DotStmts {attrStmts :: [GlobalAttributes], subGraphs :: [DotSubGraph n],
                                     nodeStmts :: [DotNode n], edgeStmts :: [DotEdge n]}
    """  #113 (line in Coconut source)
    __slots__ = ()  #104 (line in Coconut source)
    _coconut_is_data = True  #104 (line in Coconut source)
    __match_args__ = ('attrStmts', 'subGraphs', 'nodeStmts', 'edgeStmts')  #104 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #104 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #104 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #104 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #104 (line in Coconut source)
    def __eq__(self, other):  #104 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #104 (line in Coconut source)
    def __hash__(self):  #104 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #104 (line in Coconut source)
    if not TYPE_CHECKING:  #104 (line in Coconut source)
        attrStmts: _coconut.typing.Sequence[GlobalAttributes]  #104 (line in Coconut source)
        subGraphs: _coconut.typing.Sequence[DotSG[_coconut_typevar_N_1]]  #104 (line in Coconut source)
        nodeStmts: _coconut.typing.Sequence[DotNode[_coconut_typevar_N_1]]  #104 (line in Coconut source)
        edgeStmts: _coconut.typing.Sequence[DotEdge[_coconut_typevar_N_1]]  #104 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #104 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #104 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #104 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #104 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #104 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #104 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (attrStmts, subGraphs, nodeStmts, edgeStmts,) = _coconut.data_field_getters(4)  #104 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #104 (line in Coconut source)
    def __new__(cls,  #104 (line in Coconut source)
        attrStmts: _coconut.typing.Sequence[GlobalAttributes]=noItems,  #105 (line in Coconut source)
        subGraphs: _coconut.typing.Sequence[DotSG[_coconut_typevar_N_1]]=noItems,  #106 (line in Coconut source)
        nodeStmts: _coconut.typing.Sequence[DotNode[_coconut_typevar_N_1]]=noItems,  #107 (line in Coconut source)
        edgeStmts: _coconut.typing.Sequence[DotEdge[_coconut_typevar_N_1]]=noItems):  #108 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (attrStmts, subGraphs, nodeStmts, edgeStmts))  #104 (line in Coconut source)
    if not TYPE_CHECKING:  #104 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3]}  #104 (line in Coconut source)
        _field_defaults = {"attrStmts": __new__.__defaults__[0], "subGraphs": __new__.__defaults__[1], "nodeStmts": __new__.__defaults__[2], "edgeStmts": __new__.__defaults__[3]}  #104 (line in Coconut source)
    __record_syntax__ = True  #114 (line in Coconut source)

    @_coconut_tco  #116 (line in Coconut source)
    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_N_1], _coconut_typevar_M_1]) -> DotStmts[_coconut_typevar_M_1]:  #116 (line in Coconut source)
        return _coconut_tail_call_of(DotStmts)(  #117 (line in Coconut source)
            self.attrStmts,  #118 (line in Coconut source)
            [sub.__fmap__(func) for sub in self.subGraphs],  #119 (line in Coconut source)
            [node.__fmap__(func) for node in self.nodeStmts],  #120 (line in Coconut source)
            [edge.__fmap__(func) for edge in self.edgeStmts])  #121 (line in Coconut source)


    def __items__(self) -> _coconut.typing.Iterable[T.Any]:  #124 (line in Coconut source)
        return _coconut_chain(_coconut_lazy_list(_coconut_func() for _coconut_func in (lambda: self.attrStmts, lambda: self.subGraphs, lambda: self.nodeStmts, lambda: self.edgeStmts)))  #125 (line in Coconut source)


    @_coconut_tco  #127 (line in Coconut source)
    def __unqtDot__(self) -> DotCode:  #127 (line in Coconut source)
        return _coconut_tail_call_of(vcat)(  #128 (line in Coconut source)
            (unqtListToDot(statements)  #129 (line in Coconut source)
            for statements in (  #130 (line in Coconut source)
                self.attrStmts,  #131 (line in Coconut source)
                self.subGraphs,  #132 (line in Coconut source)
                self.nodeStmts,  #133 (line in Coconut source)
                self.edgeStmts)))  #134 (line in Coconut source)


    @staticmethod  #138 (line in Coconut source)
    @do  #139 (line in Coconut source)
    @_coconut_lazy_annotated_method  #140 (line in Coconut source)
    async def __parseUnqt__(tp: TypeForm[T.Any]=str) -> Parse[DotStmts[T.Any]]:  #140 (line in Coconut source)
        attributes = await tryParseList(GlobalAttributes)  #141 (line in Coconut source)
        await newline_  #142 (line in Coconut source)
        _coconut_type_expr_0 = lambda: not TYPE_CHECKING and DotSG[tp]  # type: ignore  #143 (line in Coconut source)
        subs = await tryParseList(_coconut.Annotated['DotSG[tp]', _coconut_type_expr_0])  # type: ignore  #143 (line in Coconut source)
        await newline_  #144 (line in Coconut source)
        _coconut_type_expr_1 = lambda: not TYPE_CHECKING and DotNode[tp]  # type: ignore  #145 (line in Coconut source)
        nodes = await tryParseList(_coconut.Annotated['DotNode[tp]', _coconut_type_expr_1])  # type: ignore  #145 (line in Coconut source)
        await newline_  #146 (line in Coconut source)
        _coconut_type_expr_2 = lambda: not TYPE_CHECKING and DotEdge[tp]  # type: ignore  #147 (line in Coconut source)
        edges = await tryParseList(_coconut.Annotated['DotEdge[tp]', _coconut_type_expr_2])  # type: ignore  #147 (line in Coconut source)
        return Parse.__pure__(DotStmts(attributes, subs, nodes, edges))  #148 (line in Coconut source)


    @staticmethod  #150 (line in Coconut source)
    @_coconut_tco  #151 (line in Coconut source)
    def __parse__(tp: TypeForm[T.Any]=str) -> Parse[DotStmts[T.Any]]:  #151 (line in Coconut source)
        return _coconut_tail_call_of(DotStmts.__parseUnqt__(tp).adjustErr)((_coconut_left_section(_coconut.operator.add, "Not a valid set of statements\n\t")))  #152 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('attrStmts', 'subGraphs', 'nodeStmts', 'edgeStmts'))  #152 (line in Coconut source)

_coconut_typevar_N_2 = _coconut.typing.TypeVar("_coconut_typevar_N_2", infer_variance=True)  #156 (line in Coconut source)
_coconut_typevar_M_2 = _coconut.typing.TypeVar("_coconut_typevar_M_2", infer_variance=True)  #167 (line in Coconut source)
if TYPE_CHECKING:  #156 (line in Coconut source)
    class _coconut_data_fields_DotSG(_coconut.typing.Tuple['bool', 'Maybe[GraphID]', 'DotStmts[_coconut_typevar_N_2]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_N_2]):  #156 (line in Coconut source)
        __match_args__ = ('isCluster', 'subGraphID', 'subGraphStmts')  #156 (line in Coconut source)
        def __new__(cls,  #156 (line in Coconut source)
            isCluster: 'bool',  #157 (line in Coconut source)
            subGraphID: 'Maybe[GraphID]',  #158 (line in Coconut source)
            subGraphStmts: 'DotStmts[_coconut_typevar_N_2]'):  #159 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #156 (line in Coconut source)
        @_coconut.property  #156 (line in Coconut source)
        def isCluster(self) -> 'bool':  #156 (line in Coconut source)
            raise _coconut.NotImplementedError()  #156 (line in Coconut source)
        @_coconut.property  #156 (line in Coconut source)
        def subGraphID(self) -> 'Maybe[GraphID]':  #156 (line in Coconut source)
            raise _coconut.NotImplementedError()  #156 (line in Coconut source)
        @_coconut.property  #156 (line in Coconut source)
        def subGraphStmts(self) -> 'DotStmts[_coconut_typevar_N_2]':  #156 (line in Coconut source)
            raise _coconut.NotImplementedError()  #156 (line in Coconut source)
else:  #156 (line in Coconut source)
    class _coconut_data_fields_DotSG(_coconut.NamedTuple("DotSG", [("isCluster", 'bool'), ("subGraphID", 'Maybe[GraphID]'), ("subGraphStmts", 'DotStmts[_coconut_typevar_N_2]')]), _coconut.typing.Generic[_coconut_typevar_N_2]):  #156 (line in Coconut source)
        __slots__ = ()  #156 (line in Coconut source)
@deriving(Ord, Read)  #155 (line in Coconut source)
class DotSG(_coconut_data_fields_DotSG[_coconut_typevar_N_2], _coconut.typing.Generic[_coconut_typevar_N_2]):  #156 (line in Coconut source)
    """
    data DotSubGraph n = DotSG {isCluster :: Bool, subGraphID :: Maybe GraphID,
                                subGraphStmts :: DotStatements n}
    """  #164 (line in Coconut source)
    __slots__ = ()  #156 (line in Coconut source)
    _coconut_is_data = True  #156 (line in Coconut source)
    __match_args__ = ('isCluster', 'subGraphID', 'subGraphStmts')  #156 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #156 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #156 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #156 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #156 (line in Coconut source)
    def __eq__(self, other):  #156 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #156 (line in Coconut source)
    def __hash__(self):  #156 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #156 (line in Coconut source)
    if not TYPE_CHECKING:  #156 (line in Coconut source)
        isCluster: bool  #156 (line in Coconut source)
        subGraphID: Maybe[GraphID]  #156 (line in Coconut source)
        subGraphStmts: DotStmts[_coconut_typevar_N_2]  #156 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #156 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #156 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #156 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #156 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #156 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #156 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (isCluster, subGraphID, subGraphStmts,) = _coconut.data_field_getters(3)  #156 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #156 (line in Coconut source)
    __record_syntax__ = True  #165 (line in Coconut source)

    @_coconut_tco  #167 (line in Coconut source)
    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_N_2], _coconut_typevar_M_2]) -> DotSG[_coconut_typevar_M_2]:  #167 (line in Coconut source)
        return _coconut_tail_call_of(DotSG)(self.isCluster, self.subGraphID, self.subGraphStmts.__fmap__(func))  #168 (line in Coconut source)


    @_coconut_tco  #170 (line in Coconut source)
    def __items__(self) -> _coconut.typing.Iterable[T.Any]:  #170 (line in Coconut source)
        return _coconut_tail_call_of(self.subGraphStmts.__items__)()  #170 (line in Coconut source)


    @_coconut_tco  #172 (line in Coconut source)
    def __unqtDot__(self) -> DotCode:  #172 (line in Coconut source)
        return _coconut_tail_call_of(printStmtBased)(  #173 (line in Coconut source)
            subGraphType(self.isCluster),  #174 (line in Coconut source)
            printSubGraphID(self.isCluster, self.subGraphID),  #175 (line in Coconut source)
            unqtDot(self.subGraphStmts))  #176 (line in Coconut source)


    @staticmethod  #179 (line in Coconut source)
    @_coconut_tco  #180 (line in Coconut source)
    def __unqtListToDot__(subs: _coconut.typing.Sequence[DotSG[T.Any]]) -> DotCode:  #180 (line in Coconut source)
        return _coconut_tail_call_of(vcat)(map(unqtDot, subs))  #180 (line in Coconut source)


    @staticmethod  #182 (line in Coconut source)
    @_coconut_tco  #183 (line in Coconut source)
    def __listToDot__(subs: _coconut.typing.Sequence[DotSG[T.Any]]) -> DotCode:  #183 (line in Coconut source)
        return _coconut_tail_call_of(unqtListToDot)(subs)  #183 (line in Coconut source)


    @staticmethod  #185 (line in Coconut source)
    @_coconut_tco  #186 (line in Coconut source)
    def __parseUnqt__(tp: TypeForm[T.Any]=str) -> Parse[DotSG[T.Any]]:  #186 (line in Coconut source)
        return _coconut_tail_call_of(Parse)(  #186 (line in Coconut source)
            lambda gs, s, pos: parseSubGraph(DotSG, DotStmts.__parseUnqt__(tp)).run(gs, s, pos))  #187 (line in Coconut source)


    @staticmethod  #190 (line in Coconut source)
    @_coconut_tco  #191 (line in Coconut source)
    def __parse__(tp: TypeForm[T.Any]=str) -> Parse[DotSG[T.Any]]:  #191 (line in Coconut source)
        return _coconut_tail_call_of(DotSG.__parseUnqt__(tp).adjustErr)((_coconut_left_section(_coconut.operator.add, "Not a valid Sub Graph\n\t")))  #192 (line in Coconut source)


    @staticmethod  #194 (line in Coconut source)
    @_coconut_tco  #195 (line in Coconut source)
    def __parseUnqtList__(tp: TypeForm[T.Any]=str) -> Parse[T.List[DotSG[T.Any]]]:  #195 (line in Coconut source)
        return _coconut_tail_call_of(sepBy)(then(whitespace, DotSG.__parseUnqt__(tp)), newline_)  #196 (line in Coconut source)


    @staticmethod  #198 (line in Coconut source)
    @_coconut_tco  #199 (line in Coconut source)
    def __parseList__(tp: TypeForm[T.Any]=str) -> Parse[T.List[DotSG[T.Any]]]:  #199 (line in Coconut source)
        return _coconut_tail_call_of(DotSG.__parseUnqtList__)(tp)  #200 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('isCluster', 'subGraphID', 'subGraphStmts'))  #200 (line in Coconut source)

_coconut_typevar_N_3 = _coconut.typing.TypeVar("_coconut_typevar_N_3", infer_variance=True)  #203 (line in Coconut source)
if TYPE_CHECKING:  #203 (line in Coconut source)
    DotStatements = _coconut.TypeAliasType("DotStatements", 'DotStmts[_coconut_typevar_N_3]', type_params=(_coconut_typevar_N_3,))  # type: _coconut.typing.TypeAlias  #203 (line in Coconut source)
else:  #203 (line in Coconut source)
    DotStatements = _coconut_type_alias('DotStatements', 'DotStmts[_coconut_typevar_N_3]', _coconut.globals(), None, None, (_coconut_typevar_N_3,))  #203 (line in Coconut source)

_coconut_typevar_N_4 = _coconut.typing.TypeVar("_coconut_typevar_N_4", infer_variance=True)  #204 (line in Coconut source)
if TYPE_CHECKING:  #204 (line in Coconut source)
    DotSubGraph = _coconut.TypeAliasType("DotSubGraph", 'DotSG[_coconut_typevar_N_4]', type_params=(_coconut_typevar_N_4,))  # type: _coconut.typing.TypeAlias  #204 (line in Coconut source)
else:  #204 (line in Coconut source)
    DotSubGraph = _coconut_type_alias('DotSubGraph', 'DotSG[_coconut_typevar_N_4]', _coconut.globals(), None, None, (_coconut_typevar_N_4,))  #204 (line in Coconut source)



__all__ = [  #207 (line in Coconut source)
    "DotEdge",  #208 (line in Coconut source)
    "DotNode",  #209 (line in Coconut source)
    "DotRepr",  #210 (line in Coconut source)
    "EdgeAttrs",  #211 (line in Coconut source)
    "GlobalAttributes",  #212 (line in Coconut source)
    "GraphAttrs",  #213 (line in Coconut source)
    "GraphID",  #214 (line in Coconut source)
    "NodeAttrs",  #215 (line in Coconut source)
    "Num",  #216 (line in Coconut source)
    "Str",  #217 (line in Coconut source)
    "DotGraph",  #218 (line in Coconut source)
    "DotStmts",  #219 (line in Coconut source)
    "DotStatements",  #220 (line in Coconut source)
    "DotSG",  #221 (line in Coconut source)
    "DotSubGraph"]  #222 (line in Coconut source)
