#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x734c4104

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../../prelude-source/Data/GraphViz/Types/Generalised.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.GraphViz.Types.Generalised: graphs with statements of any kind in any
order, which every graph in Dot code can be read as. Global attributes are only
for what comes after them.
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
from prelude.base.instances import method  #11 (line in Coconut source)
from prelude.base.types import Maybe  #12 (line in Coconut source)
from prelude.Data.GraphViz.Internal.State import GraphAttribute  #13 (line in Coconut source)
from prelude.Data.GraphViz.Parsing import Parse  #14 (line in Coconut source)
from prelude.Data.GraphViz.Parsing import newline_  #14 (line in Coconut source)
from prelude.Data.GraphViz.Parsing import oneOf  #14 (line in Coconut source)
from prelude.Data.GraphViz.Parsing import parseUnqt  #14 (line in Coconut source)
from prelude.Data.GraphViz.Parsing import sepBy  #14 (line in Coconut source)
from prelude.Data.GraphViz.Parsing import then  #14 (line in Coconut source)
from prelude.Data.GraphViz.Parsing import whitespace  #14 (line in Coconut source)
from prelude.Data.GraphViz.Parsing import wrapWhitespace  #14 (line in Coconut source)
from prelude.Data.GraphViz.Printing import DotCode  #24 (line in Coconut source)
from prelude.Data.GraphViz.Printing import unqtDot  #24 (line in Coconut source)
from prelude.Data.GraphViz.Printing import unqtListToDot  #24 (line in Coconut source)
from prelude.Data.GraphViz.Printing import vcat  #24 (line in Coconut source)
from prelude.Data.GraphViz.Types import DotEdge  #25 (line in Coconut source)
from prelude.Data.GraphViz.Types import DotNode  #25 (line in Coconut source)
from prelude.Data.GraphViz.Types import DotRepr  #25 (line in Coconut source)
from prelude.Data.GraphViz.Types import EdgeAttrs  #25 (line in Coconut source)
from prelude.Data.GraphViz.Types import GlobalAttributes  #25 (line in Coconut source)
from prelude.Data.GraphViz.Types import GraphAttrs  #25 (line in Coconut source)
from prelude.Data.GraphViz.Types import GraphID  #25 (line in Coconut source)
from prelude.Data.GraphViz.Types import NodeAttrs  #25 (line in Coconut source)
from prelude.Data.GraphViz.Types import Num  #25 (line in Coconut source)
from prelude.Data.GraphViz.Types import Str  #25 (line in Coconut source)
from prelude.Data.GraphViz.Types import Canonical as _C  #37 (line in Coconut source)
from prelude.Data.GraphViz.Types.Internal.Common import parseBracesBased  #38 (line in Coconut source)
from prelude.Data.GraphViz.Types.Internal.Common import parseEdgeLine  #38 (line in Coconut source)
from prelude.Data.GraphViz.Types.Internal.Common import parseGraphID  #38 (line in Coconut source)
from prelude.Data.GraphViz.Types.Internal.Common import parseStatements  #38 (line in Coconut source)
from prelude.Data.GraphViz.Types.Internal.Common import parseSubGraph  #38 (line in Coconut source)
from prelude.Data.GraphViz.Types.Internal.Common import printGraphID  #38 (line in Coconut source)
from prelude.Data.GraphViz.Types.Internal.Common import printStmtBased  #38 (line in Coconut source)
from prelude.Data.GraphViz.Types.Internal.Common import printSubGraphID  #38 (line in Coconut source)
from prelude.Data.GraphViz.Types.Internal.Common import subGraphType  #38 (line in Coconut source)
from prelude.Data.GraphViz.Types.Internal.Renumber import renumber  #49 (line in Coconut source)
from prelude.typevars import TypeForm  #50 (line in Coconut source)
from prelude.util import type_parts  #51 (line in Coconut source)


