#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x10e6323d

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Algebra/Graph/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Algebra.Graph (from the algebraic-graphs package): graphs as expressions,
made from vertices with only two operations: overlay, which puts two graphs
together, and connect, which also adds an edge from everything in the first
to everything in the second.

    1 * (2 + vertex(3)) == edges([(1, 2), (1, 3)])
    star("a", "bc") |> transpose |> edgeList  # [("b", "a"), ("c", "a")]
    clique("abc") == vertex("a") * vertex("b") * vertex("c")

Every such expression is a graph, and every graph can be written as one,
often a much smaller one than its list of edges. Two are equal if they have
the same vertices and edges. A Graph is a Monad, whose bind replaces every
vertex by a graph.

The other modules have the same functions for other types: AdjacencyMap (with
Algorithm's searches), Relation (and relations with laws), Labelled (whose
edges have labels, such as distances), NonEmpty, Undirected, Acyclic, and
Bipartite. ToGraph's functions work on any of them, Class's make any of them,
and Export writes them, for Graphviz say.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__))))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-2])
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



if TYPE_CHECKING:  #23 (line in Coconut source)
    import typing as T  #23 (line in Coconut source)
else:  #23 (line in Coconut source)
    try:  #23 (line in Coconut source)
        T = _coconut.typing  #23 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #23 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #23 (line in Coconut source)
from itertools import product as _product  #24 (line in Coconut source)

from prelude.base.classes import Monadic  #26 (line in Coconut source)
from prelude.base.types import Either  #27 (line in Coconut source)
from prelude.base.types import Just  #27 (line in Coconut source)
from prelude.base.types import Left  #27 (line in Coconut source)
from prelude.base.types import Maybe  #27 (line in Coconut source)
from prelude.base.types import Right  #27 (line in Coconut source)
from prelude.base.types import nothing  #27 (line in Coconut source)
from prelude.Algebra.Graph.Internal import Algebraic  #28 (line in Coconut source)
from prelude.Algebra.Graph.Internal import foldNodes  #28 (line in Coconut source)
from prelude.Algebra.Graph.Internal import ordered  #28 (line in Coconut source)
from prelude.Algebra.Graph.Internal import pairs as _pairs  #28 (line in Coconut source)
from prelude.Algebra.Graph.Internal import postorder  #28 (line in Coconut source)
from prelude.Data.Tree import Node  #35 (line in Coconut source)
import prelude.Algebra.Graph.AdjacencyMap as _AM  #36 (line in Coconut source)
import prelude.Data.Graph as _KL  #37 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #40 (line in Coconut source)
if TYPE_CHECKING:  #40 (line in Coconut source)
    class _coconut_type_first_Graph(_coconut.type_first['Graph']): pass  # pyright: ignore[reportMissingTypeArgument]  #40 (line in Coconut source)
class _coconut_union_Graph(_coconut.union_base, Monadic[_coconut_typevar_A_0], Algebraic, _coconut.typing.Generic[_coconut_typevar_A_0]):  #40 (line in Coconut source)
    """
    data Graph a = Empty | Vertex a | Overlay (Graph a) (Graph a) | Connect (Graph a) (Graph a)
    """  #43 (line in Coconut source)
    __slots__ = ()  #40 (line in Coconut source)
    if TYPE_CHECKING:  #40 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_Graph[_coconut.typing.Any]], ...]]'  #40 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Graph[_coconut.typing.Any]]]'  #40 (line in Coconut source)
    else:  #40 (line in Coconut source)
        _coconut_union_variants = ('Empty', 'Vertex', 'Overlay', 'Connect')  #40 (line in Coconut source)

    def __overlay__(self: _coconut.typing.Union[Empty[_coconut_typevar_A_0], Vertex[_coconut_typevar_A_0], Overlay[_coconut_typevar_A_0], Connect[_coconut_typevar_A_0]], other: T.Any) -> T.Any:  # pyright: ignore[reportGeneralTypeIssues]  #50 (line in Coconut source)
        return Overlay(self, other)  #50 (line in Coconut source)


    def __connect__(self: _coconut.typing.Union[Empty[_coconut_typevar_A_0], Vertex[_coconut_typevar_A_0], Overlay[_coconut_typevar_A_0], Connect[_coconut_typevar_A_0]], other: T.Any) -> T.Any:  # pyright: ignore[reportGeneralTypeIssues]  #52 (line in Coconut source)
        return Connect(self, other)  #52 (line in Coconut source)


    @staticmethod  #54 (line in Coconut source)
    def __vertex__(x: T.Any) -> T.Any:  #55 (line in Coconut source)
        return Vertex(x)  #55 (line in Coconut source)


    @staticmethod  #57 (line in Coconut source)
    def __mempty__() -> T.Any:  #58 (line in Coconut source)
        return Empty()  #58 (line in Coconut source)


    @_coconut_tco  #60 (line in Coconut source)
    def __toAdjacencyMap__(self: _coconut.typing.Union[Empty[_coconut_typevar_A_0], Vertex[_coconut_typevar_A_0], Overlay[_coconut_typevar_A_0], Connect[_coconut_typevar_A_0]]) -> T.Any:  # pyright: ignore[reportGeneralTypeIssues]  #60 (line in Coconut source)
        return _coconut_tail_call_of(toAdjacencyMap)(self)  #60 (line in Coconut source)


    @_coconut_tco  #62 (line in Coconut source)
    def __foldg__(self: _coconut.typing.Union[Empty[_coconut_typevar_A_0], Vertex[_coconut_typevar_A_0], Overlay[_coconut_typevar_A_0], Connect[_coconut_typevar_A_0]], e: T.Any, v: T.Any, o: T.Any, c: T.Any) -> T.Any:  # pyright: ignore[reportGeneralTypeIssues]  #62 (line in Coconut source)
        return _coconut_tail_call_of(foldg)(e, v, o, c, self)  #68 (line in Coconut source)


    def __eq__(self: _coconut.typing.Union[Empty[_coconut_typevar_A_0], Vertex[_coconut_typevar_A_0], Overlay[_coconut_typevar_A_0], Connect[_coconut_typevar_A_0]], other: object) -> bool:  # pyright: ignore[reportGeneralTypeIssues]  #70 (line in Coconut source)
        return (_coconut.isinstance)(other, Graph) and toAdjacencyMap(self) == toAdjacencyMap(other)  # type: ignore  #71 (line in Coconut source)


    def __ne__(self: _coconut.typing.Union[Empty[_coconut_typevar_A_0], Vertex[_coconut_typevar_A_0], Overlay[_coconut_typevar_A_0], Connect[_coconut_typevar_A_0]], other: object) -> bool:  # pyright: ignore[reportGeneralTypeIssues]  #73 (line in Coconut source)
        return not self == other  #73 (line in Coconut source)


    def __hash__(self: _coconut.typing.Union[Empty[_coconut_typevar_A_0], Vertex[_coconut_typevar_A_0], Overlay[_coconut_typevar_A_0], Connect[_coconut_typevar_A_0]]) -> int:  # pyright: ignore[reportGeneralTypeIssues]  #75 (line in Coconut source)
        return hash(toAdjacencyMap(self))  #75 (line in Coconut source)


    @_coconut_tco  #77 (line in Coconut source)
    def __orderKey__(self: _coconut.typing.Union[Empty[_coconut_typevar_A_0], Vertex[_coconut_typevar_A_0], Overlay[_coconut_typevar_A_0], Connect[_coconut_typevar_A_0]]) -> T.Any:  # pyright: ignore[reportGeneralTypeIssues]  #77 (line in Coconut source)
        return _coconut_tail_call_of(toAdjacencyMap(self).__orderKey__)()  #77 (line in Coconut source)


    @_coconut_tco  #79 (line in Coconut source)
    def __fmap__(self: _coconut.typing.Union[Empty[_coconut_typevar_A_0], Vertex[_coconut_typevar_A_0], Overlay[_coconut_typevar_A_0], Connect[_coconut_typevar_A_0]], func: T.Any) -> T.Any:  # pyright: ignore[reportGeneralTypeIssues]  #79 (line in Coconut source)
        return _coconut_tail_call_of(foldg)(  #79 (line in Coconut source)
            Empty(), _coconut_base_compose(func, (Vertex, 0, False)), Overlay, Connect, self)  #80 (line in Coconut source)


    @staticmethod  #83 (line in Coconut source)
    def __pure__(x: T.Any) -> T.Any:  #84 (line in Coconut source)
        return Vertex(x)  #84 (line in Coconut source)


    @_coconut_tco  #86 (line in Coconut source)
    def __bind__(self: _coconut.typing.Union[Empty[_coconut_typevar_A_0], Vertex[_coconut_typevar_A_0], Overlay[_coconut_typevar_A_0], Connect[_coconut_typevar_A_0]], func: T.Any) -> T.Any:  # pyright: ignore[reportGeneralTypeIssues]  #86 (line in Coconut source)
        return _coconut_tail_call_of(foldg)(  #86 (line in Coconut source)
            Empty(), func, Overlay, Connect, self)  #87 (line in Coconut source)


    @_coconut_tco  #90 (line in Coconut source)
    def __ap__(self: _coconut.typing.Union[Empty[_coconut_typevar_A_0], Vertex[_coconut_typevar_A_0], Overlay[_coconut_typevar_A_0], Connect[_coconut_typevar_A_0]], xs: T.Any) -> T.Any:  # pyright: ignore[reportGeneralTypeIssues]  #90 (line in Coconut source)
        return _coconut_tail_call_of(self.__bind__)(xs.__fmap__)  #90 (line in Coconut source)


    @staticmethod  #92 (line in Coconut source)
    def __empty__() -> T.Any:  #93 (line in Coconut source)
        return Empty()  #93 (line in Coconut source)


    def __alt__(self: _coconut.typing.Union[Empty[_coconut_typevar_A_0], Vertex[_coconut_typevar_A_0], Overlay[_coconut_typevar_A_0], Connect[_coconut_typevar_A_0]], other: T.Any) -> T.Any:  # pyright: ignore[reportGeneralTypeIssues]  #95 (line in Coconut source)
        return Overlay(self, other)  #95 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #40 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Graph = _coconut.class_named(_coconut_py_str('Graph'))(_coconut_union_Graph)  #40 (line in Coconut source)