_coconut_typevar_N_0 = _coconut.typing.TypeVar("_coconut_typevar_N_0", infer_variance=True)  #55 (line in Coconut source)
_coconut_typevar_M_0 = _coconut.typing.TypeVar("_coconut_typevar_M_0", infer_variance=True)  #67 (line in Coconut source)
if TYPE_CHECKING:  #55 (line in Coconut source)
    class _coconut_data_fields_DotGraph(_coconut.typing.Tuple['bool', 'bool', 'Maybe[GraphID]', '_coconut.typing.Sequence[DotStatement[_coconut_typevar_N_0]]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_N_0]):  #55 (line in Coconut source)
        __match_args__ = ('strictGraph', 'directedGraph', 'graphID', 'graphStatements')  #55 (line in Coconut source)
        def __new__(cls,  #55 (line in Coconut source)
            strictGraph: 'bool',  #56 (line in Coconut source)
            directedGraph: 'bool',  #57 (line in Coconut source)
            graphID: 'Maybe[GraphID]',  #58 (line in Coconut source)
            graphStatements: '_coconut.typing.Sequence[DotStatement[_coconut_typevar_N_0]]'):  #59 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #55 (line in Coconut source)
        @_coconut.property  #55 (line in Coconut source)
        def strictGraph(self) -> 'bool':  #55 (line in Coconut source)
            raise _coconut.NotImplementedError()  #55 (line in Coconut source)
        @_coconut.property  #55 (line in Coconut source)
        def directedGraph(self) -> 'bool':  #55 (line in Coconut source)
            raise _coconut.NotImplementedError()  #55 (line in Coconut source)
        @_coconut.property  #55 (line in Coconut source)
        def graphID(self) -> 'Maybe[GraphID]':  #55 (line in Coconut source)
            raise _coconut.NotImplementedError()  #55 (line in Coconut source)
        @_coconut.property  #55 (line in Coconut source)
        def graphStatements(self) -> '_coconut.typing.Sequence[DotStatement[_coconut_typevar_N_0]]':  #55 (line in Coconut source)
            raise _coconut.NotImplementedError()  #55 (line in Coconut source)
else:  #55 (line in Coconut source)
    class _coconut_data_fields_DotGraph(_coconut.NamedTuple("DotGraph", [("strictGraph", 'bool'), ("directedGraph", 'bool'), ("graphID", 'Maybe[GraphID]'), ("graphStatements", '_coconut.typing.Sequence[DotStatement[_coconut_typevar_N_0]]')]), _coconut.typing.Generic[_coconut_typevar_N_0]):  #55 (line in Coconut source)
        __slots__ = ()  #55 (line in Coconut source)
@deriving(Ord, Read)  #54 (line in Coconut source)
class DotGraph(_coconut_data_fields_DotGraph[_coconut_typevar_N_0],  #55 (line in Coconut source)
    DotRepr[_coconut_typevar_N_0], _coconut.typing.Generic[_coconut_typevar_N_0]):  #60 (line in Coconut source)
    """
    data DotGraph n = DotGraph {strictGraph, directedGraph :: Bool,
                                graphID :: Maybe GraphID, graphStatements :: DotStatements n}
    """  #64 (line in Coconut source)
    __slots__ = ()  #55 (line in Coconut source)
    _coconut_is_data = True  #55 (line in Coconut source)
    __match_args__ = ('strictGraph', 'directedGraph', 'graphID', 'graphStatements')  #55 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #55 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #55 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #55 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #55 (line in Coconut source)
    def __eq__(self, other):  #55 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #55 (line in Coconut source)
    def __hash__(self):  #55 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #55 (line in Coconut source)
    if not TYPE_CHECKING:  #55 (line in Coconut source)
        strictGraph: bool  #55 (line in Coconut source)
        directedGraph: bool  #55 (line in Coconut source)
        graphID: Maybe[GraphID]  #55 (line in Coconut source)
        graphStatements: _coconut.typing.Sequence[DotStatement[_coconut_typevar_N_0]]  #55 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #55 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #55 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #55 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #55 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #55 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #55 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (strictGraph, directedGraph, graphID, graphStatements,) = _coconut.data_field_getters(4)  #55 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #55 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #55 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #55 (line in Coconut source)
        __iter_getitem__ = None  #55 (line in Coconut source)
    __record_syntax__ = True  #65 (line in Coconut source)

    @_coconut_tco  #67 (line in Coconut source)
    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_N_0], _coconut_typevar_M_0]) -> DotGraph[_coconut_typevar_M_0]:  #67 (line in Coconut source)
        return _coconut_tail_call_of(DotGraph)(  #68 (line in Coconut source)
            self.strictGraph,  #69 (line in Coconut source)
            self.directedGraph,  #70 (line in Coconut source)
            self.graphID,  #71 (line in Coconut source)
            [statement.__fmap__(func) for statement in self.graphStatements])  #72 (line in Coconut source)


    @_coconut_tco  #75 (line in Coconut source)
    def __items__(self) -> _coconut.typing.Iterable[T.Any]:  #75 (line in Coconut source)
        return _coconut_tail_call_of(_items)(self.graphStatements)  #75 (line in Coconut source)


    @staticmethod  #77 (line in Coconut source)
    @_coconut_tco  #78 (line in Coconut source)
    def __fromCanonical__(graph: _C.DotGraph[T.Any]) -> DotGraph[T.Any]:  #78 (line in Coconut source)
        return _coconut_tail_call_of(generaliseDotGraph)(graph)  #79 (line in Coconut source)


    @_coconut_tco  #82 (line in Coconut source)
    def __unAnonymise__(self) -> DotGraph[_coconut_typevar_N_0]:  #82 (line in Coconut source)
        return _coconut_tail_call_of(renumber)(self)  #82 (line in Coconut source)


    @_coconut_tco  #84 (line in Coconut source)
    def __unqtDot__(self) -> DotCode:  #84 (line in Coconut source)
        return _coconut_tail_call_of(printStmtBased)(  #85 (line in Coconut source)
            GraphAttribute(),  #86 (line in Coconut source)
            printGraphID(self.strictGraph, self.directedGraph, self.graphID),  #87 (line in Coconut source)
            unqtListToDot(self.graphStatements))  #88 (line in Coconut source)


    @_coconut_tco  #91 (line in Coconut source)
    def __toDot__(self) -> DotCode:  #91 (line in Coconut source)
        return _coconut_tail_call_of(unqtDot)(self)  #91 (line in Coconut source)


    @staticmethod  #93 (line in Coconut source)
    @_coconut_tco  #94 (line in Coconut source)
    def __parseUnqt__(  #94 (line in Coconut source)
        tp: TypeForm[T.Any]=str  #95 (line in Coconut source)
        ) -> Parse[DotGraph[T.Any]]:  #96 (line in Coconut source)
        return _coconut_tail_call_of(_parse_graph)(tp)  #96 (line in Coconut source)


    @staticmethod  #98 (line in Coconut source)
    @_coconut_tco  #99 (line in Coconut source)
    def __parse__(tp: TypeForm[T.Any]=str) -> Parse[DotGraph[T.Any]]:  #99 (line in Coconut source)
        return _coconut_tail_call_of(_parse_graph(tp).adjustErr)((_coconut_left_section(_coconut.operator.add, "Not a valid generalised DotGraph\n\t")))  #100 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('strictGraph', 'directedGraph', 'graphID', 'graphStatements'))  #100 (line in Coconut source)

def _items(statements: _coconut.typing.Sequence[DotStatement[T.Any]]) -> _coconut.typing.Iterable[T.Any]:  #103 (line in Coconut source)
    return (tuple.__getitem__(statement, 0) for statement in statements)  # type: ignore  #104 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_items)  #103 (line in Coconut source)


@do  #107 (line in Coconut source)
@_coconut_lazy_annotated  #108 (line in Coconut source)
async def _parse_graph(tp: TypeForm[T.Any]) -> Parse[DotGraph[T.Any]]:  #108 (line in Coconut source)
    strict, directed, name = await parseGraphID()  #109 (line in Coconut source)
    statements = await parseBracesBased(GraphAttribute(), _parse_statements(tp))  #110 (line in Coconut source)
    return Parse.__pure__(DotGraph(strict, directed, name, statements))  #111 (line in Coconut source)



_coconut_typevar_N_1 = _coconut.typing.TypeVar("_coconut_typevar_N_1", infer_variance=True)  #115 (line in Coconut source)
_coconut_typevar_M_1 = _coconut.typing.TypeVar("_coconut_typevar_M_1", infer_variance=True)  #125 (line in Coconut source)
if TYPE_CHECKING: _coconut_union_type_DotStatement: 'DotStatement[_coconut.typing.Any]'  #115 (line in Coconut source)
@deriving(Ord, Read)  #114 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('DotStatement'))  #115 (line in Coconut source)
class _coconut_union_DotStatement(_coconut.union_base, _coconut.typing.Generic[_coconut_typevar_N_1]):  #115 (line in Coconut source)
    """
    data DotStatement n = GA GlobalAttributes | SG (DotSubGraph n) | DN (DotNode n) | DE (DotEdge n)
    """  #118 (line in Coconut source)
    __slots__ = ()  #115 (line in Coconut source)
    if TYPE_CHECKING:  #115 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_DotStatement[_coconut.typing.Any]], ...]]'  #115 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_DotStatement[_coconut.typing.Any]]]'  #115 (line in Coconut source)
    else:  #115 (line in Coconut source)
        _coconut_union_variants = ('GA', 'SG', 'DN', 'DE')  #115 (line in Coconut source)

    if TYPE_CHECKING:  #125 (line in Coconut source)
        def __fmap__(self: _coconut.typing.Union[GA[_coconut_typevar_N_1], SG[_coconut_typevar_N_1], DN[_coconut_typevar_N_1], DE[_coconut_typevar_N_1]], func: _coconut.typing.Callable[[_coconut_typevar_N_1], _coconut_typevar_M_1]) -> DotStatement[_coconut_typevar_M_1]:  # pyright: ignore[reportGeneralTypeIssues]  #125 (line in Coconut source)

            if _coconut.isinstance(self, GA):  #127 (line in Coconut source)
                globs = self.globalAttributes  #127 (line in Coconut source)
                return GA(globs)  #127 (line in Coconut source)
            return T.cast(T.Any, type(self))(  #128 (line in Coconut source)
                tuple.__getitem__(self, 0).__fmap__(func))  #129 (line in Coconut source)

    else:  #125 (line in Coconut source)
        @_coconut_match_params('0 self, func')  #125 (line in Coconut source)
        def __fmap__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #125 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #125 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #125 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #125 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #125 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #125 (line in Coconut source)
            if not _coconut_match_check_0:  #127 (line in Coconut source)
                if _coconut_match_args_len == 2:  #127 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0]  #127 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_0, GA):  #127 (line in Coconut source)
                        _coconut_match_temp_1 = _coconut_match_data_fields(_coconut_match_temp_0, GA, 'GA', 1)  #127 (line in Coconut source)
                        if _coconut_match_temp_1 is not None:  #127 (line in Coconut source)
                            _coconut_match_set_name_globs = _coconut_match_temp_1[0]  #127 (line in Coconut source)
                            if not _coconut_match_kwargs:  #127 (line in Coconut source)
                                _coconut_match_check_0 = True  #127 (line in Coconut source)
                if _coconut_match_check_0:  #127 (line in Coconut source)
                    globs = _coconut_match_set_name_globs  #127 (line in Coconut source)

                    return GA(globs)  #127 (line in Coconut source)

            if not _coconut_match_check_0:  #128 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("self" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #128 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("self")  #128 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #128 (line in Coconut source)
                    _coconut_match_set_name_self = _coconut_match_temp_2  #128 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_3  #128 (line in Coconut source)
                    if not _coconut_match_kwargs:  #128 (line in Coconut source)
                        _coconut_match_check_0 = True  #128 (line in Coconut source)
                if _coconut_match_check_0:  #128 (line in Coconut source)
                    self = _coconut_match_set_name_self  #128 (line in Coconut source)
                    func = _coconut_match_set_name_func  #128 (line in Coconut source)

                    return T.cast(T.Any, type(self))(  #128 (line in Coconut source)
                        tuple.__getitem__(self, 0).__fmap__(func))  #129 (line in Coconut source)


            if _coconut_match_check_0 is False:  #125 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __fmap__[M]', _coconut_match_args, _coconut_match_kwargs)  #125 (line in Coconut source)




    @_coconut_tco  #132 (line in Coconut source)
    def __unqtDot__(self: _coconut.typing.Union[GA[_coconut_typevar_N_1], SG[_coconut_typevar_N_1], DN[_coconut_typevar_N_1], DE[_coconut_typevar_N_1]]) -> DotCode:  # pyright: ignore[reportGeneralTypeIssues]  #132 (line in Coconut source)
        return _coconut_tail_call_of(unqtDot)(tuple.__getitem__(self, 0))  #132 (line in Coconut source)


    @staticmethod  #134 (line in Coconut source)
    @_coconut_tco  #135 (line in Coconut source)
    def __unqtListToDot__(statements: _coconut.typing.Sequence[DotStatement[T.Any]]) -> DotCode:  #135 (line in Coconut source)
        return _coconut_tail_call_of(vcat)(map(unqtDot, statements))  #136 (line in Coconut source)


    @staticmethod  #138 (line in Coconut source)
    @_coconut_tco  #139 (line in Coconut source)
    def __listToDot__(statements: _coconut.typing.Sequence[DotStatement[T.Any]]) -> DotCode:  #139 (line in Coconut source)
        return _coconut_tail_call_of(unqtListToDot)(statements)  #140 (line in Coconut source)


    @staticmethod  #142 (line in Coconut source)
    @_coconut_tco  #143 (line in Coconut source)
    def __parseUnqt__(tp: TypeForm[T.Any]=str) -> Parse[DotStatement[T.Any]]:  #143 (line in Coconut source)
        return _coconut_tail_call_of(oneOf)([  #144 (line in Coconut source)
            parseUnqt(GlobalAttributes).__fmap__(GA),  #145 (line in Coconut source)
            DotSG.__parseUnqt__(tp).__fmap__(SG),  #146 (line in Coconut source)
            DotNode.__parseUnqt__(tp).__fmap__(DN),  #147 (line in Coconut source)
            DotEdge.__parseUnqt__(tp).__fmap__(DE)])  #148 (line in Coconut source)


    @staticmethod  #151 (line in Coconut source)
    def __parse__(tp: TypeForm[T.Any]=str) -> Parse[DotStatement[T.Any]]:  #152 (line in Coconut source)
        return (T.cast(T.Any, DotStatement)  #153 (line in Coconut source)
            .__parseUnqt__(tp)  #154 (line in Coconut source)
            .adjustErr((_coconut_left_section(_coconut.operator.add, "Not a valid statement\n\t"))))  #155 (line in Coconut source)


    @staticmethod  #158 (line in Coconut source)
    @_coconut_tco  #159 (line in Coconut source)
    def __parseUnqtList__(  #159 (line in Coconut source)
        tp: TypeForm[T.Any]=str  #160 (line in Coconut source)
        ) -> Parse[T.List[DotStatement[T.Any]]]:  #161 (line in Coconut source)
        return _coconut_tail_call_of(_parse_statements)(tp)  #162 (line in Coconut source)


    @staticmethod  #164 (line in Coconut source)
    @_coconut_tco  #165 (line in Coconut source)
    def __parseList__(  #165 (line in Coconut source)
        tp: TypeForm[T.Any]=str  #166 (line in Coconut source)
        ) -> Parse[T.List[DotStatement[T.Any]]]:  #167 (line in Coconut source)
        return _coconut_tail_call_of(_parse_statements)(tp)  #168 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #115 (line in Coconut source)