class Empty(_coconut_union_Graph[_coconut_typevar_A_0], _coconut.collections.namedtuple("Empty", ()), _coconut.union_variant, Monadic[_coconut_typevar_A_0], Algebraic):  #44 (line in Coconut source)
    __slots__ = ()  #44 (line in Coconut source)
    _coconut_is_data = True  #44 (line in Coconut source)
    __match_args__ = ()  #44 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #44 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #44 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #44 (line in Coconut source)
    if not TYPE_CHECKING:  #44 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #44 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #44 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #44 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #44 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #44 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #44 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #44 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #44 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #44 (line in Coconut source)
        __iter_getitem__ = None  #44 (line in Coconut source)

if TYPE_CHECKING:  #45 (line in Coconut source)
    class _coconut_data_tuple_Vertex(_coconut.typing.Tuple['_coconut_typevar_A_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #45 (line in Coconut source)
        pass  #45 (line in Coconut source)
    class _coconut_data_fields_Vertex(_coconut_type_first_Graph, _coconut_data_tuple_Vertex[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #45 (line in Coconut source)
        __match_args__ = ('x',)  #45 (line in Coconut source)
        def __new__(cls, x: '_coconut_typevar_A_0'):  #45 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #45 (line in Coconut source)
        @_coconut.property  #45 (line in Coconut source)
        def x(self) -> '_coconut_typevar_A_0':  #45 (line in Coconut source)
            raise _coconut.NotImplementedError()  #45 (line in Coconut source)
else:  #45 (line in Coconut source)
    class _coconut_data_fields_Vertex(_coconut.NamedTuple("Vertex", [("x", '_coconut_typevar_A_0')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #45 (line in Coconut source)
        __slots__ = ()  #45 (line in Coconut source)
class Vertex(_coconut_union_Graph[_coconut_typevar_A_0], _coconut_data_fields_Vertex[_coconut_typevar_A_0], _coconut.union_variant, Monadic[_coconut_typevar_A_0], Algebraic):  #45 (line in Coconut source)
    __slots__ = ()  #45 (line in Coconut source)
    _coconut_is_data = True  #45 (line in Coconut source)
    __match_args__ = ('x',)  #45 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #45 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #45 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #45 (line in Coconut source)
    if not TYPE_CHECKING:  #45 (line in Coconut source)
        x: _coconut_typevar_A_0  #45 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #45 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #45 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #45 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #45 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #45 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #45 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #45 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #45 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #45 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #45 (line in Coconut source)
        __iter_getitem__ = None  #45 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x',))  #45 (line in Coconut source)
if TYPE_CHECKING:  #46 (line in Coconut source)
    class _coconut_data_tuple_Overlay(_coconut.typing.Tuple[_coconut.typing.Union['Graph[_coconut_typevar_A_0]', '_coconut_never_type_Graph'], 'Graph[_coconut_typevar_A_0]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #46 (line in Coconut source)
        pass  #46 (line in Coconut source)
    class _coconut_data_fields_Overlay(_coconut_type_first_Graph, _coconut_data_tuple_Overlay[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #46 (line in Coconut source)
        __match_args__ = ('first', 'second')  #46 (line in Coconut source)
        def __new__(cls, first: 'Graph[_coconut_typevar_A_0]', second: 'Graph[_coconut_typevar_A_0]'):  #46 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #46 (line in Coconut source)
        @_coconut.property  #46 (line in Coconut source)
        def first(self) -> 'Graph[_coconut_typevar_A_0]':  #46 (line in Coconut source)
            raise _coconut.NotImplementedError()  #46 (line in Coconut source)
        @_coconut.property  #46 (line in Coconut source)
        def second(self) -> 'Graph[_coconut_typevar_A_0]':  #46 (line in Coconut source)
            raise _coconut.NotImplementedError()  #46 (line in Coconut source)
else:  #46 (line in Coconut source)
    class _coconut_data_fields_Overlay(_coconut.NamedTuple("Overlay", [("first", 'Graph[_coconut_typevar_A_0]'), ("second", 'Graph[_coconut_typevar_A_0]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #46 (line in Coconut source)
        __slots__ = ()  #46 (line in Coconut source)
class Overlay(_coconut_union_Graph[_coconut_typevar_A_0], _coconut_data_fields_Overlay[_coconut_typevar_A_0], _coconut.union_variant, Monadic[_coconut_typevar_A_0], Algebraic):  #46 (line in Coconut source)
    __slots__ = ()  #46 (line in Coconut source)
    _coconut_is_data = True  #46 (line in Coconut source)
    __match_args__ = ('first', 'second')  #46 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #46 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #46 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #46 (line in Coconut source)
    if not TYPE_CHECKING:  #46 (line in Coconut source)
        first: Graph[_coconut_typevar_A_0]  #46 (line in Coconut source)
        second: Graph[_coconut_typevar_A_0]  #46 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #46 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #46 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #46 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #46 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #46 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #46 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (first, second,) = _coconut.data_field_getters(2)  #46 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #46 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #46 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #46 (line in Coconut source)
        __iter_getitem__ = None  #46 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('first', 'second'))  #46 (line in Coconut source)
if TYPE_CHECKING:  #47 (line in Coconut source)
    class _coconut_data_tuple_Connect(_coconut.typing.Tuple[_coconut.typing.Union['Graph[_coconut_typevar_A_0]', '_coconut_never_type_Graph'], 'Graph[_coconut_typevar_A_0]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #47 (line in Coconut source)
        pass  #47 (line in Coconut source)
    class _coconut_data_fields_Connect(_coconut_type_first_Graph, _coconut_data_tuple_Connect[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #47 (line in Coconut source)
        __match_args__ = ('first', 'second')  #47 (line in Coconut source)
        def __new__(cls, first: 'Graph[_coconut_typevar_A_0]', second: 'Graph[_coconut_typevar_A_0]'):  #47 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #47 (line in Coconut source)
        @_coconut.property  #47 (line in Coconut source)
        def first(self) -> 'Graph[_coconut_typevar_A_0]':  #47 (line in Coconut source)
            raise _coconut.NotImplementedError()  #47 (line in Coconut source)
        @_coconut.property  #47 (line in Coconut source)
        def second(self) -> 'Graph[_coconut_typevar_A_0]':  #47 (line in Coconut source)
            raise _coconut.NotImplementedError()  #47 (line in Coconut source)
else:  #47 (line in Coconut source)
    class _coconut_data_fields_Connect(_coconut.NamedTuple("Connect", [("first", 'Graph[_coconut_typevar_A_0]'), ("second", 'Graph[_coconut_typevar_A_0]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #47 (line in Coconut source)
        __slots__ = ()  #47 (line in Coconut source)
class Connect(_coconut_union_Graph[_coconut_typevar_A_0], _coconut_data_fields_Connect[_coconut_typevar_A_0], _coconut.union_variant, Monadic[_coconut_typevar_A_0], Algebraic):  #47 (line in Coconut source)
    __slots__ = ()  #47 (line in Coconut source)
    _coconut_is_data = True  #47 (line in Coconut source)
    __match_args__ = ('first', 'second')  #47 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #47 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #47 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #47 (line in Coconut source)
    if not TYPE_CHECKING:  #47 (line in Coconut source)
        first: Graph[_coconut_typevar_A_0]  #47 (line in Coconut source)
        second: Graph[_coconut_typevar_A_0]  #47 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #47 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #47 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #47 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #47 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #47 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #47 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (first, second,) = _coconut.data_field_getters(2)  #47 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #47 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #47 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #47 (line in Coconut source)
        __iter_getitem__ = None  #47 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('first', 'second'))  #47 (line in Coconut source)

if TYPE_CHECKING:  #40 (line in Coconut source)
    _coconut_never_type_Graph: _coconut.typing.TypeAlias = _coconut.Annotated[_coconut.typing.NoReturn, _coconut.type_first['_coconut.typing.Tuple[_coconut_data_tuple_Vertex[_coconut.typing.Any], _coconut_data_tuple_Overlay[_coconut.typing.Any], _coconut_data_tuple_Connect[_coconut.typing.Any]]']]  # pyright: ignore[reportMissingTypeArgument]  #40 (line in Coconut source)
    Graph: _coconut.typing.TypeAlias = _coconut.typing.Union[_coconut_never_type_Graph, Empty[_coconut_typevar_A_0], Vertex[_coconut_typevar_A_0], Overlay[_coconut_typevar_A_0], Connect[_coconut_typevar_A_0]]  #40 (line in Coconut source)
else:  #40 (line in Coconut source)
    _coconut_union_Graph.__union_variants__ = (Empty, Vertex, Overlay, Connect)  #40 (line in Coconut source)
    _coconut_union_Graph.__union__ = _coconut_union_Graph  #40 (line in Coconut source)
    Graph = _coconut_union_Graph  #40 (line in Coconut source)

consume(map(ordered, (Empty, Vertex, Overlay, Connect)))  #98 (line in Coconut source)


if TYPE_CHECKING:  #101 (line in Coconut source)
    def _children(g: Graph[T.Any]) -> _coconut.typing.Sequence[T.Any]:  #101 (line in Coconut source)

        if _coconut.isinstance(g, Overlay):  #103 (line in Coconut source)
            _coconut_case_x_0 = g.first  #103 (line in Coconut source)
            _coconut_case_y_0 = g.second  #103 (line in Coconut source)
            return (_coconut_case_x_0, _coconut_case_y_0)  #103 (line in Coconut source)
        if _coconut.isinstance(g, Connect):  #104 (line in Coconut source)
            _coconut_case_x_1 = g.first  #104 (line in Coconut source)
            _coconut_case_y_1 = g.second  #104 (line in Coconut source)
            return (_coconut_case_x_1, _coconut_case_y_1)  #104 (line in Coconut source)
        return ()  #105 (line in Coconut source)


else:  #101 (line in Coconut source)
    @_coconut_match_params('1 g', {"g": 'Graph[T.Any]', "return": '_coconut.typing.Sequence[T.Any]'})  #101 (line in Coconut source)
    def _children(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #101 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #101 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #101 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #101 (line in Coconut source)
        if not _coconut_match_check_0:  #103 (line in Coconut source)
            if _coconut_match_args_len == 1:  #103 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #103 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, Overlay):  #103 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_data_fields(_coconut_match_temp_0, Overlay, 'Overlay', 2)  #103 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #103 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_1[0]  #103 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_1[1]  #103 (line in Coconut source)
                        if not _coconut_match_kwargs:  #103 (line in Coconut source)
                            _coconut_match_check_0 = True  #103 (line in Coconut source)
            if _coconut_match_check_0:  #103 (line in Coconut source)
                x = _coconut_match_set_name_x  #103 (line in Coconut source)
                y = _coconut_match_set_name_y  #103 (line in Coconut source)

                return (x, y)  #103 (line in Coconut source)

        if not _coconut_match_check_0:  #104 (line in Coconut source)
            if _coconut_match_args_len == 1:  #104 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #104 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, Connect):  #104 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_data_fields(_coconut_match_temp_2, Connect, 'Connect', 2)  #104 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #104 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_3[0]  #104 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_3[1]  #104 (line in Coconut source)
                        if not _coconut_match_kwargs:  #104 (line in Coconut source)
                            _coconut_match_check_0 = True  #104 (line in Coconut source)
            if _coconut_match_check_0:  #104 (line in Coconut source)
                x = _coconut_match_set_name_x  #104 (line in Coconut source)
                y = _coconut_match_set_name_y  #104 (line in Coconut source)

                return (x, y)  #104 (line in Coconut source)

        if not _coconut_match_check_0:  #105 (line in Coconut source)
            if _coconut_match_args_len == 1:  #105 (line in Coconut source)
                if not _coconut_match_kwargs:  #105 (line in Coconut source)
                    _coconut_match_check_0 = True  #105 (line in Coconut source)
            if _coconut_match_check_0:  #105 (line in Coconut source)

                return ()  #105 (line in Coconut source)



        if _coconut_match_check_0 is False:  #101 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _children', _coconut_match_args, _coconut_match_kwargs)  #101 (line in Coconut source)




_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #108 (line in Coconut source)
_coconut_typevar_R_0 = _coconut.typing.TypeVar("_coconut_typevar_R_0", infer_variance=True)  #108 (line in Coconut source)

@_coconut_tco  #113 (line in Coconut source)
def foldg(e: _coconut_typevar_R_0, v: _coconut.typing.Callable[[_coconut_typevar_A_1], _coconut_typevar_R_0], o: _coconut.typing.Callable[[_coconut_typevar_R_0, _coconut_typevar_R_0], _coconut_typevar_R_0], c: _coconut.typing.Callable[[_coconut_typevar_R_0, _coconut_typevar_R_0], _coconut_typevar_R_0], g: Graph[_coconut_typevar_A_1]) -> _coconut_typevar_R_0:  #108 (line in Coconut source)
    """
    foldg :: b -> (a -> b) -> (b -> b -> b) -> (b -> b -> b) -> Graph a -> b
    -- replaces Empty, Vertex, Overlay, and Connect by these (however deep the
    --  graph is, this takes none of the stack)
    """  #113 (line in Coconut source)

    @_coconut_tco  #115 (line in Coconut source)
    def combine(node: Graph[_coconut_typevar_A_1], results: _coconut.typing.Sequence[_coconut_typevar_R_0]) -> _coconut_typevar_R_0:  #115 (line in Coconut source)
        _coconut_case_match_to_0 = node  #115 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #116 (line in Coconut source)
        if TYPE_CHECKING:  #116 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #116 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Empty):  #116 (line in Coconut source)
            _coconut_match_temp_4 = _coconut_match_data_fields(_coconut_case_match_to_0, Empty, 'Empty', 0)  #116 (line in Coconut source)
            if _coconut_match_temp_4 is not None:  #116 (line in Coconut source)
                _coconut_case_match_check_0 = True  #116 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #116 (line in Coconut source)
            return e  #116 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #117 (line in Coconut source)
            if TYPE_CHECKING:  #117 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #117 (line in Coconut source)
                _coconut_match_set_name_x = _coconut.unmatched  #117 (line in Coconut source)
                x = _coconut.unmatched  #117 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, Vertex):  #117 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_data_fields(_coconut_case_match_to_0, Vertex, 'Vertex', 1)  #117 (line in Coconut source)
                if _coconut_match_temp_5 is not None:  #117 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_5[0]  #117 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #117 (line in Coconut source)
            if _coconut_case_match_check_0:  #117 (line in Coconut source)
                x = _coconut_match_set_name_x  #117 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #117 (line in Coconut source)
                return _coconut_tail_call_of(v)(x)  #117 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #118 (line in Coconut source)
            if TYPE_CHECKING:  #118 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #118 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, Overlay):  #118 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_data_fields(_coconut_case_match_to_0, Overlay, 'Overlay', 2)  #118 (line in Coconut source)
                if _coconut_match_temp_6 is not None:  #118 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #118 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #118 (line in Coconut source)
                return _coconut_tail_call_of(o)(*results)  #118 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #119 (line in Coconut source)
            if TYPE_CHECKING:  #119 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #119 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, Connect):  #119 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_data_fields(_coconut_case_match_to_0, Connect, 'Connect', 2)  #119 (line in Coconut source)
                if _coconut_match_temp_7 is not None:  #119 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #119 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #119 (line in Coconut source)
                return _coconut_tail_call_of(c)(*results)  #119 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #115 (line in Coconut source)
            if TYPE_CHECKING:  #115 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #115 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_0, Empty) or _coconut.isinstance(_coconut_case_match_to_0, Vertex) or _coconut.isinstance(_coconut_case_match_to_0, Overlay) or _coconut.isinstance(_coconut_case_match_to_0, Connect):  #115 (line in Coconut source)
                    _coconut.match_already_handled()  #115 (line in Coconut source)
                else:  #115 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_0)  #115 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_0)  #115 (line in Coconut source)

        raise _coconut_MatchError('def combine(node: Graph[A], results: R[]) -> R = match node:', _coconut_case_match_to_0)  #115 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(combine, None, lambda: {"Graph": lambda: Graph, "_coconut_typevar_A_1": lambda: _coconut_typevar_A_1, "_coconut": lambda: _coconut, "_coconut_typevar_R_0": lambda: _coconut_typevar_R_0})  #115 (line in Coconut source)


    return _coconut_tail_call_of(foldNodes)(_children, combine, g)  #121 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldg)  #108 (line in Coconut source)


@_coconut_tco  #124 (line in Coconut source)
def buildg(  #124 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any, _coconut.typing.Callable[[T.Any], T.Any], _coconut.typing.Callable[[T.Any, T.Any], T.Any], _coconut.typing.Callable[[T.Any, T.Any], T.Any]], T.Any]  #125 (line in Coconut source)
    ) -> Graph[T.Any]:  #126 (line in Coconut source)
    """
    buildg :: (forall r. r -> (a -> r) -> (r -> r -> r) -> (r -> r -> r) -> r) -> Graph a
    -- the opposite of foldg
    """  #130 (line in Coconut source)
    return _coconut_tail_call_of(func)(Empty(), Vertex, Overlay, Connect)  #131 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(buildg)  #124 (line in Coconut source)


def _joined(  #134 (line in Coconut source)
    op: _coconut.typing.Callable[[Graph[T.Any], Graph[T.Any]], Graph[T.Any]],  #135 (line in Coconut source)
    graphs: _coconut.typing.Iterable[Graph[T.Any]]  #136 (line in Coconut source)
    ) -> Graph[T.Any]:  #137 (line in Coconut source)
    """All of these with an operation between them, nested to the right."""  #138 (line in Coconut source)
    *others, last = list(graphs) or [Empty(),]  #139 (line in Coconut source)
    return reduce(lambda below, g: op(g, below), reversed(others), last)  #140 (line in Coconut source)


#: empty :: Graph a
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_joined)  #134 (line in Coconut source)


empty: Graph[T.Any] = Empty()  #144 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #144 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #147 (line in Coconut source)

def vertex(x: _coconut_typevar_A_2) -> Graph[_coconut_typevar_A_2]:  #147 (line in Coconut source)
    """vertex :: a -> Graph a"""  #148 (line in Coconut source)
    return Vertex(x)  #149 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vertex)  #147 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #152 (line in Coconut source)

def edge(x: _coconut_typevar_A_3, y: _coconut_typevar_A_3) -> Graph[_coconut_typevar_A_3]:  #152 (line in Coconut source)
    """edge :: a -> a -> Graph a"""  #153 (line in Coconut source)
    return Connect(Vertex(x), Vertex(y))  #154 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(edge)  #152 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #157 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #157 (line in Coconut source)

def overlay(x: Graph[_coconut_typevar_A_4], y: Graph[_coconut_typevar_B_0]) -> Graph[_coconut.Union[_coconut_typevar_A_4, _coconut_typevar_B_0]]:  #157 (line in Coconut source)
    """overlay :: Graph a -> Graph a -> Graph a -- the vertices and edges of both"""  #158 (line in Coconut source)
    return Overlay(x, y)  # type: ignore  #159 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(overlay)  #157 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #162 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #162 (line in Coconut source)

def connect(x: Graph[_coconut_typevar_A_5], y: Graph[_coconut_typevar_B_1]) -> Graph[_coconut.Union[_coconut_typevar_A_5, _coconut_typevar_B_1]]:  #162 (line in Coconut source)
    """connect :: Graph a -> Graph a -> Graph a -- both, with edges from all of x to all of y"""  #163 (line in Coconut source)
    return Connect(x, y)  # type: ignore  #164 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(connect)  #162 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #167 (line in Coconut source)

@_coconut_tco  #168 (line in Coconut source)
def vertices(xs: _coconut.typing.Iterable[_coconut_typevar_A_6]) -> Graph[_coconut_typevar_A_6]:  #167 (line in Coconut source)
    """vertices :: [a] -> Graph a"""  #168 (line in Coconut source)
    return _coconut_tail_call_of(overlays)(map(Vertex, xs))  #169 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vertices)  #167 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #172 (line in Coconut source)

@_coconut_tco  #173 (line in Coconut source)
def edges(xs: _coconut.typing.Iterable[(_coconut.typing.Tuple[_coconut_typevar_A_7, _coconut_typevar_A_7])]) -> Graph[_coconut_typevar_A_7]:  #172 (line in Coconut source)
    """edges :: [(a, a)] -> Graph a"""  #173 (line in Coconut source)
    return _coconut_tail_call_of(overlays)(starmap(edge, xs))  #174 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(edges)  #172 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #177 (line in Coconut source)

@_coconut_tco  #178 (line in Coconut source)
def overlays(graphs: _coconut.typing.Iterable[Graph[_coconut_typevar_A_8]]) -> Graph[_coconut_typevar_A_8]:  #177 (line in Coconut source)
    """overlays :: [Graph a] -> Graph a"""  #178 (line in Coconut source)
    return _coconut_tail_call_of(_joined)(Overlay, graphs)  #179 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(overlays)  #177 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #182 (line in Coconut source)

@_coconut_tco  #183 (line in Coconut source)
def connects(graphs: _coconut.typing.Iterable[Graph[_coconut_typevar_A_9]]) -> Graph[_coconut_typevar_A_9]:  #182 (line in Coconut source)
    """connects :: [Graph a] -> Graph a"""  #183 (line in Coconut source)
    return _coconut_tail_call_of(_joined)(Connect, graphs)  #184 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(connects)  #182 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #187 (line in Coconut source)

def _leaves(g: Graph[_coconut_typevar_A_10]) -> T.List[_coconut_typevar_A_10]:  #187 (line in Coconut source)
    """The vertices of an expression, from left to right."""  #188 (line in Coconut source)
    return [node.x for node in postorder(_children, g) if (_coconut.isinstance)(node, Vertex)]  #189 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_leaves)  #187 (line in Coconut source)


def _connections(g: Graph[T.Any]) -> T.List[(_coconut.typing.Tuple[int, int, int])]:  #192 (line in Coconut source)
    """
    Where each Connect in an expression is: the indices of the first leaf in
    each of the graphs that it connects, and of the first one after them.
    """  #196 (line in Coconut source)

    def step(state: T.Any, node: Graph[T.Any]) -> T.Any:  #198 (line in Coconut source)
        end, starts, _ = state  #199 (line in Coconut source)
        if not _children(node):  #200 (line in Coconut source)
            return (end + ((_coconut.isinstance)(node, Vertex)), (end, starts), None)  #201 (line in Coconut source)
        middle, (start, rest) = starts  #202 (line in Coconut source)
        return (  #203 (line in Coconut source)
            end,  #204 (line in Coconut source)
            (start, rest),  #205 (line in Coconut source)
            (start, middle, end) if (_coconut.isinstance)(node, Connect) else None)  #206 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(step, None, lambda: {"T": lambda: T, "Graph": lambda: Graph})  #198 (line in Coconut source)


    return [  #209 (line in Coconut source)
        found  #210 (line in Coconut source)
        for _, _, found in scan(step, postorder(_children, g), (0, (), None))  #211 (line in Coconut source)
        if found is not None]  #212 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_connections)  #192 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #216 (line in Coconut source)

@_coconut_tco  #217 (line in Coconut source)
def toAdjacencyMap(g: Graph[_coconut_typevar_A_11]) -> _AM.AdjacencyMap[_coconut_typevar_A_11]:  #216 (line in Coconut source)
    """toAdjacencyMap :: Ord a => Graph a -> AdjacencyMap a"""  #217 (line in Coconut source)
    leaves = _leaves(g)  #218 (line in Coconut source)
    return _coconut_tail_call_of(_AM.fromAdjacencySets)(_coconut_chain(_coconut_lazy_list(_coconut_func() for _coconut_func in (lambda: map(lambda x: (x, _coconut.frozenset()), leaves), lambda: (  #219 (line in Coconut source)
        (x, targets)  #220 (line in Coconut source)
        for start,  #221 (line in Coconut source)
        middle,  #222 (line in Coconut source)
        end in _connections(g) for targets in [_coconut.frozenset([*_coconut_iter_getitem(leaves, _coconut.slice(middle, end))]),] for x in  #223 (line in Coconut source)
            _coconut.frozenset([*_coconut_iter_getitem(leaves, _coconut.slice(start, middle))]))))))  #224 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toAdjacencyMap)  #216 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #229 (line in Coconut source)

@_coconut_tco  #230 (line in Coconut source)
def fromAdjacencyMap(g: _AM.AdjacencyMap[_coconut_typevar_A_12]) -> Graph[_coconut_typevar_A_12]:  #229 (line in Coconut source)
    """toGraph, for an AdjacencyMap"""  #230 (line in Coconut source)
    return _coconut_tail_call_of(stars)(_AM.adjacencyList(g))  #231 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromAdjacencyMap)  #229 (line in Coconut source)


_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #234 (line in Coconut source)

@_coconut_tco  #235 (line in Coconut source)
def isSubgraphOf(x: Graph[_coconut_typevar_A_13], y: Graph[_coconut_typevar_A_13]) -> bool:  #234 (line in Coconut source)
    """isSubgraphOf :: Ord a => Graph a -> Graph a -> Bool"""  #235 (line in Coconut source)
    return _coconut_tail_call_of(_AM.isSubgraphOf)(toAdjacencyMap(x), toAdjacencyMap(y))  #236 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isSubgraphOf)  #234 (line in Coconut source)


def isSameAs(x: Graph[T.Any], y: Graph[T.Any]) -> bool:  #239 (line in Coconut source)
    """
    (===) :: Eq a => Graph a -> Graph a -> Bool
    -- whether they're the same expression, not only the same graph
    """  #243 (line in Coconut source)
    return _linear(x) == _linear(y)  #244 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isSameAs)  #239 (line in Coconut source)


def _linear(g: Graph[T.Any]) -> T.List[T.Any]:  #247 (line in Coconut source)
    """What an expression is, in postfix notation."""  #248 (line in Coconut source)
    return [  #249 (line in Coconut source)
        (type(node), node.x if (_coconut.isinstance)(node, Vertex) else ())  #250 (line in Coconut source)
        for node in postorder(_children, g)]  #251 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_linear)  #247 (line in Coconut source)


@_coconut_tco  #255 (line in Coconut source)
def isEmpty(g: Graph[T.Any]) -> bool:  #255 (line in Coconut source)
    """isEmpty :: Graph a -> Bool"""  #256 (line in Coconut source)
    return _coconut_tail_call_of(foldg)(True, const(False), (_coconut_bool_and), (_coconut_bool_and), g)  #257 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isEmpty)  #255 (line in Coconut source)


@_coconut_tco  #260 (line in Coconut source)
def size(g: Graph[T.Any]) -> int:  #260 (line in Coconut source)
    """size :: Graph a -> Int -- the number of leaves of the expression, counting Emptys"""  #261 (line in Coconut source)
    return _coconut_tail_call_of(foldg)(1, const(1), (_coconut.operator.add), (_coconut.operator.add), g)  #262 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(size)  #260 (line in Coconut source)


@_coconut_tco  #265 (line in Coconut source)
def hasVertex(x: T.Any, g: Graph[T.Any]) -> bool:  #265 (line in Coconut source)
    """hasVertex :: Eq a => a -> Graph a -> Bool"""  #266 (line in Coconut source)
    return _coconut_tail_call_of(foldg)(False, (_coconut_complex_partial(_coconut.operator.eq, {1: x}, 2, ())), (_coconut_bool_or), (_coconut_bool_or), g)  #267 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hasVertex)  #265 (line in Coconut source)


@_coconut_tco  #270 (line in Coconut source)
def hasEdge(x: T.Any, y: T.Any, g: Graph[T.Any]) -> bool:  #270 (line in Coconut source)
    """hasEdge :: Eq a => a -> a -> Graph a -> Bool"""  #271 (line in Coconut source)
    return _coconut_tail_call_of(_AM.hasEdge)(x, y, toAdjacencyMap(induce(((lambda _: _ in (x, y)) if TYPE_CHECKING else _coconut_implicit_lambda(lambda _=None: _ in (x, y))), g)))  #272 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hasEdge)  #270 (line in Coconut source)


def vertexCount(g: Graph[T.Any]) -> int:  #275 (line in Coconut source)
    """vertexCount :: Ord a => Graph a -> Int"""  #276 (line in Coconut source)
    return len(vertexSet(g))  #277 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vertexCount)  #275 (line in Coconut source)


@_coconut_tco  #280 (line in Coconut source)
def edgeCount(g: Graph[T.Any]) -> int:  #280 (line in Coconut source)
    """edgeCount :: Ord a => Graph a -> Int"""  #281 (line in Coconut source)
    return _coconut_tail_call_of(_AM.edgeCount)(toAdjacencyMap(g))  #282 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(edgeCount)  #280 (line in Coconut source)


_coconut_typevar_A_14 = _coconut.typing.TypeVar("_coconut_typevar_A_14", infer_variance=True)  #285 (line in Coconut source)

def vertexList(g: Graph[_coconut_typevar_A_14]) -> T.List[_coconut_typevar_A_14]:  #285 (line in Coconut source)
    """vertexList :: Ord a => Graph a -> [a]"""  #286 (line in Coconut source)
    return sorted(vertexSet(g))  # type: ignore  #287 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vertexList)  #285 (line in Coconut source)


_coconut_typevar_A_15 = _coconut.typing.TypeVar("_coconut_typevar_A_15", infer_variance=True)  #290 (line in Coconut source)

@_coconut_tco  #291 (line in Coconut source)
def edgeList(g: Graph[_coconut_typevar_A_15]) -> T.List[(_coconut.typing.Tuple[_coconut_typevar_A_15, _coconut_typevar_A_15])]:  #290 (line in Coconut source)
    """edgeList :: Ord a => Graph a -> [(a, a)]"""  #291 (line in Coconut source)
    return _coconut_tail_call_of(_AM.edgeList)(toAdjacencyMap(g))  #292 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(edgeList)  #290 (line in Coconut source)


_coconut_typevar_A_16 = _coconut.typing.TypeVar("_coconut_typevar_A_16", infer_variance=True)  #295 (line in Coconut source)

def vertexSet(g: Graph[_coconut_typevar_A_16]) -> T.FrozenSet[_coconut_typevar_A_16]:  #295 (line in Coconut source)
    """vertexSet :: Ord a => Graph a -> Set a"""  #296 (line in Coconut source)
    return _coconut.frozenset([*_leaves(g)])  #297 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vertexSet)  #295 (line in Coconut source)


_coconut_typevar_A_17 = _coconut.typing.TypeVar("_coconut_typevar_A_17", infer_variance=True)  #300 (line in Coconut source)

@_coconut_tco  #301 (line in Coconut source)
def edgeSet(g: Graph[_coconut_typevar_A_17]) -> T.FrozenSet[(_coconut.typing.Tuple[_coconut_typevar_A_17, _coconut_typevar_A_17])]:  #300 (line in Coconut source)
    """edgeSet :: Ord a => Graph a -> Set (a, a)"""  #301 (line in Coconut source)
    return _coconut_tail_call_of(_AM.edgeSet)(toAdjacencyMap(g))  #302 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(edgeSet)  #300 (line in Coconut source)


_coconut_typevar_A_18 = _coconut.typing.TypeVar("_coconut_typevar_A_18", infer_variance=True)  #305 (line in Coconut source)

@_coconut_tco  #306 (line in Coconut source)
def adjacencyList(g: Graph[_coconut_typevar_A_18]) -> T.List[(_coconut.typing.Tuple[_coconut_typevar_A_18, T.List[_coconut_typevar_A_18]])]:  #305 (line in Coconut source)
    """adjacencyList :: Ord a => Graph a -> [(a, [a])]"""  #306 (line in Coconut source)
    return _coconut_tail_call_of(_AM.adjacencyList)(toAdjacencyMap(g))  #307 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(adjacencyList)  #305 (line in Coconut source)


_coconut_typevar_A_19 = _coconut.typing.TypeVar("_coconut_typevar_A_19", infer_variance=True)  #310 (line in Coconut source)

@_coconut_tco  #311 (line in Coconut source)
def path(xs: _coconut.typing.Iterable[_coconut_typevar_A_19]) -> Graph[_coconut_typevar_A_19]:  #310 (line in Coconut source)
    """path :: [a] -> Graph a"""  #311 (line in Coconut source)
    items = list(xs)  #312 (line in Coconut source)
    if len(items) < 2:  #313 (line in Coconut source)
        return _coconut_tail_call_of(vertices)(items)  #313 (line in Coconut source)
    return _coconut_tail_call_of(edges)(zip(items, items[1:]))  #313 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(path)  #310 (line in Coconut source)


_coconut_typevar_A_20 = _coconut.typing.TypeVar("_coconut_typevar_A_20", infer_variance=True)  #316 (line in Coconut source)

@_coconut_tco  #317 (line in Coconut source)
def circuit(xs: _coconut.typing.Iterable[_coconut_typevar_A_20]) -> Graph[_coconut_typevar_A_20]:  #316 (line in Coconut source)
    """circuit :: [a] -> Graph a"""  #317 (line in Coconut source)
    items = list(xs)  #318 (line in Coconut source)
    return _coconut_tail_call_of(path)(items + items[:1])  #319 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(circuit)  #316 (line in Coconut source)


_coconut_typevar_A_21 = _coconut.typing.TypeVar("_coconut_typevar_A_21", infer_variance=True)  #322 (line in Coconut source)

@_coconut_tco  #323 (line in Coconut source)
def clique(xs: _coconut.typing.Iterable[_coconut_typevar_A_21]) -> Graph[_coconut_typevar_A_21]:  #322 (line in Coconut source)
    """clique :: [a] -> Graph a -- with an edge from each vertex to all of those after it"""  #323 (line in Coconut source)
    return _coconut_tail_call_of(connects)(map(Vertex, xs))  #324 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(clique)  #322 (line in Coconut source)


_coconut_typevar_A_22 = _coconut.typing.TypeVar("_coconut_typevar_A_22", infer_variance=True)  #327 (line in Coconut source)

@_coconut_tco  #328 (line in Coconut source)
def biclique(xs: _coconut.typing.Iterable[_coconut_typevar_A_22], ys: _coconut.typing.Iterable[_coconut_typevar_A_22]) -> Graph[_coconut_typevar_A_22]:  #327 (line in Coconut source)
    """biclique :: [a] -> [a] -> Graph a -- with an edge from each of xs to each of ys"""  #328 (line in Coconut source)
    return _coconut_tail_call_of(_connected)(vertices(xs), vertices(ys))  #329 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(biclique)  #327 (line in Coconut source)


_coconut_typevar_A_23 = _coconut.typing.TypeVar("_coconut_typevar_A_23", infer_variance=True)  #332 (line in Coconut source)

def _connected(x: Graph[_coconut_typevar_A_23], y: Graph[_coconut_typevar_A_23]) -> Graph[_coconut_typevar_A_23]:  #332 (line in Coconut source)
    if (_coconut.isinstance)(x, Empty):  #333 (line in Coconut source)
        return y  #334 (line in Coconut source)
    return x if (_coconut.isinstance)(y, Empty) else Connect(x, y)  #335 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_connected)  #332 (line in Coconut source)


_coconut_typevar_A_24 = _coconut.typing.TypeVar("_coconut_typevar_A_24", infer_variance=True)  #338 (line in Coconut source)

@_coconut_tco  #339 (line in Coconut source)
def star(x: _coconut_typevar_A_24, ys: _coconut.typing.Iterable[_coconut_typevar_A_24]) -> Graph[_coconut_typevar_A_24]:  #338 (line in Coconut source)
    """star :: a -> [a] -> Graph a -- with an edge from x to each of ys"""  #339 (line in Coconut source)
    return _coconut_tail_call_of(_connected)(Vertex(x), vertices(ys))  #340 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(star)  #338 (line in Coconut source)


_coconut_typevar_A_25 = _coconut.typing.TypeVar("_coconut_typevar_A_25", infer_variance=True)  #343 (line in Coconut source)

@_coconut_tco  #344 (line in Coconut source)
def stars(xs: _coconut.typing.Iterable[(_coconut.typing.Tuple[_coconut_typevar_A_25, _coconut.typing.Iterable[_coconut_typevar_A_25]])]) -> Graph[_coconut_typevar_A_25]:  #343 (line in Coconut source)
    """stars :: [(a, [a])] -> Graph a"""  #344 (line in Coconut source)
    return _coconut_tail_call_of(overlays)(starmap(star, xs))  #345 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(stars)  #343 (line in Coconut source)


_coconut_typevar_A_26 = _coconut.typing.TypeVar("_coconut_typevar_A_26", infer_variance=True)  #348 (line in Coconut source)

@_coconut_tco  #349 (line in Coconut source)
def tree(t: Node[_coconut_typevar_A_26]) -> Graph[_coconut_typevar_A_26]:  #348 (line in Coconut source)
    """tree :: Tree a -> Graph a"""  #349 (line in Coconut source)
    return _coconut_tail_call_of(forest)([t,])  #350 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tree)  #348 (line in Coconut source)


_coconut_typevar_A_27 = _coconut.typing.TypeVar("_coconut_typevar_A_27", infer_variance=True)  #353 (line in Coconut source)

@_coconut_tco  #354 (line in Coconut source)
def forest(trees: _coconut.typing.Iterable[Node[_coconut_typevar_A_27]]) -> Graph[_coconut_typevar_A_27]:  #353 (line in Coconut source)
    """forest :: Forest a -> Graph a"""  #354 (line in Coconut source)
    items = list(trees)  #355 (line in Coconut source)
    # (a leaf that's below something is in that one's star)
    alone = [t.rootLabel for t in items if not t.subForest]  #357 (line in Coconut source)
    return _coconut_tail_call_of(overlays)(_coconut_chain(_coconut_lazy_list(_coconut_func() for _coconut_func in  #358 (line in Coconut source)
        (lambda: map(Vertex, alone),  #359 (line in Coconut source)
        lambda: starmap(star, ((x, ys) for x, ys in _AM._tree_edges(items) if ys))))))  #360 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forest)  #353 (line in Coconut source)


_coconut_typevar_A_28 = _coconut.typing.TypeVar("_coconut_typevar_A_28", infer_variance=True)  #364 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #364 (line in Coconut source)

@_coconut_tco  #365 (line in Coconut source)
def mesh(xs: _coconut.typing.Iterable[_coconut_typevar_A_28], ys: _coconut.typing.Iterable[_coconut_typevar_B_2]) -> Graph[(_coconut.typing.Tuple[_coconut_typevar_A_28, _coconut_typevar_B_2])]:  #364 (line in Coconut source)
    """mesh :: [a] -> [b] -> Graph (a, b) -- a grid"""  #365 (line in Coconut source)
    rows, columns = list(xs), list(ys)  #366 (line in Coconut source)
    return _coconut_tail_call_of(stars)(((  #367 (line in Coconut source)
            (x, y),  #369 (line in Coconut source)
            [(x, y_) for y_ in _coconut_iter_getitem(columns, _coconut.slice(j + 1, j + 2))] + [  #370 (line in Coconut source)
                (x_, y) for x_ in _coconut_iter_getitem(rows, _coconut.slice(i + 1, i + 2))])  #371 (line in Coconut source)
        for i, x in enumerate(rows) for j, y in enumerate(columns)))  #374 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mesh)  #364 (line in Coconut source)


_coconut_typevar_A_29 = _coconut.typing.TypeVar("_coconut_typevar_A_29", infer_variance=True)  #378 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #378 (line in Coconut source)

@_coconut_tco  #379 (line in Coconut source)
def torus(xs: _coconut.typing.Iterable[_coconut_typevar_A_29], ys: _coconut.typing.Iterable[_coconut_typevar_B_3]) -> Graph[(_coconut.typing.Tuple[_coconut_typevar_A_29, _coconut_typevar_B_3])]:  #378 (line in Coconut source)
    """torus :: [a] -> [b] -> Graph (a, b) -- a grid whose rows and columns are circuits"""  #379 (line in Coconut source)
    return _coconut_tail_call_of(stars)(  #380 (line in Coconut source)
        (((x, y), [(x, y_), (x_, y)])  #381 (line in Coconut source)
        for (x, x_), (y, y_) in _product(_pairs(xs), _pairs(ys))))  #382 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(torus)  #378 (line in Coconut source)


_coconut_typevar_A_30 = _coconut.typing.TypeVar("_coconut_typevar_A_30", infer_variance=True)  #386 (line in Coconut source)

@_coconut_tco  #391 (line in Coconut source)
def deBruijn(n: int, alphabet: _coconut.typing.Iterable[_coconut_typevar_A_30]) -> Graph[T.Any]:  #386 (line in Coconut source)
    """
    deBruijn :: Int -> [a] -> Graph [a]
    -- of the words of n letters (as tuples), with an edge from each to those
    --  that it's followed by if the letters go past one by one
    """  #391 (line in Coconut source)
    letters = list(alphabet)  #392 (line in Coconut source)
    if n == 0:  #393 (line in Coconut source)
        return _coconut_tail_call_of(edge)((), ())  #394 (line in Coconut source)
    return _coconut_tail_call_of(edges)(  #395 (line in Coconut source)
        (((first,) + shared, shared + (last,))  #396 (line in Coconut source)
        for shared in _product(  #397 (line in Coconut source)
            letters, repeat=n - 1  #398 (line in Coconut source)
        ) for first in letters for last in letters))  #399 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(deBruijn)  #386 (line in Coconut source)


_coconut_typevar_A_31 = _coconut.typing.TypeVar("_coconut_typevar_A_31", infer_variance=True)  #403 (line in Coconut source)

@_coconut_tco  #404 (line in Coconut source)
def removeVertex(x: _coconut_typevar_A_31, g: Graph[_coconut_typevar_A_31]) -> Graph[_coconut_typevar_A_31]:  #403 (line in Coconut source)
    """removeVertex :: Eq a => a -> Graph a -> Graph a"""  #404 (line in Coconut source)
    return _coconut_tail_call_of(induce)((_coconut_complex_partial(_coconut.operator.ne, {1: x}, 2, ())), g)  #405 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(removeVertex)  #403 (line in Coconut source)


_coconut_typevar_A_32 = _coconut.typing.TypeVar("_coconut_typevar_A_32", infer_variance=True)  #408 (line in Coconut source)

@_coconut_tco  #409 (line in Coconut source)
def removeEdge(x: _coconut_typevar_A_32, y: _coconut_typevar_A_32, g: Graph[_coconut_typevar_A_32]) -> Graph[_coconut_typevar_A_32]:  #408 (line in Coconut source)
    """removeEdge :: Eq a => a -> a -> Graph a -> Graph a"""  #409 (line in Coconut source)
    _coconut_case_match_to_1 = context((_coconut_complex_partial(_coconut.operator.eq, {1: x}, 2, ())), g)  #410 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #411 (line in Coconut source)
    if TYPE_CHECKING:  #411 (line in Coconut source)
        _coconut_match_set_name_before = _coconut.unmatched  #411 (line in Coconut source)
        _coconut_match_set_name_after = _coconut.unmatched  #411 (line in Coconut source)
        before = _coconut.unmatched  #411 (line in Coconut source)
        after = _coconut.unmatched  #411 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #411 (line in Coconut source)
        _coconut_match_temp_8 = _coconut_match_fields(_coconut_case_match_to_1, Just, 'Just', 1)  # type: _coconut_matched_fields  #411 (line in Coconut source)
        if _coconut_match_temp_8 is not None:  #411 (line in Coconut source)
            _coconut_match_temp_9 = _coconut_match_temp_8[0]  #411 (line in Coconut source)
            if _coconut.isinstance(_coconut_match_temp_9, Context):  #411 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_fields(_coconut_match_temp_9, Context, 'Context', 2)  # type: _coconut_matched_fields  #411 (line in Coconut source)
                if _coconut_match_temp_10 is not None:  #411 (line in Coconut source)
                    _coconut_match_set_name_before = _coconut_match_temp_10[0]  #411 (line in Coconut source)
                    _coconut_match_set_name_after = _coconut_match_temp_10[1]  #411 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #411 (line in Coconut source)
    if _coconut_case_match_check_1:  #411 (line in Coconut source)
        before = _coconut_match_set_name_before  #411 (line in Coconut source)
        after = _coconut_match_set_name_after  #411 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #411 (line in Coconut source)
        return _coconut_tail_call_of(overlays)([  #411 (line in Coconut source)
            induce((_coconut_complex_partial(_coconut.operator.ne, {1: x}, 2, ())), g),  #412 (line in Coconut source)
            transpose(star(x, [v for v in before if v != x])),  #413 (line in Coconut source)
            star(x, [v for v in after if v != y])])  #414 (line in Coconut source)
    return g  #416 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(removeEdge)  #408 (line in Coconut source)


_coconut_typevar_A_33 = _coconut.typing.TypeVar("_coconut_typevar_A_33", infer_variance=True)  #419 (line in Coconut source)

@_coconut_tco  #420 (line in Coconut source)
def replaceVertex(x: _coconut_typevar_A_33, y: _coconut_typevar_A_33, g: Graph[_coconut_typevar_A_33]) -> Graph[_coconut_typevar_A_33]:  #419 (line in Coconut source)
    """replaceVertex :: Eq a => a -> a -> Graph a -> Graph a -- x by y"""  #420 (line in Coconut source)
    return _coconut_tail_call_of(mergeVertices)((_coconut_complex_partial(_coconut.operator.eq, {1: x}, 2, ())), y, g)  #421 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(replaceVertex)  #419 (line in Coconut source)


_coconut_typevar_A_34 = _coconut.typing.TypeVar("_coconut_typevar_A_34", infer_variance=True)  #424 (line in Coconut source)

@_coconut_tco  #425 (line in Coconut source)
def mergeVertices(pred: _coconut.typing.Callable[[_coconut_typevar_A_34], bool], y: _coconut_typevar_A_34, g: Graph[_coconut_typevar_A_34]) -> Graph[_coconut_typevar_A_34]:  #424 (line in Coconut source)
    """mergeVertices :: (a -> Bool) -> a -> Graph a -> Graph a -- those that satisfy it into y"""  #425 (line in Coconut source)
    return _coconut_tail_call_of(g.__fmap__)(lambda x: y if pred(x) else x)  #426 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mergeVertices)  #424 (line in Coconut source)


_coconut_typevar_A_35 = _coconut.typing.TypeVar("_coconut_typevar_A_35", infer_variance=True)  #429 (line in Coconut source)

@_coconut_tco  #430 (line in Coconut source)
def splitVertex(x: _coconut_typevar_A_35, ys: _coconut.typing.Iterable[_coconut_typevar_A_35], g: Graph[_coconut_typevar_A_35]) -> Graph[_coconut_typevar_A_35]:  #429 (line in Coconut source)
    """splitVertex :: Eq a => a -> [a] -> Graph a -> Graph a -- into these, each with all of its edges"""  #430 (line in Coconut source)
    parts = vertices(ys)  #431 (line in Coconut source)
    return _coconut_tail_call_of(g.__bind__)(lambda v: parts if v == x else Vertex(v))  #432 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(splitVertex)  #429 (line in Coconut source)


_coconut_typevar_A_36 = _coconut.typing.TypeVar("_coconut_typevar_A_36", infer_variance=True)  #435 (line in Coconut source)

@_coconut_tco  #436 (line in Coconut source)
def transpose(g: Graph[_coconut_typevar_A_36]) -> Graph[_coconut_typevar_A_36]:  #435 (line in Coconut source)
    """transpose :: Graph a -> Graph a -- with every edge the other way"""  #436 (line in Coconut source)
    return _coconut_tail_call_of(foldg)(Empty(), Vertex, Overlay, flip(Connect), g)  #437 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(transpose)  #435 (line in Coconut source)


_coconut_typevar_A_37 = _coconut.typing.TypeVar("_coconut_typevar_A_37", infer_variance=True)  #440 (line in Coconut source)

@_coconut_tco  #441 (line in Coconut source)
def induce(pred: _coconut.typing.Callable[[_coconut_typevar_A_37], bool], g: Graph[_coconut_typevar_A_37]) -> Graph[_coconut_typevar_A_37]:  #440 (line in Coconut source)
    """induce :: (a -> Bool) -> Graph a -> Graph a -- only the vertices that satisfy it"""  #441 (line in Coconut source)
    return _coconut_tail_call_of(foldg)(  #442 (line in Coconut source)
        Empty(),  #443 (line in Coconut source)
        lambda x: Vertex(x) if pred(x) else Empty(),  #444 (line in Coconut source)
        _nonempty_op(Overlay),  #445 (line in Coconut source)
        _nonempty_op(Connect),  #446 (line in Coconut source)
        g)  #447 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(induce)  #440 (line in Coconut source)


def _nonempty_op(op: _coconut.typing.Callable[[T.Any, T.Any], T.Any]) -> (_coconut.typing.Callable[[T.Any, T.Any], T.Any]):  #451 (line in Coconut source)
    """An operation that doesn't keep any Empty in the graph."""  #452 (line in Coconut source)
    return lambda x, y: x if (_coconut.isinstance)(y, Empty) else y if (_coconut.isinstance)(x, Empty) else op(x, y)  #453 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_nonempty_op)  #451 (line in Coconut source)


_coconut_typevar_A_38 = _coconut.typing.TypeVar("_coconut_typevar_A_38", infer_variance=True)  #456 (line in Coconut source)

@_coconut_tco  #457 (line in Coconut source)
def induceJust(g: Graph[Maybe[_coconut_typevar_A_38]]) -> Graph[_coconut_typevar_A_38]:  #456 (line in Coconut source)
    """induceJust :: Graph (Maybe a) -> Graph a"""  #457 (line in Coconut source)
    return _coconut_tail_call_of(foldg)(  #458 (line in Coconut source)
        Empty(),  #459 (line in Coconut source)
        lambda x: Vertex(x.x) if (isinstance)(x, Just) else Empty(),  #460 (line in Coconut source)
        _nonempty_op(Overlay),  #461 (line in Coconut source)
        _nonempty_op(Connect),  #462 (line in Coconut source)
        g)  #463 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(induceJust)  #456 (line in Coconut source)


_coconut_typevar_A_39 = _coconut.typing.TypeVar("_coconut_typevar_A_39", infer_variance=True)  #467 (line in Coconut source)

@_coconut_tco  #471 (line in Coconut source)
def simplify(g: Graph[_coconut_typevar_A_39]) -> Graph[_coconut_typevar_A_39]:  #467 (line in Coconut source)
    """
    simplify :: Ord a => Graph a -> Graph a
    -- the same graph as a smaller expression, where one of the operations is of a graph with a part of it
    """  #471 (line in Coconut source)
    return _coconut_tail_call_of(foldg)(Empty(), Vertex, _simple(Overlay), _simple(Connect), g)  #472 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(simplify)  #467 (line in Coconut source)


def _simple(op: _coconut.typing.Callable[[T.Any, T.Any], T.Any]) -> (_coconut.typing.Callable[[T.Any, T.Any], T.Any]):  #475 (line in Coconut source)
    def simpler(x: T.Any, y: T.Any) -> T.Any:  #476 (line in Coconut source)
        both = op(x, y)  #477 (line in Coconut source)
        return x if x == both else y if y == both else both  #478 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(simpler, None, lambda: {"T": lambda: T})  #476 (line in Coconut source)


    return simpler  #480 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_simple)  #475 (line in Coconut source)


_coconut_typevar_A_40 = _coconut.typing.TypeVar("_coconut_typevar_A_40", infer_variance=True)  #483 (line in Coconut source)

@_coconut_tco  #487 (line in Coconut source)
def compose(x: Graph[_coconut_typevar_A_40], y: Graph[_coconut_typevar_A_40]) -> Graph[_coconut_typevar_A_40]:  #483 (line in Coconut source)
    """
    compose :: Ord a => Graph a -> Graph a -> Graph a
    -- an edge from u to w for each from u to v in x and from v to w in y
    """  #487 (line in Coconut source)
    into, out = toAdjacencyMap(transpose(x)), toAdjacencyMap(y)  #488 (line in Coconut source)
    return _coconut_tail_call_of(overlays)((biclique(sorted(us), sorted(ws)) for v in _AM.vertexList(into) for us, ws in [(_AM.postSet(v, into), _AM.postSet(v, out)),] if us and ws))  # type: ignore  #489 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(compose)  #483 (line in Coconut source)


_coconut_typevar_A_41 = _coconut.typing.TypeVar("_coconut_typevar_A_41", infer_variance=True)  #495 (line in Coconut source)
_coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #495 (line in Coconut source)

@_coconut_tco  #499 (line in Coconut source)
def box(x: Graph[_coconut_typevar_A_41], y: Graph[_coconut_typevar_B_4]) -> Graph[(_coconut.typing.Tuple[_coconut_typevar_A_41, _coconut_typevar_B_4])]:  #495 (line in Coconut source)
    """
    box :: Graph a -> Graph b -> Graph (a, b)
    -- their Cartesian product, so a box of two paths is a grid
    """  #499 (line in Coconut source)
    return _coconut_tail_call_of(overlays)(  #500 (line in Coconut source)
        [_each(lambda a: y.__fmap__(lambda b: (a, b)), x), _each(lambda b: x.__fmap__(lambda a: (a, b)), y)])  #501 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(box)  #495 (line in Coconut source)


_coconut_typevar_A_42 = _coconut.typing.TypeVar("_coconut_typevar_A_42", infer_variance=True)  #505 (line in Coconut source)

@_coconut_tco  #506 (line in Coconut source)
def _each(func: _coconut.typing.Callable[[_coconut_typevar_A_42], Graph[T.Any]], g: Graph[_coconut_typevar_A_42]) -> Graph[T.Any]:  #505 (line in Coconut source)
    return _coconut_tail_call_of(foldg)(Empty(), func, Overlay, Overlay, g)  #506 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_each)  #505 (line in Coconut source)


def _between(  #509 (line in Coconut source)
    g: Graph[T.Any],  #510 (line in Coconut source)
    ends: (_coconut.typing.Tuple[T.Any, T.Any]),  #511 (line in Coconut source)
    new: int  #512 (line in Coconut source)
    ) -> T.List[(_coconut.typing.Tuple[Graph[T.Any], T.Any, T.Any, int])]:  #513 (line in Coconut source)
    """
    Every part of an expression, with a source and a sink that it's between,
    where there's a new number between the two parts of each Connect, so
    there's a way from one leaf to another if there's an edge between them.
    The last number is of the next Connect, for each part.
    """  #519 (line in Coconut source)

    def step(state: T.Any) -> _coconut.typing.Optional[(_coconut.typing.Tuple[T.Any, T.Any])]:  #521 (line in Coconut source)
        stack, i = state  #522 (line in Coconut source)
        if not stack:  #523 (line in Coconut source)
            return None  #524 (line in Coconut source)
        (node, s, t), rest = stack  #525 (line in Coconut source)
        _coconut_case_match_to_2 = node  #526 (line in Coconut source)
        _coconut_case_match_check_2 = False  # type: _coconut.bool  #527 (line in Coconut source)
        if TYPE_CHECKING:  #527 (line in Coconut source)
            _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #527 (line in Coconut source)
            _coconut_match_set_name_x = _coconut.unmatched  #527 (line in Coconut source)
            _coconut_match_set_name_y = _coconut.unmatched  #527 (line in Coconut source)
            x = _coconut.unmatched  #527 (line in Coconut source)
            y = _coconut.unmatched  #527 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, Overlay):  #527 (line in Coconut source)
            _coconut_match_temp_11 = _coconut_match_data_fields(_coconut_case_match_to_2, Overlay, 'Overlay', 2)  #527 (line in Coconut source)
            if _coconut_match_temp_11 is not None:  #527 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_11[0]  #527 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_11[1]  #527 (line in Coconut source)
                _coconut_case_match_check_2 = True  #527 (line in Coconut source)
        if _coconut_case_match_check_2:  #527 (line in Coconut source)
            x = _coconut_match_set_name_x  #527 (line in Coconut source)
            y = _coconut_match_set_name_y  #527 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #527 (line in Coconut source)
            if TYPE_CHECKING:  #527 (line in Coconut source)
                assert _coconut.isinstance(node, Overlay)  #527 (line in Coconut source)
            return ((node, s, t, i), (((x, s, t), ((y, s, t), rest)), i))  #527 (line in Coconut source)
        if _coconut_case_match_check_2 is False:  #528 (line in Coconut source)
            if TYPE_CHECKING:  #528 (line in Coconut source)
                _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #529 (line in Coconut source)
                assert not _coconut.isinstance(node, Overlay)  #529 (line in Coconut source)
                _coconut_match_set_name_x = _coconut.unmatched  #528 (line in Coconut source)
                _coconut_match_set_name_y = _coconut.unmatched  #528 (line in Coconut source)
                x = _coconut.unmatched  #528 (line in Coconut source)
                y = _coconut.unmatched  #528 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, Connect):  #528 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_data_fields(_coconut_case_match_to_2, Connect, 'Connect', 2)  #528 (line in Coconut source)
                if _coconut_match_temp_12 is not None:  #528 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_12[0]  #528 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_12[1]  #528 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #528 (line in Coconut source)
            if _coconut_case_match_check_2:  #528 (line in Coconut source)
                x = _coconut_match_set_name_x  #528 (line in Coconut source)
                y = _coconut_match_set_name_y  #528 (line in Coconut source)
            if _coconut_case_match_check_2 is True:  #528 (line in Coconut source)
                if TYPE_CHECKING:  #528 (line in Coconut source)
                    assert _coconut.isinstance(node, Connect)  #529 (line in Coconut source)
                return ((node, s, t, i), (((x, s, i), ((y, i, t), rest)), i + 1))  #529 (line in Coconut source)
        if TYPE_CHECKING:  #531 (line in Coconut source)
            assert not _coconut.isinstance(node, Connect)  #531 (line in Coconut source)
        return ((node, s, t, i), (rest, i))  #531 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(step, None, lambda: {"T": lambda: T, "_coconut": lambda: _coconut})  #521 (line in Coconut source)


    return list(unfold(step, (((g, *ends), ()), new)))  #533 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_between)  #509 (line in Coconut source)


_coconut_typevar_A_43 = _coconut.typing.TypeVar("_coconut_typevar_A_43", infer_variance=True)  #536 (line in Coconut source)

@_coconut_tco  #542 (line in Coconut source)
def sparsify(g: Graph[_coconut_typevar_A_43]) -> Graph[Either[int, _coconut_typevar_A_43]]:  #536 (line in Coconut source)
    """
    sparsify :: Graph a -> Graph (Either Int a)
    -- a graph with about as many edges as the expression has leaves, where
    --  there's a path from Right(x) to Right(y) through Lefts if there's an
    --  edge from x to y in g
    """  #542 (line in Coconut source)
    # (the last number isn't known until the others are, so it's None until then)
    parts = _between(g, (0, None), 1)  #544 (line in Coconut source)
    end = parts[-1][3]  #545 (line in Coconut source)
    at = lambda i: Left(end if i is None else i)  #546 (line in Coconut source)
    return _coconut_tail_call_of(overlays)(  #547 (line in Coconut source)
        (clique([at(s), Right(node.x), at(t)]) if (_coconut.isinstance)(node, Vertex) else path(  #548 (line in Coconut source)
            [at(s), at(t)])  #549 (line in Coconut source)
        for node, s, t, _ in parts if not _children(node)))  #551 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sparsify)  #536 (line in Coconut source)


@_coconut_tco  #555 (line in Coconut source)
def sparsifyKL(n: int, g: Graph[int]) -> _KL.Graph:  #555 (line in Coconut source)
    """
    sparsifyKL :: Int -> Graph Int -> KL.Graph
    -- sparsify for a graph of numbers from 1 to n, as one of Data.Graph's,
    --  where the vertices after n are the Lefts
    """  #560 (line in Coconut source)
    parts = _between(g, (n + 1, n + 2), n + 3)  #561 (line in Coconut source)

    def found(  #563 (line in Coconut source)
        node: Graph[int],  #564 (line in Coconut source)
        s: int,  #565 (line in Coconut source)
        t: int,  #566 (line in Coconut source)
        i: int  #567 (line in Coconut source)
        ) -> T.List[(_coconut.typing.Tuple[int, int])]:  #568 (line in Coconut source)
        _coconut_case_match_to_3 = node  #568 (line in Coconut source)
        _coconut_case_match_check_3 = False  # type: _coconut.bool  #569 (line in Coconut source)
        if TYPE_CHECKING:  #569 (line in Coconut source)
            _coconut_case_match_to_3_orig = _coconut_case_match_to_3  #569 (line in Coconut source)
            _coconut_match_set_name_x = _coconut.unmatched  #569 (line in Coconut source)
            x = _coconut.unmatched  #569 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_3, Vertex):  #569 (line in Coconut source)
            _coconut_match_temp_13 = _coconut_match_data_fields(_coconut_case_match_to_3, Vertex, 'Vertex', 1)  #569 (line in Coconut source)
            if _coconut_match_temp_13 is not None:  #569 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_13[0]  #569 (line in Coconut source)
                _coconut_case_match_check_3 = True  #569 (line in Coconut source)
        if _coconut_case_match_check_3:  #569 (line in Coconut source)
            x = _coconut_match_set_name_x  #569 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #569 (line in Coconut source)
            return [(s, x), (x, t)]  #569 (line in Coconut source)
        if _coconut_case_match_check_3 is False:  #570 (line in Coconut source)
            if TYPE_CHECKING:  #570 (line in Coconut source)
                _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #570 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_3, Connect):  #570 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_data_fields(_coconut_case_match_to_3, Connect, 'Connect', 2)  #570 (line in Coconut source)
                if _coconut_match_temp_14 is not None:  #570 (line in Coconut source)
                    _coconut_case_match_check_3 = True  #570 (line in Coconut source)
            if _coconut_case_match_check_3 is True:  #570 (line in Coconut source)
                return [(s, i), (i, t)]  #570 (line in Coconut source)
        return []  #571 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(found, None,  #563 (line in Coconut source)
        lambda: {"Graph": lambda: Graph, "int": lambda: int,  #564 (line in Coconut source)
        "T": lambda: T, "_coconut": lambda: _coconut})  #568 (line in Coconut source)


    return _coconut_tail_call_of(_KL.buildG)(  #573 (line in Coconut source)
        (1, parts[-1][3] - 1), [(n + 1, n + 2),] + list(flatten(starmap(found, parts))))  #574 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sparsifyKL)  #555 (line in Coconut source)


_coconut_typevar_A_44 = _coconut.typing.TypeVar("_coconut_typevar_A_44", infer_variance=True)  #578 (line in Coconut source)
if TYPE_CHECKING:  #578 (line in Coconut source)
    class _coconut_data_fields_Context(_coconut.typing.Tuple['T.List[_coconut_typevar_A_44]', 'T.List[_coconut_typevar_A_44]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_44]):  #578 (line in Coconut source)
        __match_args__ = ('inputs', 'outputs')  #578 (line in Coconut source)
        def __new__(cls, inputs: 'T.List[_coconut_typevar_A_44]', outputs: 'T.List[_coconut_typevar_A_44]'):  #578 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #578 (line in Coconut source)
        @_coconut.property  #578 (line in Coconut source)
        def inputs(self) -> 'T.List[_coconut_typevar_A_44]':  #578 (line in Coconut source)
            raise _coconut.NotImplementedError()  #578 (line in Coconut source)
        @_coconut.property  #578 (line in Coconut source)
        def outputs(self) -> 'T.List[_coconut_typevar_A_44]':  #578 (line in Coconut source)
            raise _coconut.NotImplementedError()  #578 (line in Coconut source)
else:  #578 (line in Coconut source)
    class _coconut_data_fields_Context(_coconut.NamedTuple("Context", [("inputs", 'T.List[_coconut_typevar_A_44]'), ("outputs", 'T.List[_coconut_typevar_A_44]')]), _coconut.typing.Generic[_coconut_typevar_A_44]):  #578 (line in Coconut source)
        __slots__ = ()  #578 (line in Coconut source)
class Context(_coconut_data_fields_Context[_coconut_typevar_A_44], _coconut.typing.Generic[_coconut_typevar_A_44]):  #578 (line in Coconut source)
    """
    data Context a = Context {inputs :: [a], outputs :: [a]}
    -- the vertices with edges to and from some part of a graph
    """  #582 (line in Coconut source)
    __slots__ = ()  #578 (line in Coconut source)
    _coconut_is_data = True  #578 (line in Coconut source)
    __match_args__ = ('inputs', 'outputs')  #578 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #578 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #578 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #578 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #578 (line in Coconut source)
    def __eq__(self, other):  #578 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #578 (line in Coconut source)
    def __hash__(self):  #578 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #578 (line in Coconut source)
    if not TYPE_CHECKING:  #578 (line in Coconut source)
        inputs: T.List[_coconut_typevar_A_44]  #578 (line in Coconut source)
        outputs: T.List[_coconut_typevar_A_44]  #578 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #578 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #578 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #578 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #578 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #578 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #578 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (inputs, outputs,) = _coconut.data_field_getters(2)  #578 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #578 (line in Coconut source)
    __record_syntax__ = True  #583 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('inputs', 'outputs'))  #583 (line in Coconut source)

_coconut_typevar_A_45 = _coconut.typing.TypeVar("_coconut_typevar_A_45", infer_variance=True)  #586 (line in Coconut source)

@_coconut_tco  #590 (line in Coconut source)
def context(pred: _coconut.typing.Callable[[_coconut_typevar_A_45], bool], g: Graph[_coconut_typevar_A_45]) -> Maybe[Context[_coconut_typevar_A_45]]:  #586 (line in Coconut source)
    """
    context :: (a -> Bool) -> Graph a -> Maybe (Context a)
    -- of the vertices that satisfy it, or Nothing if none do
    """  #590 (line in Coconut source)

    # (whether it has any of them, what's before them, what's after them, and all of its vertices)
    def connected(x: T.Any, y: T.Any) -> T.Any:  #593 (line in Coconut source)
        return (x[0] or y[0],  #594 (line in Coconut source)
            (x[3] if y[0] else x[1]) + y[1],  #595 (line in Coconut source)
            x[2] + (y[3] if x[0] else y[2]),  #596 (line in Coconut source)
            x[3] + y[3])  #597 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(connected, None, lambda: {"T": lambda: T})  #593 (line in Coconut source)


    ok, before, after, _ = foldg(  #600 (line in Coconut source)
        (False, [], [], []),  #601 (line in Coconut source)
        lambda x: (pred(x), [], [], [x,]),  #602 (line in Coconut source)
        lambda x, y: (x[0] or y[0], x[1] + y[1], x[2] + y[2], x[3] + y[3]),  #603 (line in Coconut source)
        connected,  #604 (line in Coconut source)
        g)  #605 (line in Coconut source)
    if ok:  #607 (line in Coconut source)
        return _coconut_tail_call_of(Just)(Context(before, after))  #607 (line in Coconut source)
    return nothing  #607 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(context)  #586 (line in Coconut source)


__all__ = [  #610 (line in Coconut source)
    "vertex",  #611 (line in Coconut source)
    "edges",  #612 (line in Coconut source)
    "Graph",  #613 (line in Coconut source)
    "foldg",  #614 (line in Coconut source)
    "buildg",  #615 (line in Coconut source)
    "empty",  #616 (line in Coconut source)
    "edge",  #617 (line in Coconut source)
    "overlay",  #618 (line in Coconut source)
    "connect",  #619 (line in Coconut source)
    "vertices",  #620 (line in Coconut source)
    "overlays",  #621 (line in Coconut source)
    "connects",  #622 (line in Coconut source)
    "toAdjacencyMap",  #623 (line in Coconut source)
    "fromAdjacencyMap",  #624 (line in Coconut source)
    "isSubgraphOf",  #625 (line in Coconut source)
    "isSameAs",  #626 (line in Coconut source)
    "isEmpty",  #627 (line in Coconut source)
    "size",  #628 (line in Coconut source)
    "hasVertex",  #629 (line in Coconut source)
    "hasEdge",  #630 (line in Coconut source)
    "vertexCount",  #631 (line in Coconut source)
    "edgeCount",  #632 (line in Coconut source)
    "vertexList",  #633 (line in Coconut source)
    "edgeList",  #634 (line in Coconut source)
    "vertexSet",  #635 (line in Coconut source)
    "edgeSet",  #636 (line in Coconut source)
    "adjacencyList",  #637 (line in Coconut source)
    "path",  #638 (line in Coconut source)
    "circuit",  #639 (line in Coconut source)
    "clique",  #640 (line in Coconut source)
    "biclique",  #641 (line in Coconut source)
    "star",  #642 (line in Coconut source)
    "stars",  #643 (line in Coconut source)
    "tree",  #644 (line in Coconut source)
    "forest",  #645 (line in Coconut source)
    "mesh",  #646 (line in Coconut source)
    "torus",  #647 (line in Coconut source)
    "deBruijn",  #648 (line in Coconut source)
    "removeVertex",  #649 (line in Coconut source)
    "removeEdge",  #650 (line in Coconut source)
    "replaceVertex",  #651 (line in Coconut source)
    "mergeVertices",  #652 (line in Coconut source)
    "splitVertex",  #653 (line in Coconut source)
    "transpose",  #654 (line in Coconut source)
    "induce",  #655 (line in Coconut source)
    "induceJust",  #656 (line in Coconut source)
    "simplify",  #657 (line in Coconut source)
    "compose",  #658 (line in Coconut source)
    "box",  #659 (line in Coconut source)
    "sparsify",  #660 (line in Coconut source)
    "sparsifyKL",  #661 (line in Coconut source)
    "Context",  #662 (line in Coconut source)
    "context",  #663 (line in Coconut source)
    "Empty",  #664 (line in Coconut source)
    "Vertex",  #665 (line in Coconut source)
    "Overlay",  #666 (line in Coconut source)
    "Connect"]  #667 (line in Coconut source)