if TYPE_CHECKING:  #119 (line in Coconut source)
    class _coconut_data_fields_GA(_coconut.typing.Tuple['GlobalAttributes'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_N_1]):  #119 (line in Coconut source)
        __match_args__ = ('globalAttributes',)  #119 (line in Coconut source)
        def __new__(cls, globalAttributes: 'GlobalAttributes') -> 'GA[_coconut.typing.Any]':  #119 (line in Coconut source)
            raise _coconut.NotImplementedError()  #119 (line in Coconut source)
        @_coconut.property  #119 (line in Coconut source)
        def globalAttributes(self) -> 'GlobalAttributes':  #119 (line in Coconut source)
            raise _coconut.NotImplementedError()  #119 (line in Coconut source)
else:  #119 (line in Coconut source)
    class _coconut_data_fields_GA(_coconut.NamedTuple("GA", [("globalAttributes", 'GlobalAttributes')]), _coconut.typing.Generic[_coconut_typevar_N_1]):  #119 (line in Coconut source)
        __slots__ = ()  #119 (line in Coconut source)
class GA(_coconut_union_DotStatement[_coconut_typevar_N_1], _coconut_data_fields_GA[_coconut_typevar_N_1], _coconut.union_variant):  #119 (line in Coconut source)
    __slots__ = ()  #119 (line in Coconut source)
    _coconut_is_data = True  #119 (line in Coconut source)
    __match_args__ = ('globalAttributes',)  #119 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #119 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #119 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #119 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #119 (line in Coconut source)
    def __eq__(self, other):  #119 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #119 (line in Coconut source)
    def __hash__(self):  #119 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #119 (line in Coconut source)
    if not TYPE_CHECKING:  #119 (line in Coconut source)
        globalAttributes: GlobalAttributes  #119 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #119 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #119 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #119 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #119 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #119 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #119 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (globalAttributes,) = _coconut.data_field_getters(1)  #119 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #119 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('globalAttributes',))  #119 (line in Coconut source)
if TYPE_CHECKING:  #120 (line in Coconut source)
    class _coconut_data_fields_SG(_coconut.typing.Tuple['DotSG[_coconut_typevar_N_1]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_N_1]):  #120 (line in Coconut source)
        __match_args__ = ('subGraph',)  #120 (line in Coconut source)
        def __new__(cls, subGraph: 'DotSG[_coconut_typevar_N_1]'):  #120 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #120 (line in Coconut source)
        @_coconut.property  #120 (line in Coconut source)
        def subGraph(self) -> 'DotSG[_coconut_typevar_N_1]':  #120 (line in Coconut source)
            raise _coconut.NotImplementedError()  #120 (line in Coconut source)
else:  #120 (line in Coconut source)
    class _coconut_data_fields_SG(_coconut.NamedTuple("SG", [("subGraph", 'DotSG[_coconut_typevar_N_1]')]), _coconut.typing.Generic[_coconut_typevar_N_1]):  #120 (line in Coconut source)
        __slots__ = ()  #120 (line in Coconut source)
class SG(_coconut_union_DotStatement[_coconut_typevar_N_1], _coconut_data_fields_SG[_coconut_typevar_N_1], _coconut.union_variant):  #120 (line in Coconut source)
    __slots__ = ()  #120 (line in Coconut source)
    _coconut_is_data = True  #120 (line in Coconut source)
    __match_args__ = ('subGraph',)  #120 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #120 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #120 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #120 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #120 (line in Coconut source)
    def __eq__(self, other):  #120 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #120 (line in Coconut source)
    def __hash__(self):  #120 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #120 (line in Coconut source)
    if not TYPE_CHECKING:  #120 (line in Coconut source)
        subGraph: DotSG[_coconut_typevar_N_1]  #120 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #120 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #120 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #120 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #120 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #120 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #120 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (subGraph,) = _coconut.data_field_getters(1)  #120 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #120 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('subGraph',))  #120 (line in Coconut source)
if TYPE_CHECKING:  #121 (line in Coconut source)
    class _coconut_data_fields_DN(_coconut.typing.Tuple['DotNode[_coconut_typevar_N_1]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_N_1]):  #121 (line in Coconut source)
        __match_args__ = ('dotNode',)  #121 (line in Coconut source)
        def __new__(cls, dotNode: 'DotNode[_coconut_typevar_N_1]'):  #121 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #121 (line in Coconut source)
        @_coconut.property  #121 (line in Coconut source)
        def dotNode(self) -> 'DotNode[_coconut_typevar_N_1]':  #121 (line in Coconut source)
            raise _coconut.NotImplementedError()  #121 (line in Coconut source)
else:  #121 (line in Coconut source)
    class _coconut_data_fields_DN(_coconut.NamedTuple("DN", [("dotNode", 'DotNode[_coconut_typevar_N_1]')]), _coconut.typing.Generic[_coconut_typevar_N_1]):  #121 (line in Coconut source)
        __slots__ = ()  #121 (line in Coconut source)
class DN(_coconut_union_DotStatement[_coconut_typevar_N_1], _coconut_data_fields_DN[_coconut_typevar_N_1], _coconut.union_variant):  #121 (line in Coconut source)
    __slots__ = ()  #121 (line in Coconut source)
    _coconut_is_data = True  #121 (line in Coconut source)
    __match_args__ = ('dotNode',)  #121 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #121 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #121 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #121 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #121 (line in Coconut source)
    def __eq__(self, other):  #121 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #121 (line in Coconut source)
    def __hash__(self):  #121 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #121 (line in Coconut source)
    if not TYPE_CHECKING:  #121 (line in Coconut source)
        dotNode: DotNode[_coconut_typevar_N_1]  #121 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #121 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #121 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #121 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #121 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #121 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #121 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (dotNode,) = _coconut.data_field_getters(1)  #121 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #121 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('dotNode',))  #121 (line in Coconut source)
if TYPE_CHECKING:  #122 (line in Coconut source)
    class _coconut_data_fields_DE(_coconut.typing.Tuple['DotEdge[_coconut_typevar_N_1]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_N_1]):  #122 (line in Coconut source)
        __match_args__ = ('dotEdge',)  #122 (line in Coconut source)
        def __new__(cls, dotEdge: 'DotEdge[_coconut_typevar_N_1]'):  #122 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #122 (line in Coconut source)
        @_coconut.property  #122 (line in Coconut source)
        def dotEdge(self) -> 'DotEdge[_coconut_typevar_N_1]':  #122 (line in Coconut source)
            raise _coconut.NotImplementedError()  #122 (line in Coconut source)
else:  #122 (line in Coconut source)
    class _coconut_data_fields_DE(_coconut.NamedTuple("DE", [("dotEdge", 'DotEdge[_coconut_typevar_N_1]')]), _coconut.typing.Generic[_coconut_typevar_N_1]):  #122 (line in Coconut source)
        __slots__ = ()  #122 (line in Coconut source)
class DE(_coconut_union_DotStatement[_coconut_typevar_N_1], _coconut_data_fields_DE[_coconut_typevar_N_1], _coconut.union_variant):  #122 (line in Coconut source)
    __slots__ = ()  #122 (line in Coconut source)
    _coconut_is_data = True  #122 (line in Coconut source)
    __match_args__ = ('dotEdge',)  #122 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #122 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #122 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #122 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #122 (line in Coconut source)
    def __eq__(self, other):  #122 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #122 (line in Coconut source)
    def __hash__(self):  #122 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #122 (line in Coconut source)
    if not TYPE_CHECKING:  #122 (line in Coconut source)
        dotEdge: DotEdge[_coconut_typevar_N_1]  #122 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #122 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #122 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #122 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #122 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #122 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #122 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (dotEdge,) = _coconut.data_field_getters(1)  #122 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #122 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('dotEdge',))  #122 (line in Coconut source)

if TYPE_CHECKING:  #115 (line in Coconut source)
    DotStatement: _coconut.typing.TypeAlias = _coconut.typing.Union[GA[_coconut_typevar_N_1], SG[_coconut_typevar_N_1], DN[_coconut_typevar_N_1], DE[_coconut_typevar_N_1]]  #115 (line in Coconut source)
else:  #115 (line in Coconut source)
    _coconut_union_DotStatement.__union_variants__ = (GA, SG, DN, DE)  #115 (line in Coconut source)
    _coconut_union_DotStatement.__union__ = _coconut_union_DotStatement  #115 (line in Coconut source)
    DotStatement = _coconut_union_DotStatement  #115 (line in Coconut source)

_coconut_typevar_N_2 = _coconut.typing.TypeVar("_coconut_typevar_N_2", infer_variance=True)  #171 (line in Coconut source)
if TYPE_CHECKING:  #171 (line in Coconut source)
    DotStatements = _coconut.TypeAliasType("DotStatements", '_coconut.typing.Sequence[DotStatement[_coconut_typevar_N_2]]', type_params=(_coconut_typevar_N_2,))  # type: _coconut.typing.TypeAlias  #171 (line in Coconut source)
else:  #171 (line in Coconut source)
    DotStatements = _coconut_type_alias('DotStatements', '_coconut.typing.Sequence[DotStatement[_coconut_typevar_N_2]]', _coconut.globals(), None, None, (_coconut_typevar_N_2,))  #171 (line in Coconut source)



@_coconut_tco  #174 (line in Coconut source)
def _parse_statements(tp: TypeForm[T.Any]) -> Parse[T.List[DotStatement[T.Any]]]:  #174 (line in Coconut source)
    """Statements, where one of edges can be more than one of ours."""  #175 (line in Coconut source)
    return _coconut_tail_call_of(wrapWhitespace(  #176 (line in Coconut source)
            parseStatements(  #178 (line in Coconut source)
                parseEdgeLine(tp)  #179 (line in Coconut source)
                .__fmap__(lambda edges: T.cast(T.Any, [DE(edge) for edge in edges]))  #180 (line in Coconut source)
                .onFail(  #181 (line in Coconut source)
                    T.cast(T.Any, DotStatement)  #182 (line in Coconut source)
                    .__parse__(tp)  #183 (line in Coconut source)
                    .__fmap__(lambda statement: [statement,]))))  #184 (line in Coconut source)
        .__fmap__(lambda statements: (list)((flatten)(statements)))  #188 (line in Coconut source)
        .adjustErr)((_coconut_left_section(_coconut.operator.add, "Not a valid generalised DotStatements\n\t")))  #189 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_statements)  #174 (line in Coconut source)


_coconut_typevar_N_3 = _coconut.typing.TypeVar("_coconut_typevar_N_3", infer_variance=True)  #194 (line in Coconut source)
_coconut_typevar_M_2 = _coconut.typing.TypeVar("_coconut_typevar_M_2", infer_variance=True)  #205 (line in Coconut source)
if TYPE_CHECKING:  #194 (line in Coconut source)
    class _coconut_data_fields_DotSG(_coconut.typing.Tuple['bool', 'Maybe[GraphID]', '_coconut.typing.Sequence[DotStatement[_coconut_typevar_N_3]]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_N_3]):  #194 (line in Coconut source)
        __match_args__ = ('isCluster', 'subGraphID', 'subGraphStmts')  #194 (line in Coconut source)
        def __new__(cls,  #194 (line in Coconut source)
            isCluster: 'bool',  #195 (line in Coconut source)
            subGraphID: 'Maybe[GraphID]',  #196 (line in Coconut source)
            subGraphStmts: '_coconut.typing.Sequence[DotStatement[_coconut_typevar_N_3]]'):  #197 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #194 (line in Coconut source)
        @_coconut.property  #194 (line in Coconut source)
        def isCluster(self) -> 'bool':  #194 (line in Coconut source)
            raise _coconut.NotImplementedError()  #194 (line in Coconut source)
        @_coconut.property  #194 (line in Coconut source)
        def subGraphID(self) -> 'Maybe[GraphID]':  #194 (line in Coconut source)
            raise _coconut.NotImplementedError()  #194 (line in Coconut source)
        @_coconut.property  #194 (line in Coconut source)
        def subGraphStmts(self) -> '_coconut.typing.Sequence[DotStatement[_coconut_typevar_N_3]]':  #194 (line in Coconut source)
            raise _coconut.NotImplementedError()  #194 (line in Coconut source)
else:  #194 (line in Coconut source)
    class _coconut_data_fields_DotSG(_coconut.NamedTuple("DotSG", [("isCluster", 'bool'), ("subGraphID", 'Maybe[GraphID]'), ("subGraphStmts", '_coconut.typing.Sequence[DotStatement[_coconut_typevar_N_3]]')]), _coconut.typing.Generic[_coconut_typevar_N_3]):  #194 (line in Coconut source)
        __slots__ = ()  #194 (line in Coconut source)
@deriving(Ord, Read)  #193 (line in Coconut source)
class DotSG(_coconut_data_fields_DotSG[_coconut_typevar_N_3], _coconut.typing.Generic[_coconut_typevar_N_3]):  #194 (line in Coconut source)
    """
    data DotSubGraph n = DotSG {isCluster :: Bool, subGraphID :: Maybe GraphID,
                                subGraphStmts :: DotStatements n}
    """  #202 (line in Coconut source)
    __slots__ = ()  #194 (line in Coconut source)
    _coconut_is_data = True  #194 (line in Coconut source)
    __match_args__ = ('isCluster', 'subGraphID', 'subGraphStmts')  #194 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #194 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #194 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #194 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #194 (line in Coconut source)
    def __eq__(self, other):  #194 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #194 (line in Coconut source)
    def __hash__(self):  #194 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #194 (line in Coconut source)
    if not TYPE_CHECKING:  #194 (line in Coconut source)
        isCluster: bool  #194 (line in Coconut source)
        subGraphID: Maybe[GraphID]  #194 (line in Coconut source)
        subGraphStmts: _coconut.typing.Sequence[DotStatement[_coconut_typevar_N_3]]  #194 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #194 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #194 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #194 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #194 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #194 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #194 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (isCluster, subGraphID, subGraphStmts,) = _coconut.data_field_getters(3)  #194 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #194 (line in Coconut source)
    __record_syntax__ = True  #203 (line in Coconut source)

    @_coconut_tco  #205 (line in Coconut source)
    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_N_3], _coconut_typevar_M_2]) -> DotSG[_coconut_typevar_M_2]:  #205 (line in Coconut source)
        return _coconut_tail_call_of(DotSG)(  #206 (line in Coconut source)
            self.isCluster,  #207 (line in Coconut source)
            self.subGraphID,  #208 (line in Coconut source)
            [statement.__fmap__(func) for statement in self.subGraphStmts])  #209 (line in Coconut source)


    @_coconut_tco  #212 (line in Coconut source)
    def __items__(self) -> _coconut.typing.Iterable[T.Any]:  #212 (line in Coconut source)
        return _coconut_tail_call_of(_items)(self.subGraphStmts)  #212 (line in Coconut source)


    @_coconut_tco  #214 (line in Coconut source)
    def __unqtDot__(self) -> DotCode:  #214 (line in Coconut source)
        return _coconut_tail_call_of(printStmtBased)(  #215 (line in Coconut source)
            subGraphType(self.isCluster),  #216 (line in Coconut source)
            printSubGraphID(self.isCluster, self.subGraphID),  #217 (line in Coconut source)
            unqtListToDot(self.subGraphStmts))  #218 (line in Coconut source)


    @staticmethod  #221 (line in Coconut source)
    @_coconut_tco  #222 (line in Coconut source)
    def __unqtListToDot__(subs: _coconut.typing.Sequence[DotSG[T.Any]]) -> DotCode:  #222 (line in Coconut source)
        return _coconut_tail_call_of(vcat)(map(unqtDot, subs))  #222 (line in Coconut source)


    @staticmethod  #224 (line in Coconut source)
    @_coconut_tco  #225 (line in Coconut source)
    def __listToDot__(subs: _coconut.typing.Sequence[DotSG[T.Any]]) -> DotCode:  #225 (line in Coconut source)
        return _coconut_tail_call_of(unqtListToDot)(subs)  #225 (line in Coconut source)


    @staticmethod  #227 (line in Coconut source)
    @_coconut_tco  #228 (line in Coconut source)
    def __parseUnqt__(tp: TypeForm[T.Any]=str) -> Parse[DotSG[T.Any]]:  #228 (line in Coconut source)
        return _coconut_tail_call_of(Parse)(  #228 (line in Coconut source)
            lambda gs, s, pos: parseSubGraph(DotSG, _parse_statements(tp)).run(gs, s, pos))  #229 (line in Coconut source)


    @staticmethod  #232 (line in Coconut source)
    @_coconut_tco  #233 (line in Coconut source)
    def __parse__(tp: TypeForm[T.Any]=str) -> Parse[DotSG[T.Any]]:  #233 (line in Coconut source)
        return _coconut_tail_call_of(DotSG.__parseUnqt__(tp).adjustErr)((_coconut_left_section(_coconut.operator.add, "Not a valid Sub Graph\n\t")))  #234 (line in Coconut source)


    @staticmethod  #236 (line in Coconut source)
    @_coconut_tco  #237 (line in Coconut source)
    def __parseUnqtList__(tp: TypeForm[T.Any]=str) -> Parse[T.List[DotSG[T.Any]]]:  #237 (line in Coconut source)
        return _coconut_tail_call_of(sepBy)(then(whitespace, DotSG.__parseUnqt__(tp)), newline_)  #238 (line in Coconut source)


    @staticmethod  #240 (line in Coconut source)
    @_coconut_tco  #241 (line in Coconut source)
    def __parseList__(tp: TypeForm[T.Any]=str) -> Parse[T.List[DotSG[T.Any]]]:  #241 (line in Coconut source)
        return _coconut_tail_call_of(DotSG.__parseUnqtList__)(tp)  #242 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('isCluster', 'subGraphID', 'subGraphStmts'))  #242 (line in Coconut source)

_coconut_typevar_N_4 = _coconut.typing.TypeVar("_coconut_typevar_N_4", infer_variance=True)  #245 (line in Coconut source)
if TYPE_CHECKING:  #245 (line in Coconut source)
    DotSubGraph = _coconut.TypeAliasType("DotSubGraph", 'DotSG[_coconut_typevar_N_4]', type_params=(_coconut_typevar_N_4,))  # type: _coconut.typing.TypeAlias  #245 (line in Coconut source)
else:  #245 (line in Coconut source)
    DotSubGraph = _coconut_type_alias('DotSubGraph', 'DotSG[_coconut_typevar_N_4]', _coconut.globals(), None, None, (_coconut_typevar_N_4,))  #245 (line in Coconut source)



# To and from the other kinds of graphs:


_coconut_typevar_N_5 = _coconut.typing.TypeVar("_coconut_typevar_N_5", infer_variance=True)  #251 (line in Coconut source)

@_coconut_tco  #252 (line in Coconut source)
def generaliseDotGraph(graph: _C.DotGraph[_coconut_typevar_N_5]) -> DotGraph[_coconut_typevar_N_5]:  #251 (line in Coconut source)
    """The same graph as a generalised one."""  #252 (line in Coconut source)
    return _coconut_tail_call_of(DotGraph)(  #253 (line in Coconut source)
        graph.strictGraph,  #254 (line in Coconut source)
        graph.directedGraph,  #255 (line in Coconut source)
        graph.graphID,  #256 (line in Coconut source)
        generaliseStatements(graph.graphStatements))  #257 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(generaliseDotGraph)  #251 (line in Coconut source)


_coconut_typevar_N_6 = _coconut.typing.TypeVar("_coconut_typevar_N_6", infer_variance=True)  #261 (line in Coconut source)

def generaliseStatements(statements: _C.DotStmts[_coconut_typevar_N_6]) -> T.List[DotStatement[_coconut_typevar_N_6]]:  #261 (line in Coconut source)
    return [*map(GA, statements.attrStmts), *(  #262 (line in Coconut source)
            SG(DotSG(sub.isCluster, sub.subGraphID, generaliseStatements(sub.subGraphStmts)))  #264 (line in Coconut source)
            for sub in statements.subGraphs),  #265 (line in Coconut source)
        *map(DN, statements.nodeStmts),  #267 (line in Coconut source)
        *map(DE, statements.edgeStmts)]  #268 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(generaliseStatements)  #261 (line in Coconut source)


@_coconut_tco  #272 (line in Coconut source)
def fromGeneralised(tp: T.Any, graph: DotGraph[T.Any]) -> T.Any:  #272 (line in Coconut source)
    """
    fromGeneralised :: FromGeneralisedDot dg n => DotGraph n -> dg n
    -- takes the kind of graph to make first: the canonical one is canonicalised
    """  #276 (line in Coconut source)
    _coconut_where_origin_0, _coconut_where___0 = type_parts(tp)  #278 (line in Coconut source)


    if _coconut_where_origin_0 is DotGraph:  #277 (line in Coconut source)
        return graph  #277 (line in Coconut source)
    return _coconut_tail_call_of(method(_coconut_where_origin_0, "__fromGeneralised__"))(graph)  #277 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromGeneralised)  #272 (line in Coconut source)


__all__ = [  #281 (line in Coconut source)
    "DotEdge",  #282 (line in Coconut source)
    "DotNode",  #283 (line in Coconut source)
    "DotRepr",  #284 (line in Coconut source)
    "EdgeAttrs",  #285 (line in Coconut source)
    "GlobalAttributes",  #286 (line in Coconut source)
    "GraphAttrs",  #287 (line in Coconut source)
    "GraphID",  #288 (line in Coconut source)
    "NodeAttrs",  #289 (line in Coconut source)
    "Num",  #290 (line in Coconut source)
    "Str",  #291 (line in Coconut source)
    "DotGraph",  #292 (line in Coconut source)
    "DotStatement",  #293 (line in Coconut source)
    "GA",  #294 (line in Coconut source)
    "SG",  #295 (line in Coconut source)
    "DN",  #296 (line in Coconut source)
    "DE",  #297 (line in Coconut source)
    "DotStatements",  #298 (line in Coconut source)
    "DotSG",  #299 (line in Coconut source)
    "DotSubGraph",  #300 (line in Coconut source)
    "generaliseDotGraph",  #301 (line in Coconut source)
    "generaliseStatements",  #302 (line in Coconut source)
    "fromGeneralised"]  #303 (line in Coconut source)
