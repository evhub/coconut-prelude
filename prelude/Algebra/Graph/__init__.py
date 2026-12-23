#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xf6bb47ef

# Compiled with Coconut version 3.4.0-post_dev34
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
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev34', '39', True)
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



if TYPE_CHECKING:  #23 (line in Coconut source)
    import typing as T  #23 (line in Coconut source)
else:  #23 (line in Coconut source)
    try:  #23 (line in Coconut source)
        T = _coconut.typing  #23 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #23 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #23 (line in Coconut source)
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
from prelude.Data.Tree import Node  #29 (line in Coconut source)
import prelude.Algebra.Graph.AdjacencyMap as _AM  #30 (line in Coconut source)
import prelude.Data.Graph as _KL  #31 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #34 (line in Coconut source)
if TYPE_CHECKING: _coconut_union_type_Graph: 'Graph[_coconut.typing.Any]'  #34 (line in Coconut source)
class _coconut_union_Graph(_coconut.union_base, Monadic[_coconut_typevar_A_0], Algebraic, _coconut.typing.Generic[_coconut_typevar_A_0]):  #34 (line in Coconut source)
    """
    data Graph a = Empty | Vertex a | Overlay (Graph a) (Graph a) | Connect (Graph a) (Graph a)
    """  #37 (line in Coconut source)
    __slots__ = ()  #34 (line in Coconut source)
    if TYPE_CHECKING:  #34 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_Graph[_coconut.typing.Any]], ...]]'  #34 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Graph[_coconut.typing.Any]]]'  #34 (line in Coconut source)
    else:  #34 (line in Coconut source)
        _coconut_union_variants = ('Empty', 'Vertex', 'Overlay', 'Connect')  #34 (line in Coconut source)

    def __overlay__(self: _coconut.typing.Union[Empty[_coconut_typevar_A_0], Vertex[_coconut_typevar_A_0], Overlay[_coconut_typevar_A_0], Connect[_coconut_typevar_A_0]], other: T.Any) -> T.Any:  # pyright: ignore[reportGeneralTypeIssues]  #44 (line in Coconut source)
        return Overlay(self, other)  #44 (line in Coconut source)


    def __connect__(self: _coconut.typing.Union[Empty[_coconut_typevar_A_0], Vertex[_coconut_typevar_A_0], Overlay[_coconut_typevar_A_0], Connect[_coconut_typevar_A_0]], other: T.Any) -> T.Any:  # pyright: ignore[reportGeneralTypeIssues]  #46 (line in Coconut source)
        return Connect(self, other)  #46 (line in Coconut source)


    @staticmethod  #48 (line in Coconut source)
    def __vertex__(x: T.Any) -> T.Any:  #49 (line in Coconut source)
        return Vertex(x)  #49 (line in Coconut source)


    @staticmethod  #51 (line in Coconut source)
    def __mempty__() -> T.Any:  #52 (line in Coconut source)
        return Empty()  #52 (line in Coconut source)


    @_coconut_tco  #54 (line in Coconut source)
    def __toAdjacencyMap__(self: _coconut.typing.Union[Empty[_coconut_typevar_A_0], Vertex[_coconut_typevar_A_0], Overlay[_coconut_typevar_A_0], Connect[_coconut_typevar_A_0]]) -> T.Any:  # pyright: ignore[reportGeneralTypeIssues]  #54 (line in Coconut source)
        return _coconut_tail_call_of(toAdjacencyMap)(self)  #54 (line in Coconut source)


    @_coconut_tco  #56 (line in Coconut source)
    def __foldg__(self: _coconut.typing.Union[Empty[_coconut_typevar_A_0], Vertex[_coconut_typevar_A_0], Overlay[_coconut_typevar_A_0], Connect[_coconut_typevar_A_0]], e: T.Any, v: T.Any, o: T.Any, c: T.Any) -> T.Any:  # pyright: ignore[reportGeneralTypeIssues]  #56 (line in Coconut source)
        return _coconut_tail_call_of(foldg)(e, v, o, c, self)  #56 (line in Coconut source)


    def __eq__(self: _coconut.typing.Union[Empty[_coconut_typevar_A_0], Vertex[_coconut_typevar_A_0], Overlay[_coconut_typevar_A_0], Connect[_coconut_typevar_A_0]], other: object) -> bool:  # pyright: ignore[reportGeneralTypeIssues]  #58 (line in Coconut source)
        return (isinstance)(other, Graph) and toAdjacencyMap(self) == toAdjacencyMap(other)  # type: ignore  #59 (line in Coconut source)


    def __ne__(self: _coconut.typing.Union[Empty[_coconut_typevar_A_0], Vertex[_coconut_typevar_A_0], Overlay[_coconut_typevar_A_0], Connect[_coconut_typevar_A_0]], other: object) -> bool:  # pyright: ignore[reportGeneralTypeIssues]  #61 (line in Coconut source)
        return not self == other  #61 (line in Coconut source)


    def __hash__(self: _coconut.typing.Union[Empty[_coconut_typevar_A_0], Vertex[_coconut_typevar_A_0], Overlay[_coconut_typevar_A_0], Connect[_coconut_typevar_A_0]]) -> int:  # pyright: ignore[reportGeneralTypeIssues]  #63 (line in Coconut source)
        return hash(toAdjacencyMap(self))  #63 (line in Coconut source)


    @_coconut_tco  #65 (line in Coconut source)
    def __orderKey__(self: _coconut.typing.Union[Empty[_coconut_typevar_A_0], Vertex[_coconut_typevar_A_0], Overlay[_coconut_typevar_A_0], Connect[_coconut_typevar_A_0]]) -> T.Any:  # pyright: ignore[reportGeneralTypeIssues]  #65 (line in Coconut source)
        return _coconut_tail_call_of(toAdjacencyMap(self).__orderKey__)()  #65 (line in Coconut source)


    @_coconut_tco  #67 (line in Coconut source)
    def __fmap__(self: _coconut.typing.Union[Empty[_coconut_typevar_A_0], Vertex[_coconut_typevar_A_0], Overlay[_coconut_typevar_A_0], Connect[_coconut_typevar_A_0]], func: T.Any) -> T.Any:  # pyright: ignore[reportGeneralTypeIssues]  #67 (line in Coconut source)
        return _coconut_tail_call_of(foldg)(Empty(), _coconut_base_compose(func, (Vertex, 0, False)), Overlay, Connect, self)  #67 (line in Coconut source)


    @staticmethod  #69 (line in Coconut source)
    def __pure__(x: T.Any) -> T.Any:  #70 (line in Coconut source)
        return Vertex(x)  #70 (line in Coconut source)


    @_coconut_tco  #72 (line in Coconut source)
    def __bind__(self: _coconut.typing.Union[Empty[_coconut_typevar_A_0], Vertex[_coconut_typevar_A_0], Overlay[_coconut_typevar_A_0], Connect[_coconut_typevar_A_0]], func: T.Any) -> T.Any:  # pyright: ignore[reportGeneralTypeIssues]  #72 (line in Coconut source)
        return _coconut_tail_call_of(foldg)(Empty(), func, Overlay, Connect, self)  #72 (line in Coconut source)


    @_coconut_tco  #74 (line in Coconut source)
    def __ap__(self: _coconut.typing.Union[Empty[_coconut_typevar_A_0], Vertex[_coconut_typevar_A_0], Overlay[_coconut_typevar_A_0], Connect[_coconut_typevar_A_0]], xs: T.Any) -> T.Any:  # pyright: ignore[reportGeneralTypeIssues]  #74 (line in Coconut source)
        return _coconut_tail_call_of(self.__bind__)(xs.__fmap__)  #74 (line in Coconut source)


    @staticmethod  #76 (line in Coconut source)
    def __empty__() -> T.Any:  #77 (line in Coconut source)
        return Empty()  #77 (line in Coconut source)


    def __alt__(self: _coconut.typing.Union[Empty[_coconut_typevar_A_0], Vertex[_coconut_typevar_A_0], Overlay[_coconut_typevar_A_0], Connect[_coconut_typevar_A_0]], other: T.Any) -> T.Any:  # pyright: ignore[reportGeneralTypeIssues]  #79 (line in Coconut source)
        return Overlay(self, other)  #79 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #34 (line in Coconut source)
_coconut.class_named(_coconut_py_str('Graph'))(_coconut_union_Graph)  #34 (line in Coconut source)
class Empty(_coconut_union_Graph[_coconut_typevar_A_0], _coconut.collections.namedtuple("Empty", ()), _coconut.union_variant, Monadic[_coconut_typevar_A_0], Algebraic):  #38 (line in Coconut source)
    __slots__ = ()  #38 (line in Coconut source)
    _coconut_is_data = True  #38 (line in Coconut source)
    __match_args__ = ()  #38 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #38 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #38 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #38 (line in Coconut source)
    if not TYPE_CHECKING:  #38 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #38 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #38 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #38 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #38 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #38 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #38 (line in Coconut source)

if TYPE_CHECKING:  #39 (line in Coconut source)
    class _coconut_data_fields_Vertex(_coconut.typing.Tuple['_coconut_typevar_A_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #39 (line in Coconut source)
        __match_args__ = ('x',)  #39 (line in Coconut source)
        def __new__(cls, x: '_coconut_typevar_A_0'):  #39 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #39 (line in Coconut source)
        @_coconut.property  #39 (line in Coconut source)
        def x(self) -> '_coconut_typevar_A_0':  #39 (line in Coconut source)
            raise _coconut.NotImplementedError()  #39 (line in Coconut source)
else:  #39 (line in Coconut source)
    class _coconut_data_fields_Vertex(_coconut.typing.NamedTuple("Vertex", [("x", '_coconut_typevar_A_0')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #39 (line in Coconut source)
        __slots__ = ()  #39 (line in Coconut source)
class Vertex(_coconut_union_Graph[_coconut_typevar_A_0], _coconut_data_fields_Vertex[_coconut_typevar_A_0], _coconut.union_variant, Monadic[_coconut_typevar_A_0], Algebraic):  #39 (line in Coconut source)
    __slots__ = ()  #39 (line in Coconut source)
    _coconut_is_data = True  #39 (line in Coconut source)
    __match_args__ = ('x',)  #39 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #39 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #39 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #39 (line in Coconut source)
    if not TYPE_CHECKING:  #39 (line in Coconut source)
        x: _coconut_typevar_A_0  #39 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #39 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #39 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #39 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #39 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #39 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #39 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #39 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x',))  #39 (line in Coconut source)
if TYPE_CHECKING:  #40 (line in Coconut source)
    class _coconut_data_fields_Overlay(_coconut.typing.Tuple['Graph[_coconut_typevar_A_0]', 'Graph[_coconut_typevar_A_0]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #40 (line in Coconut source)
        __match_args__ = ('first', 'second')  #40 (line in Coconut source)
        def __new__(cls, first: 'Graph[_coconut_typevar_A_0]', second: 'Graph[_coconut_typevar_A_0]'):  #40 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #40 (line in Coconut source)
        @_coconut.property  #40 (line in Coconut source)
        def first(self) -> 'Graph[_coconut_typevar_A_0]':  #40 (line in Coconut source)
            raise _coconut.NotImplementedError()  #40 (line in Coconut source)
        @_coconut.property  #40 (line in Coconut source)
        def second(self) -> 'Graph[_coconut_typevar_A_0]':  #40 (line in Coconut source)
            raise _coconut.NotImplementedError()  #40 (line in Coconut source)
else:  #40 (line in Coconut source)
    class _coconut_data_fields_Overlay(_coconut.typing.NamedTuple("Overlay", [("first", 'Graph[_coconut_typevar_A_0]'), ("second", 'Graph[_coconut_typevar_A_0]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #40 (line in Coconut source)
        __slots__ = ()  #40 (line in Coconut source)
class Overlay(_coconut_union_Graph[_coconut_typevar_A_0], _coconut_data_fields_Overlay[_coconut_typevar_A_0], _coconut.union_variant, Monadic[_coconut_typevar_A_0], Algebraic):  #40 (line in Coconut source)
    __slots__ = ()  #40 (line in Coconut source)
    _coconut_is_data = True  #40 (line in Coconut source)
    __match_args__ = ('first', 'second')  #40 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #40 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #40 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #40 (line in Coconut source)
    if not TYPE_CHECKING:  #40 (line in Coconut source)
        first: Graph[_coconut_typevar_A_0]  #40 (line in Coconut source)
        second: Graph[_coconut_typevar_A_0]  #40 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #40 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #40 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #40 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #40 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #40 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (first, second,) = _coconut.data_field_getters(2)  #40 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #40 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('first', 'second'))  #40 (line in Coconut source)
if TYPE_CHECKING:  #41 (line in Coconut source)
    class _coconut_data_fields_Connect(_coconut.typing.Tuple['Graph[_coconut_typevar_A_0]', 'Graph[_coconut_typevar_A_0]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #41 (line in Coconut source)
        __match_args__ = ('first', 'second')  #41 (line in Coconut source)
        def __new__(cls, first: 'Graph[_coconut_typevar_A_0]', second: 'Graph[_coconut_typevar_A_0]'):  #41 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #41 (line in Coconut source)
        @_coconut.property  #41 (line in Coconut source)
        def first(self) -> 'Graph[_coconut_typevar_A_0]':  #41 (line in Coconut source)
            raise _coconut.NotImplementedError()  #41 (line in Coconut source)
        @_coconut.property  #41 (line in Coconut source)
        def second(self) -> 'Graph[_coconut_typevar_A_0]':  #41 (line in Coconut source)
            raise _coconut.NotImplementedError()  #41 (line in Coconut source)
else:  #41 (line in Coconut source)
    class _coconut_data_fields_Connect(_coconut.typing.NamedTuple("Connect", [("first", 'Graph[_coconut_typevar_A_0]'), ("second", 'Graph[_coconut_typevar_A_0]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #41 (line in Coconut source)
        __slots__ = ()  #41 (line in Coconut source)
class Connect(_coconut_union_Graph[_coconut_typevar_A_0], _coconut_data_fields_Connect[_coconut_typevar_A_0], _coconut.union_variant, Monadic[_coconut_typevar_A_0], Algebraic):  #41 (line in Coconut source)
    __slots__ = ()  #41 (line in Coconut source)
    _coconut_is_data = True  #41 (line in Coconut source)
    __match_args__ = ('first', 'second')  #41 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #41 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #41 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #41 (line in Coconut source)
    if not TYPE_CHECKING:  #41 (line in Coconut source)
        first: Graph[_coconut_typevar_A_0]  #41 (line in Coconut source)
        second: Graph[_coconut_typevar_A_0]  #41 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #41 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #41 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #41 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #41 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #41 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (first, second,) = _coconut.data_field_getters(2)  #41 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #41 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('first', 'second'))  #41 (line in Coconut source)

if TYPE_CHECKING:  #34 (line in Coconut source)
    Graph = _coconut.typing.Union[Empty[_coconut_typevar_A_0], Vertex[_coconut_typevar_A_0], Overlay[_coconut_typevar_A_0], Connect[_coconut_typevar_A_0]]  #34 (line in Coconut source)
else:  #34 (line in Coconut source)
    _coconut_union_Graph.__union_variants__ = (Empty, Vertex, Overlay, Connect)  #34 (line in Coconut source)
    _coconut_union_Graph.__union__ = _coconut_union_Graph  #34 (line in Coconut source)
    Graph = _coconut_union_Graph  #34 (line in Coconut source)

consume(map(ordered, (Empty, Vertex, Overlay, Connect)))  #82 (line in Coconut source)


if TYPE_CHECKING:  #85 (line in Coconut source)
    def _children(g: Graph[T.Any]) -> _coconut.typing.Sequence[T.Any]:  #85 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #85 (line in Coconut source)
else:  #85 (line in Coconut source)
    @_coconut_match_params('1 g', {"g": 'Graph[T.Any]', "return": '_coconut.typing.Sequence[T.Any]'})  #85 (line in Coconut source)
    def _children(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #85 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #85 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #85 (line in Coconut source)

        if TYPE_CHECKING:  #85 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #85 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #85 (line in Coconut source)
        if not _coconut_match_check_0:  #87 (line in Coconut source)
            if TYPE_CHECKING:  #87 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #87 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #87 (line in Coconut source)
                x = _coconut_sentinel  #87 (line in Coconut source)
                y = _coconut_sentinel  #87 (line in Coconut source)
            if _coconut_match_args_len == 1:  #87 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #87 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, Overlay):  #87 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_data_fields(_coconut_match_temp_0, Overlay, 'Overlay', 2)  #87 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #87 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_1[0]  #87 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_1[1]  #87 (line in Coconut source)
                        if not _coconut_match_kwargs:  #87 (line in Coconut source)
                            _coconut_match_check_0 = True  #87 (line in Coconut source)
            if _coconut_match_check_0:  #87 (line in Coconut source)
                x = _coconut_match_set_name_x  #87 (line in Coconut source)
                y = _coconut_match_set_name_y  #87 (line in Coconut source)

                return (x, y)  #87 (line in Coconut source)

        if not _coconut_match_check_0:  #88 (line in Coconut source)
            if TYPE_CHECKING:  #88 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #88 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #88 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #88 (line in Coconut source)
                x = _coconut_sentinel  #88 (line in Coconut source)
                y = _coconut_sentinel  #88 (line in Coconut source)
            if _coconut_match_args_len == 1:  #88 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #88 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, Connect):  #88 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_data_fields(_coconut_match_temp_2, Connect, 'Connect', 2)  #88 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #88 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_3[0]  #88 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_3[1]  #88 (line in Coconut source)
                        if not _coconut_match_kwargs:  #88 (line in Coconut source)
                            _coconut_match_check_0 = True  #88 (line in Coconut source)
            if _coconut_match_check_0:  #88 (line in Coconut source)
                x = _coconut_match_set_name_x  #88 (line in Coconut source)
                y = _coconut_match_set_name_y  #88 (line in Coconut source)

                return (x, y)  #88 (line in Coconut source)

        if not _coconut_match_check_0:  #89 (line in Coconut source)
            if TYPE_CHECKING:  #89 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #89 (line in Coconut source)
            if _coconut_match_args_len == 1:  #89 (line in Coconut source)
                if not _coconut_match_kwargs:  #89 (line in Coconut source)
                    _coconut_match_check_0 = True  #89 (line in Coconut source)
            if _coconut_match_check_0:  #89 (line in Coconut source)

                return ()  #89 (line in Coconut source)



        if _coconut_match_check_0 is False:  #85 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _children:', _coconut_match_args, _coconut_match_kwargs)  #85 (line in Coconut source)




_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #92 (line in Coconut source)
_coconut_typevar_R_0 = _coconut.typing.TypeVar("_coconut_typevar_R_0", infer_variance=True)  #92 (line in Coconut source)

@_coconut_tco  #92 (line in Coconut source)
def foldg(e: _coconut_typevar_R_0, v: _coconut.typing.Callable[[_coconut_typevar_A_1], _coconut_typevar_R_0], o: _coconut.typing.Callable[[_coconut_typevar_R_0, _coconut_typevar_R_0], _coconut_typevar_R_0], c: _coconut.typing.Callable[[_coconut_typevar_R_0, _coconut_typevar_R_0], _coconut_typevar_R_0], g: Graph[_coconut_typevar_A_1]) -> _coconut_typevar_R_0:  #92 (line in Coconut source)
    """
    foldg :: b -> (a -> b) -> (b -> b -> b) -> (b -> b -> b) -> Graph a -> b
    -- replaces Empty, Vertex, Overlay, and Connect by these (however deep the
    --  graph is, this takes none of the stack)
    """  #97 (line in Coconut source)

    @_coconut_tco  #99 (line in Coconut source)
    def combine(node: Graph[_coconut_typevar_A_1], results: _coconut.typing.Sequence[_coconut_typevar_R_0]) -> _coconut_typevar_R_0:  #99 (line in Coconut source)
        _coconut_case_match_to_0 = node  #99 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #100 (line in Coconut source)
        if TYPE_CHECKING:  #100 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #100 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Empty):  #100 (line in Coconut source)
            _coconut_match_temp_4 = _coconut_match_data_fields(_coconut_case_match_to_0, Empty, 'Empty', 0)  #100 (line in Coconut source)
            if _coconut_match_temp_4 is not None:  #100 (line in Coconut source)
                _coconut_case_match_check_0 = True  #100 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #100 (line in Coconut source)
            return e  #100 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #101 (line in Coconut source)
            if TYPE_CHECKING:  #101 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #101 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #101 (line in Coconut source)
                x = _coconut_sentinel  #101 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, Vertex):  #101 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_data_fields(_coconut_case_match_to_0, Vertex, 'Vertex', 1)  #101 (line in Coconut source)
                if _coconut_match_temp_5 is not None:  #101 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_5[0]  #101 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #101 (line in Coconut source)
            if _coconut_case_match_check_0:  #101 (line in Coconut source)
                x = _coconut_match_set_name_x  #101 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #101 (line in Coconut source)
                return _coconut_tail_call_of(v)(x)  #101 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #102 (line in Coconut source)
            if TYPE_CHECKING:  #102 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #102 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, Overlay):  #102 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_data_fields(_coconut_case_match_to_0, Overlay, 'Overlay', 2)  #102 (line in Coconut source)
                if _coconut_match_temp_6 is not None:  #102 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #102 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #102 (line in Coconut source)
                return _coconut_tail_call_of(o)(*results)  #102 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #103 (line in Coconut source)
            if TYPE_CHECKING:  #103 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #103 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, Connect):  #103 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_data_fields(_coconut_case_match_to_0, Connect, 'Connect', 2)  #103 (line in Coconut source)
                if _coconut_match_temp_7 is not None:  #103 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #103 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #103 (line in Coconut source)
                return _coconut_tail_call_of(c)(*results)  #103 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #99 (line in Coconut source)
            if TYPE_CHECKING:  #99 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #99 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_0, Empty) or _coconut.isinstance(_coconut_case_match_to_0, Vertex) or _coconut.isinstance(_coconut_case_match_to_0, Overlay) or _coconut.isinstance(_coconut_case_match_to_0, Connect):  #99 (line in Coconut source)
                    _coconut.match_already_handled()  #99 (line in Coconut source)
                else:  #99 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_0)  #99 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_0)  #99 (line in Coconut source)

        raise _coconut_MatchError('def combine(node: Graph[A], results: R[]) -> R = match node:', _coconut_case_match_to_0)  #99 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(combine, None, lambda: {"Graph": lambda: Graph, "_coconut_typevar_A_1": lambda: _coconut_typevar_A_1, "_coconut": lambda: _coconut, "_coconut_typevar_R_0": lambda: _coconut_typevar_R_0})  #99 (line in Coconut source)


    return _coconut_tail_call_of(foldNodes)(_children, combine, g)  #105 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldg)  #92 (line in Coconut source)


@_coconut_tco  #108 (line in Coconut source)
def buildg(func: _coconut.typing.Callable[[T.Any, _coconut.typing.Callable[[T.Any], T.Any], _coconut.typing.Callable[[T.Any, T.Any], T.Any], _coconut.typing.Callable[[T.Any, T.Any], T.Any]], T.Any]) -> Graph[T.Any]:  #108 (line in Coconut source)
    """
    buildg :: (forall r. r -> (a -> r) -> (r -> r -> r) -> (r -> r -> r) -> r) -> Graph a
    -- the opposite of foldg
    """  #112 (line in Coconut source)
    return _coconut_tail_call_of(func)(Empty(), Vertex, Overlay, Connect)  #113 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(buildg)  #108 (line in Coconut source)


def _joined(op: _coconut.typing.Callable[[Graph[T.Any], Graph[T.Any]], Graph[T.Any]], graphs: _coconut.typing.Iterable[Graph[T.Any]]) -> Graph[T.Any]:  #116 (line in Coconut source)
    """All of these with an operation between them, nested to the right."""  #117 (line in Coconut source)
    *others, last = list(graphs) or [Empty(),]  #118 (line in Coconut source)
    return reduce(lambda below, g: op(g, below), reversed(others), last)  #119 (line in Coconut source)


#: empty :: Graph a
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_joined)  #116 (line in Coconut source)


empty: Graph[T.Any] = Empty()  #123 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #123 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #126 (line in Coconut source)

def vertex(x: _coconut_typevar_A_2) -> Graph[_coconut_typevar_A_2]:  #126 (line in Coconut source)
    """vertex :: a -> Graph a"""  #127 (line in Coconut source)
    return Vertex(x)  #128 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vertex)  #126 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #131 (line in Coconut source)

def edge(x: _coconut_typevar_A_3, y: _coconut_typevar_A_3) -> Graph[_coconut_typevar_A_3]:  #131 (line in Coconut source)
    """edge :: a -> a -> Graph a"""  #132 (line in Coconut source)
    return Connect(Vertex(x), Vertex(y))  #133 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(edge)  #131 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #136 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #136 (line in Coconut source)

def overlay(x: Graph[_coconut_typevar_A_4], y: Graph[_coconut_typevar_B_0]) -> Graph[_coconut.typing.Union[_coconut_typevar_A_4, _coconut_typevar_B_0]]:  #136 (line in Coconut source)
    """overlay :: Graph a -> Graph a -> Graph a -- the vertices and edges of both"""  #137 (line in Coconut source)
    return Overlay(x, y)  # type: ignore  #138 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(overlay)  #136 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #141 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #141 (line in Coconut source)

def connect(x: Graph[_coconut_typevar_A_5], y: Graph[_coconut_typevar_B_1]) -> Graph[_coconut.typing.Union[_coconut_typevar_A_5, _coconut_typevar_B_1]]:  #141 (line in Coconut source)
    """connect :: Graph a -> Graph a -> Graph a -- both, with edges from all of x to all of y"""  #142 (line in Coconut source)
    return Connect(x, y)  # type: ignore  #143 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(connect)  #141 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #146 (line in Coconut source)

@_coconut_tco  #146 (line in Coconut source)
def vertices(xs: _coconut.typing.Iterable[_coconut_typevar_A_6]) -> Graph[_coconut_typevar_A_6]:  #146 (line in Coconut source)
    """vertices :: [a] -> Graph a"""  #147 (line in Coconut source)
    return _coconut_tail_call_of(overlays)(map(Vertex, xs))  #148 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vertices)  #146 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #151 (line in Coconut source)

@_coconut_tco  #151 (line in Coconut source)
def edges(xs: _coconut.typing.Iterable[(_coconut.typing.Tuple[_coconut_typevar_A_7, _coconut_typevar_A_7])]) -> Graph[_coconut_typevar_A_7]:  #151 (line in Coconut source)
    """edges :: [(a, a)] -> Graph a"""  #152 (line in Coconut source)
    return _coconut_tail_call_of(overlays)(starmap(edge, xs))  #153 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(edges)  #151 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #156 (line in Coconut source)

@_coconut_tco  #156 (line in Coconut source)
def overlays(graphs: _coconut.typing.Iterable[Graph[_coconut_typevar_A_8]]) -> Graph[_coconut_typevar_A_8]:  #156 (line in Coconut source)
    """overlays :: [Graph a] -> Graph a"""  #157 (line in Coconut source)
    return _coconut_tail_call_of(_joined)(Overlay, graphs)  #158 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(overlays)  #156 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #161 (line in Coconut source)

@_coconut_tco  #161 (line in Coconut source)
def connects(graphs: _coconut.typing.Iterable[Graph[_coconut_typevar_A_9]]) -> Graph[_coconut_typevar_A_9]:  #161 (line in Coconut source)
    """connects :: [Graph a] -> Graph a"""  #162 (line in Coconut source)
    return _coconut_tail_call_of(_joined)(Connect, graphs)  #163 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(connects)  #161 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #166 (line in Coconut source)

def _leaves(g: Graph[_coconut_typevar_A_10]) -> T.List[_coconut_typevar_A_10]:  #166 (line in Coconut source)
    """The vertices of an expression, from left to right."""  #167 (line in Coconut source)
    return [node.x for node in postorder(_children, g) if (isinstance)(node, Vertex)]  #168 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_leaves)  #166 (line in Coconut source)


def _connections(g: Graph[T.Any]) -> T.List[(_coconut.typing.Tuple[int, int, int])]:  #171 (line in Coconut source)
    """
    Where each Connect in an expression is: the indices of the first leaf in
    each of the graphs that it connects, and of the first one after them.
    """  #175 (line in Coconut source)

    def step(state: T.Any, node: Graph[T.Any]) -> T.Any:  #177 (line in Coconut source)
        end, starts, _ = state  #178 (line in Coconut source)
        if not _children(node):  #179 (line in Coconut source)
            return (end + ((isinstance)(node, Vertex)), (end, starts), None)  #180 (line in Coconut source)
        middle, (start, rest) = starts  #181 (line in Coconut source)
        return (end, (start, rest), (start, middle, end) if (isinstance)(node, Connect) else None)  #182 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(step, None, lambda: {"T": lambda: T, "Graph": lambda: Graph})  #177 (line in Coconut source)


    return [found for _, _, found in scan(step, postorder(_children, g), (0, (), None)) if found is not None]  #184 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_connections)  #171 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #187 (line in Coconut source)

@_coconut_tco  #187 (line in Coconut source)
def toAdjacencyMap(g: Graph[_coconut_typevar_A_11]) -> _AM.AdjacencyMap[_coconut_typevar_A_11]:  #187 (line in Coconut source)
    """toAdjacencyMap :: Ord a => Graph a -> AdjacencyMap a"""  #188 (line in Coconut source)
    leaves = _leaves(g)  #189 (line in Coconut source)
    return _coconut_tail_call_of(_AM.fromAdjacencySets)(_coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in (lambda: map(lambda x: (x, _coconut.frozenset()), leaves), lambda: (  #190 (line in Coconut source)
        (x, targets)  #191 (line in Coconut source)
        for start,  #192 (line in Coconut source)
        middle,  #193 (line in Coconut source)
        end in _connections(g) for targets in [_coconut.frozenset([*_coconut_iter_getitem(leaves, _coconut.slice(middle, end))]),] for x in _coconut.frozenset([*_coconut_iter_getitem(leaves, _coconut.slice(start, middle))]))))))  #194 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toAdjacencyMap)  #187 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #198 (line in Coconut source)

@_coconut_tco  #198 (line in Coconut source)
def fromAdjacencyMap(g: _AM.AdjacencyMap[_coconut_typevar_A_12]) -> Graph[_coconut_typevar_A_12]:  #198 (line in Coconut source)
    """toGraph, for an AdjacencyMap"""  #199 (line in Coconut source)
    return _coconut_tail_call_of(stars)(_AM.adjacencyList(g))  #200 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromAdjacencyMap)  #198 (line in Coconut source)


_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #203 (line in Coconut source)

@_coconut_tco  #203 (line in Coconut source)
def isSubgraphOf(x: Graph[_coconut_typevar_A_13], y: Graph[_coconut_typevar_A_13]) -> bool:  #203 (line in Coconut source)
    """isSubgraphOf :: Ord a => Graph a -> Graph a -> Bool"""  #204 (line in Coconut source)
    return _coconut_tail_call_of(_AM.isSubgraphOf)(toAdjacencyMap(x), toAdjacencyMap(y))  #205 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isSubgraphOf)  #203 (line in Coconut source)


def isSameAs(x: Graph[T.Any], y: Graph[T.Any]) -> bool:  #208 (line in Coconut source)
    """
    (===) :: Eq a => Graph a -> Graph a -> Bool
    -- whether they're the same expression, not only the same graph
    """  #212 (line in Coconut source)
    return _linear(x) == _linear(y)  #213 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isSameAs)  #208 (line in Coconut source)


def _linear(g: Graph[T.Any]) -> T.List[T.Any]:  #216 (line in Coconut source)
    """What an expression is, in postfix notation."""  #217 (line in Coconut source)
    return [(type(node), node.x if (isinstance)(node, Vertex) else ()) for node in postorder(_children, g)]  #218 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_linear)  #216 (line in Coconut source)


@_coconut_tco  #221 (line in Coconut source)
def isEmpty(g: Graph[T.Any]) -> bool:  #221 (line in Coconut source)
    """isEmpty :: Graph a -> Bool"""  #222 (line in Coconut source)
    return _coconut_tail_call_of(foldg)(True, const(False), (_coconut_bool_and), (_coconut_bool_and), g)  #223 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isEmpty)  #221 (line in Coconut source)


@_coconut_tco  #226 (line in Coconut source)
def size(g: Graph[T.Any]) -> int:  #226 (line in Coconut source)
    """size :: Graph a -> Int -- the number of leaves of the expression, counting Emptys"""  #227 (line in Coconut source)
    return _coconut_tail_call_of(foldg)(1, const(1), (_coconut.operator.add), (_coconut.operator.add), g)  #228 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(size)  #226 (line in Coconut source)


@_coconut_tco  #231 (line in Coconut source)
def hasVertex(x: T.Any, g: Graph[T.Any]) -> bool:  #231 (line in Coconut source)
    """hasVertex :: Eq a => a -> Graph a -> Bool"""  #232 (line in Coconut source)
    return _coconut_tail_call_of(foldg)(False, (_coconut_complex_partial(_coconut.operator.eq, {1: x}, 2, ())), (_coconut_bool_or), (_coconut_bool_or), g)  #233 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hasVertex)  #231 (line in Coconut source)


@_coconut_tco  #236 (line in Coconut source)
def hasEdge(x: T.Any, y: T.Any, g: Graph[T.Any]) -> bool:  #236 (line in Coconut source)
    """hasEdge :: Eq a => a -> a -> Graph a -> Bool"""  #237 (line in Coconut source)
    return _coconut_tail_call_of(_AM.hasEdge)(x, y, toAdjacencyMap(induce(((lambda _: _ in (x, y)) if TYPE_CHECKING else _coconut_implicit_lambda(lambda _=None: _ in (x, y))), g)))  #238 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hasEdge)  #236 (line in Coconut source)


def vertexCount(g: Graph[T.Any]) -> int:  #241 (line in Coconut source)
    """vertexCount :: Ord a => Graph a -> Int"""  #242 (line in Coconut source)
    return len(vertexSet(g))  #243 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vertexCount)  #241 (line in Coconut source)


@_coconut_tco  #246 (line in Coconut source)
def edgeCount(g: Graph[T.Any]) -> int:  #246 (line in Coconut source)
    """edgeCount :: Ord a => Graph a -> Int"""  #247 (line in Coconut source)
    return _coconut_tail_call_of(_AM.edgeCount)(toAdjacencyMap(g))  #248 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(edgeCount)  #246 (line in Coconut source)


_coconut_typevar_A_14 = _coconut.typing.TypeVar("_coconut_typevar_A_14", infer_variance=True)  #251 (line in Coconut source)

def vertexList(g: Graph[_coconut_typevar_A_14]) -> T.List[_coconut_typevar_A_14]:  #251 (line in Coconut source)
    """vertexList :: Ord a => Graph a -> [a]"""  #252 (line in Coconut source)
    return sorted(vertexSet(g))  # type: ignore  #253 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vertexList)  #251 (line in Coconut source)


_coconut_typevar_A_15 = _coconut.typing.TypeVar("_coconut_typevar_A_15", infer_variance=True)  #256 (line in Coconut source)

@_coconut_tco  #256 (line in Coconut source)
def edgeList(g: Graph[_coconut_typevar_A_15]) -> T.List[(_coconut.typing.Tuple[_coconut_typevar_A_15, _coconut_typevar_A_15])]:  #256 (line in Coconut source)
    """edgeList :: Ord a => Graph a -> [(a, a)]"""  #257 (line in Coconut source)
    return _coconut_tail_call_of(_AM.edgeList)(toAdjacencyMap(g))  #258 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(edgeList)  #256 (line in Coconut source)


_coconut_typevar_A_16 = _coconut.typing.TypeVar("_coconut_typevar_A_16", infer_variance=True)  #261 (line in Coconut source)

def vertexSet(g: Graph[_coconut_typevar_A_16]) -> T.FrozenSet[_coconut_typevar_A_16]:  #261 (line in Coconut source)
    """vertexSet :: Ord a => Graph a -> Set a"""  #262 (line in Coconut source)
    return _coconut.frozenset([*_leaves(g)])  #263 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vertexSet)  #261 (line in Coconut source)


_coconut_typevar_A_17 = _coconut.typing.TypeVar("_coconut_typevar_A_17", infer_variance=True)  #266 (line in Coconut source)

@_coconut_tco  #266 (line in Coconut source)
def edgeSet(g: Graph[_coconut_typevar_A_17]) -> T.FrozenSet[(_coconut.typing.Tuple[_coconut_typevar_A_17, _coconut_typevar_A_17])]:  #266 (line in Coconut source)
    """edgeSet :: Ord a => Graph a -> Set (a, a)"""  #267 (line in Coconut source)
    return _coconut_tail_call_of(_AM.edgeSet)(toAdjacencyMap(g))  #268 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(edgeSet)  #266 (line in Coconut source)


_coconut_typevar_A_18 = _coconut.typing.TypeVar("_coconut_typevar_A_18", infer_variance=True)  #271 (line in Coconut source)

@_coconut_tco  #271 (line in Coconut source)
def adjacencyList(g: Graph[_coconut_typevar_A_18]) -> T.List[(_coconut.typing.Tuple[_coconut_typevar_A_18, T.List[_coconut_typevar_A_18]])]:  #271 (line in Coconut source)
    """adjacencyList :: Ord a => Graph a -> [(a, [a])]"""  #272 (line in Coconut source)
    return _coconut_tail_call_of(_AM.adjacencyList)(toAdjacencyMap(g))  #273 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(adjacencyList)  #271 (line in Coconut source)


_coconut_typevar_A_19 = _coconut.typing.TypeVar("_coconut_typevar_A_19", infer_variance=True)  #276 (line in Coconut source)

@_coconut_tco  #276 (line in Coconut source)
def path(xs: _coconut.typing.Iterable[_coconut_typevar_A_19]) -> Graph[_coconut_typevar_A_19]:  #276 (line in Coconut source)
    """path :: [a] -> Graph a"""  #277 (line in Coconut source)
    items = list(xs)  #278 (line in Coconut source)
    if len(items) < 2:  #279 (line in Coconut source)
        return _coconut_tail_call_of(vertices)(items)  #279 (line in Coconut source)
    return _coconut_tail_call_of(edges)(zip(items, items[1:]))  #279 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(path)  #276 (line in Coconut source)


_coconut_typevar_A_20 = _coconut.typing.TypeVar("_coconut_typevar_A_20", infer_variance=True)  #282 (line in Coconut source)

@_coconut_tco  #282 (line in Coconut source)
def circuit(xs: _coconut.typing.Iterable[_coconut_typevar_A_20]) -> Graph[_coconut_typevar_A_20]:  #282 (line in Coconut source)
    """circuit :: [a] -> Graph a"""  #283 (line in Coconut source)
    items = list(xs)  #284 (line in Coconut source)
    return _coconut_tail_call_of(path)(items + items[:1])  #285 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(circuit)  #282 (line in Coconut source)


_coconut_typevar_A_21 = _coconut.typing.TypeVar("_coconut_typevar_A_21", infer_variance=True)  #288 (line in Coconut source)

@_coconut_tco  #288 (line in Coconut source)
def clique(xs: _coconut.typing.Iterable[_coconut_typevar_A_21]) -> Graph[_coconut_typevar_A_21]:  #288 (line in Coconut source)
    """clique :: [a] -> Graph a -- with an edge from each vertex to all of those after it"""  #289 (line in Coconut source)
    return _coconut_tail_call_of(connects)(map(Vertex, xs))  #290 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(clique)  #288 (line in Coconut source)


_coconut_typevar_A_22 = _coconut.typing.TypeVar("_coconut_typevar_A_22", infer_variance=True)  #293 (line in Coconut source)

@_coconut_tco  #293 (line in Coconut source)
def biclique(xs: _coconut.typing.Iterable[_coconut_typevar_A_22], ys: _coconut.typing.Iterable[_coconut_typevar_A_22]) -> Graph[_coconut_typevar_A_22]:  #293 (line in Coconut source)
    """biclique :: [a] -> [a] -> Graph a -- with an edge from each of xs to each of ys"""  #294 (line in Coconut source)
    return _coconut_tail_call_of(_connected)(vertices(xs), vertices(ys))  #295 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(biclique)  #293 (line in Coconut source)


_coconut_typevar_A_23 = _coconut.typing.TypeVar("_coconut_typevar_A_23", infer_variance=True)  #298 (line in Coconut source)

def _connected(x: Graph[_coconut_typevar_A_23], y: Graph[_coconut_typevar_A_23]) -> Graph[_coconut_typevar_A_23]:  #298 (line in Coconut source)
    if (isinstance)(x, Empty):  #299 (line in Coconut source)
        return y  #300 (line in Coconut source)
    return x if (isinstance)(y, Empty) else Connect(x, y)  #301 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_connected)  #298 (line in Coconut source)


_coconut_typevar_A_24 = _coconut.typing.TypeVar("_coconut_typevar_A_24", infer_variance=True)  #304 (line in Coconut source)

@_coconut_tco  #304 (line in Coconut source)
def star(x: _coconut_typevar_A_24, ys: _coconut.typing.Iterable[_coconut_typevar_A_24]) -> Graph[_coconut_typevar_A_24]:  #304 (line in Coconut source)
    """star :: a -> [a] -> Graph a -- with an edge from x to each of ys"""  #305 (line in Coconut source)
    return _coconut_tail_call_of(_connected)(Vertex(x), vertices(ys))  #306 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(star)  #304 (line in Coconut source)


_coconut_typevar_A_25 = _coconut.typing.TypeVar("_coconut_typevar_A_25", infer_variance=True)  #309 (line in Coconut source)

@_coconut_tco  #309 (line in Coconut source)
def stars(xs: _coconut.typing.Iterable[(_coconut.typing.Tuple[_coconut_typevar_A_25, _coconut.typing.Iterable[_coconut_typevar_A_25]])]) -> Graph[_coconut_typevar_A_25]:  #309 (line in Coconut source)
    """stars :: [(a, [a])] -> Graph a"""  #310 (line in Coconut source)
    return _coconut_tail_call_of(overlays)(starmap(star, xs))  #311 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(stars)  #309 (line in Coconut source)


_coconut_typevar_A_26 = _coconut.typing.TypeVar("_coconut_typevar_A_26", infer_variance=True)  #314 (line in Coconut source)

@_coconut_tco  #314 (line in Coconut source)
def tree(t: Node[_coconut_typevar_A_26]) -> Graph[_coconut_typevar_A_26]:  #314 (line in Coconut source)
    """tree :: Tree a -> Graph a"""  #315 (line in Coconut source)
    return _coconut_tail_call_of(forest)([t,])  #316 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tree)  #314 (line in Coconut source)


_coconut_typevar_A_27 = _coconut.typing.TypeVar("_coconut_typevar_A_27", infer_variance=True)  #319 (line in Coconut source)

@_coconut_tco  #319 (line in Coconut source)
def forest(trees: _coconut.typing.Iterable[Node[_coconut_typevar_A_27]]) -> Graph[_coconut_typevar_A_27]:  #319 (line in Coconut source)
    """forest :: Forest a -> Graph a"""  #320 (line in Coconut source)
    items = list(trees)  #321 (line in Coconut source)
# (a leaf that's below something is in that one's star)
    alone = [t.rootLabel for t in items if not t.subForest]  #323 (line in Coconut source)
    return _coconut_tail_call_of(overlays)(_coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in (lambda: map(Vertex, alone), lambda: starmap(star, ((x, ys) for x, ys in _AM._tree_edges(items) if ys))))))  #324 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forest)  #319 (line in Coconut source)


_coconut_typevar_A_28 = _coconut.typing.TypeVar("_coconut_typevar_A_28", infer_variance=True)  #327 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #327 (line in Coconut source)

@_coconut_tco  #327 (line in Coconut source)
def mesh(xs: _coconut.typing.Iterable[_coconut_typevar_A_28], ys: _coconut.typing.Iterable[_coconut_typevar_B_2]) -> Graph[(_coconut.typing.Tuple[_coconut_typevar_A_28, _coconut_typevar_B_2])]:  #327 (line in Coconut source)
    """mesh :: [a] -> [b] -> Graph (a, b) -- a grid"""  #328 (line in Coconut source)
    rows, columns = list(xs), list(ys)  #329 (line in Coconut source)
    return _coconut_tail_call_of(stars)(  #330 (line in Coconut source)
        (((x, y), [(x, y_) for y_ in _coconut_iter_getitem(columns, _coconut.slice(j + 1, j + 2))] + [(x_, y) for x_ in _coconut_iter_getitem(rows, _coconut.slice(i + 1, i + 2))])  #331 (line in Coconut source)
        for i, x in enumerate(rows) for j, y in enumerate(columns)))  #332 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mesh)  #327 (line in Coconut source)


_coconut_typevar_A_29 = _coconut.typing.TypeVar("_coconut_typevar_A_29", infer_variance=True)  #336 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #336 (line in Coconut source)

@_coconut_tco  #336 (line in Coconut source)
def torus(xs: _coconut.typing.Iterable[_coconut_typevar_A_29], ys: _coconut.typing.Iterable[_coconut_typevar_B_3]) -> Graph[(_coconut.typing.Tuple[_coconut_typevar_A_29, _coconut_typevar_B_3])]:  #336 (line in Coconut source)
    """torus :: [a] -> [b] -> Graph (a, b) -- a grid whose rows and columns are circuits"""  #337 (line in Coconut source)
    return _coconut_tail_call_of(stars)(  #338 (line in Coconut source)
        (((x, y), [(x, y_), (x_, y)]) for (x, x_), (y, y_) in _product(_pairs(xs), _pairs(ys))))  #339 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(torus)  #336 (line in Coconut source)


_coconut_typevar_A_30 = _coconut.typing.TypeVar("_coconut_typevar_A_30", infer_variance=True)  #343 (line in Coconut source)

@_coconut_tco  #343 (line in Coconut source)
def deBruijn(n: int, alphabet: _coconut.typing.Iterable[_coconut_typevar_A_30]) -> Graph[T.Any]:  #343 (line in Coconut source)
    """
    deBruijn :: Int -> [a] -> Graph [a]
    -- of the words of n letters (as tuples), with an edge from each to those
    --  that it's followed by if the letters go past one by one
    """  #348 (line in Coconut source)
    letters = list(alphabet)  #349 (line in Coconut source)
    if n == 0:  #350 (line in Coconut source)
        return _coconut_tail_call_of(edge)((), ())  #351 (line in Coconut source)
    return _coconut_tail_call_of(edges)(  #352 (line in Coconut source)
        (((first,) + shared, shared + (last,))  #353 (line in Coconut source)
        for shared in _product(letters, repeat=n - 1) for first in letters for last in letters))  #354 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(deBruijn)  #343 (line in Coconut source)


_coconut_typevar_A_31 = _coconut.typing.TypeVar("_coconut_typevar_A_31", infer_variance=True)  #358 (line in Coconut source)

@_coconut_tco  #358 (line in Coconut source)
def removeVertex(x: _coconut_typevar_A_31, g: Graph[_coconut_typevar_A_31]) -> Graph[_coconut_typevar_A_31]:  #358 (line in Coconut source)
    """removeVertex :: Eq a => a -> Graph a -> Graph a"""  #359 (line in Coconut source)
    return _coconut_tail_call_of(induce)((_coconut_complex_partial(_coconut.operator.ne, {1: x}, 2, ())), g)  #360 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(removeVertex)  #358 (line in Coconut source)


_coconut_typevar_A_32 = _coconut.typing.TypeVar("_coconut_typevar_A_32", infer_variance=True)  #363 (line in Coconut source)

@_coconut_tco  #363 (line in Coconut source)
def removeEdge(x: _coconut_typevar_A_32, y: _coconut_typevar_A_32, g: Graph[_coconut_typevar_A_32]) -> Graph[_coconut_typevar_A_32]:  #363 (line in Coconut source)
    """removeEdge :: Eq a => a -> a -> Graph a -> Graph a"""  #364 (line in Coconut source)
    _coconut_case_match_to_1 = context((_coconut_complex_partial(_coconut.operator.eq, {1: x}, 2, ())), g)  #365 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #366 (line in Coconut source)
    if TYPE_CHECKING:  #366 (line in Coconut source)
        _coconut_match_set_name_before = _coconut_sentinel  #366 (line in Coconut source)
        _coconut_match_set_name_after = _coconut_sentinel  #366 (line in Coconut source)
        before = _coconut_sentinel  #366 (line in Coconut source)
        after = _coconut_sentinel  #366 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Just):  #366 (line in Coconut source)
        _coconut_match_temp_8 = _coconut_match_fields(_coconut_case_match_to_1, Just, 'Just', 1)  # type: _coconut_matched_fields  #366 (line in Coconut source)
        if _coconut_match_temp_8 is not None:  #366 (line in Coconut source)
            _coconut_match_temp_9 = _coconut_match_temp_8[0]  #366 (line in Coconut source)
            if _coconut.isinstance(_coconut_match_temp_9, Context):  #366 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_fields(_coconut_match_temp_9, Context, 'Context', 2)  # type: _coconut_matched_fields  #366 (line in Coconut source)
                if _coconut_match_temp_10 is not None:  #366 (line in Coconut source)
                    _coconut_match_set_name_before = _coconut_match_temp_10[0]  #366 (line in Coconut source)
                    _coconut_match_set_name_after = _coconut_match_temp_10[1]  #366 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #366 (line in Coconut source)
    if _coconut_case_match_check_1:  #366 (line in Coconut source)
        before = _coconut_match_set_name_before  #366 (line in Coconut source)
        after = _coconut_match_set_name_after  #366 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #366 (line in Coconut source)
        return _coconut_tail_call_of(overlays)([  #366 (line in Coconut source)
            induce((_coconut_complex_partial(_coconut.operator.ne, {1: x}, 2, ())), g),  #367 (line in Coconut source)
            transpose(star(x, [v for v in before if v != x])),  #368 (line in Coconut source)
            star(x, [v for v in after if v != y])])  #369 (line in Coconut source)
    return g  #371 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(removeEdge)  #363 (line in Coconut source)


_coconut_typevar_A_33 = _coconut.typing.TypeVar("_coconut_typevar_A_33", infer_variance=True)  #374 (line in Coconut source)

@_coconut_tco  #374 (line in Coconut source)
def replaceVertex(x: _coconut_typevar_A_33, y: _coconut_typevar_A_33, g: Graph[_coconut_typevar_A_33]) -> Graph[_coconut_typevar_A_33]:  #374 (line in Coconut source)
    """replaceVertex :: Eq a => a -> a -> Graph a -> Graph a -- x by y"""  #375 (line in Coconut source)
    return _coconut_tail_call_of(mergeVertices)((_coconut_complex_partial(_coconut.operator.eq, {1: x}, 2, ())), y, g)  #376 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(replaceVertex)  #374 (line in Coconut source)


_coconut_typevar_A_34 = _coconut.typing.TypeVar("_coconut_typevar_A_34", infer_variance=True)  #379 (line in Coconut source)

@_coconut_tco  #379 (line in Coconut source)
def mergeVertices(pred: _coconut.typing.Callable[[_coconut_typevar_A_34], bool], y: _coconut_typevar_A_34, g: Graph[_coconut_typevar_A_34]) -> Graph[_coconut_typevar_A_34]:  #379 (line in Coconut source)
    """mergeVertices :: (a -> Bool) -> a -> Graph a -> Graph a -- those that satisfy it into y"""  #380 (line in Coconut source)
    return _coconut_tail_call_of(g.__fmap__)(lambda x: y if pred(x) else x)  #381 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mergeVertices)  #379 (line in Coconut source)


_coconut_typevar_A_35 = _coconut.typing.TypeVar("_coconut_typevar_A_35", infer_variance=True)  #384 (line in Coconut source)

@_coconut_tco  #384 (line in Coconut source)
def splitVertex(x: _coconut_typevar_A_35, ys: _coconut.typing.Iterable[_coconut_typevar_A_35], g: Graph[_coconut_typevar_A_35]) -> Graph[_coconut_typevar_A_35]:  #384 (line in Coconut source)
    """splitVertex :: Eq a => a -> [a] -> Graph a -> Graph a -- into these, each with all of its edges"""  #385 (line in Coconut source)
    parts = vertices(ys)  #386 (line in Coconut source)
    return _coconut_tail_call_of(g.__bind__)(lambda v: parts if v == x else Vertex(v))  #387 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(splitVertex)  #384 (line in Coconut source)


_coconut_typevar_A_36 = _coconut.typing.TypeVar("_coconut_typevar_A_36", infer_variance=True)  #390 (line in Coconut source)

@_coconut_tco  #390 (line in Coconut source)
def transpose(g: Graph[_coconut_typevar_A_36]) -> Graph[_coconut_typevar_A_36]:  #390 (line in Coconut source)
    """transpose :: Graph a -> Graph a -- with every edge the other way"""  #391 (line in Coconut source)
    return _coconut_tail_call_of(foldg)(Empty(), Vertex, Overlay, flip(Connect), g)  #392 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(transpose)  #390 (line in Coconut source)


_coconut_typevar_A_37 = _coconut.typing.TypeVar("_coconut_typevar_A_37", infer_variance=True)  #395 (line in Coconut source)

@_coconut_tco  #395 (line in Coconut source)
def induce(pred: _coconut.typing.Callable[[_coconut_typevar_A_37], bool], g: Graph[_coconut_typevar_A_37]) -> Graph[_coconut_typevar_A_37]:  #395 (line in Coconut source)
    """induce :: (a -> Bool) -> Graph a -> Graph a -- only the vertices that satisfy it"""  #396 (line in Coconut source)
    return _coconut_tail_call_of(foldg)(Empty(), lambda x: Vertex(x) if pred(x) else Empty(), _nonempty_op(Overlay), _nonempty_op(Connect), g)  #397 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(induce)  #395 (line in Coconut source)


def _nonempty_op(op: _coconut.typing.Callable[[T.Any, T.Any], T.Any]) -> (_coconut.typing.Callable[[T.Any, T.Any], T.Any]):  #400 (line in Coconut source)
    """An operation that doesn't keep any Empty in the graph."""  #401 (line in Coconut source)
    return lambda x, y: x if (isinstance)(y, Empty) else y if (isinstance)(x, Empty) else op(x, y)  #402 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_nonempty_op)  #400 (line in Coconut source)


_coconut_typevar_A_38 = _coconut.typing.TypeVar("_coconut_typevar_A_38", infer_variance=True)  #405 (line in Coconut source)

@_coconut_tco  #405 (line in Coconut source)
def induceJust(g: Graph[Maybe[_coconut_typevar_A_38]]) -> Graph[_coconut_typevar_A_38]:  #405 (line in Coconut source)
    """induceJust :: Graph (Maybe a) -> Graph a"""  #406 (line in Coconut source)
    return _coconut_tail_call_of(foldg)(  #407 (line in Coconut source)
        Empty(), lambda x: Vertex(x.x) if (isinstance)(x, Just) else Empty(), _nonempty_op(Overlay), _nonempty_op(Connect), g)  #408 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(induceJust)  #405 (line in Coconut source)


_coconut_typevar_A_39 = _coconut.typing.TypeVar("_coconut_typevar_A_39", infer_variance=True)  #412 (line in Coconut source)

@_coconut_tco  #412 (line in Coconut source)
def simplify(g: Graph[_coconut_typevar_A_39]) -> Graph[_coconut_typevar_A_39]:  #412 (line in Coconut source)
    """
    simplify :: Ord a => Graph a -> Graph a
    -- the same graph as a smaller expression, where one of the operations is of a graph with a part of it
    """  #416 (line in Coconut source)
    return _coconut_tail_call_of(foldg)(Empty(), Vertex, _simple(Overlay), _simple(Connect), g)  #417 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(simplify)  #412 (line in Coconut source)


def _simple(op: _coconut.typing.Callable[[T.Any, T.Any], T.Any]) -> (_coconut.typing.Callable[[T.Any, T.Any], T.Any]):  #420 (line in Coconut source)
    def simpler(x: T.Any, y: T.Any) -> T.Any:  #421 (line in Coconut source)
        both = op(x, y)  #422 (line in Coconut source)
        return x if x == both else y if y == both else both  #423 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(simpler, None, lambda: {"T": lambda: T})  #421 (line in Coconut source)


    return simpler  #425 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_simple)  #420 (line in Coconut source)


_coconut_typevar_A_40 = _coconut.typing.TypeVar("_coconut_typevar_A_40", infer_variance=True)  #428 (line in Coconut source)

@_coconut_tco  #428 (line in Coconut source)
def compose(x: Graph[_coconut_typevar_A_40], y: Graph[_coconut_typevar_A_40]) -> Graph[_coconut_typevar_A_40]:  #428 (line in Coconut source)
    """
    compose :: Ord a => Graph a -> Graph a -> Graph a
    -- an edge from u to w for each from u to v in x and from v to w in y
    """  #432 (line in Coconut source)
    into, out = toAdjacencyMap(transpose(x)), toAdjacencyMap(y)  #433 (line in Coconut source)
    return _coconut_tail_call_of(overlays)((biclique(sorted(us), sorted(ws)) for v in _AM.vertexList(into) for us, ws in [(_AM.postSet(v, into), _AM.postSet(v, out)),] if us and ws))  # type: ignore  #434 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(compose)  #428 (line in Coconut source)


_coconut_typevar_A_41 = _coconut.typing.TypeVar("_coconut_typevar_A_41", infer_variance=True)  #440 (line in Coconut source)
_coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #440 (line in Coconut source)

@_coconut_tco  #440 (line in Coconut source)
def box(x: Graph[_coconut_typevar_A_41], y: Graph[_coconut_typevar_B_4]) -> Graph[(_coconut.typing.Tuple[_coconut_typevar_A_41, _coconut_typevar_B_4])]:  #440 (line in Coconut source)
    """
    box :: Graph a -> Graph b -> Graph (a, b)
    -- their Cartesian product, so a box of two paths is a grid
    """  #444 (line in Coconut source)
    return _coconut_tail_call_of(overlays)([_each(lambda a: y.__fmap__(lambda b: (a, b)), x), _each(lambda b: x.__fmap__(lambda a: (a, b)), y)])  #445 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(box)  #440 (line in Coconut source)


_coconut_typevar_A_42 = _coconut.typing.TypeVar("_coconut_typevar_A_42", infer_variance=True)  #448 (line in Coconut source)

@_coconut_tco  #448 (line in Coconut source)
def _each(func: _coconut.typing.Callable[[_coconut_typevar_A_42], Graph[T.Any]], g: Graph[_coconut_typevar_A_42]) -> Graph[T.Any]:  #448 (line in Coconut source)
    return _coconut_tail_call_of(foldg)(Empty(), func, Overlay, Overlay, g)  #449 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_each)  #448 (line in Coconut source)


def _between(g: Graph[T.Any], ends: (_coconut.typing.Tuple[T.Any, T.Any]), new: int) -> T.List[(_coconut.typing.Tuple[Graph[T.Any], T.Any, T.Any, int])]:  #452 (line in Coconut source)
    """
    Every part of an expression, with a source and a sink that it's between,
    where there's a new number between the two parts of each Connect, so
    there's a way from one leaf to another if there's an edge between them.
    The last number is of the next Connect, for each part.
    """  #458 (line in Coconut source)

    def step(state: T.Any) -> _coconut.typing.Optional[(_coconut.typing.Tuple[T.Any, T.Any])]:  #460 (line in Coconut source)
        stack, i = state  #461 (line in Coconut source)
        if not stack:  #462 (line in Coconut source)
            return None  #463 (line in Coconut source)
        (node, s, t), rest = stack  #464 (line in Coconut source)
        _coconut_case_match_to_2 = node  #465 (line in Coconut source)
        _coconut_case_match_check_2 = False  # type: _coconut.bool  #466 (line in Coconut source)
        if TYPE_CHECKING:  #466 (line in Coconut source)
            _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #466 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #466 (line in Coconut source)
            _coconut_match_set_name_y = _coconut_sentinel  #466 (line in Coconut source)
            x = _coconut_sentinel  #466 (line in Coconut source)
            y = _coconut_sentinel  #466 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, Overlay):  #466 (line in Coconut source)
            _coconut_match_temp_11 = _coconut_match_data_fields(_coconut_case_match_to_2, Overlay, 'Overlay', 2)  #466 (line in Coconut source)
            if _coconut_match_temp_11 is not None:  #466 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_11[0]  #466 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_11[1]  #466 (line in Coconut source)
                _coconut_case_match_check_2 = True  #466 (line in Coconut source)
        if _coconut_case_match_check_2:  #466 (line in Coconut source)
            x = _coconut_match_set_name_x  #466 (line in Coconut source)
            y = _coconut_match_set_name_y  #466 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #466 (line in Coconut source)
            if TYPE_CHECKING:  #466 (line in Coconut source)
                try: assert _coconut.isinstance(node, Overlay)  #466 (line in Coconut source)
                finally: pass  #466 (line in Coconut source)
            return ((node, s, t, i), (((x, s, t), ((y, s, t), rest)), i))  #466 (line in Coconut source)
        if _coconut_case_match_check_2 is False:  #467 (line in Coconut source)
            if TYPE_CHECKING:  #467 (line in Coconut source)
                _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #467 (line in Coconut source)
                try: assert not _coconut.isinstance(node, Overlay)  #467 (line in Coconut source)
                finally: pass  #467 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #467 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #467 (line in Coconut source)
                x = _coconut_sentinel  #467 (line in Coconut source)
                y = _coconut_sentinel  #467 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, Connect):  #467 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_data_fields(_coconut_case_match_to_2, Connect, 'Connect', 2)  #467 (line in Coconut source)
                if _coconut_match_temp_12 is not None:  #467 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_12[0]  #467 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_12[1]  #467 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #467 (line in Coconut source)
            if _coconut_case_match_check_2:  #467 (line in Coconut source)
                x = _coconut_match_set_name_x  #467 (line in Coconut source)
                y = _coconut_match_set_name_y  #467 (line in Coconut source)
            if _coconut_case_match_check_2 is True:  #467 (line in Coconut source)
                if TYPE_CHECKING:  #467 (line in Coconut source)
                    try: assert _coconut.isinstance(node, Connect)  #467 (line in Coconut source)
                    finally: pass  #467 (line in Coconut source)
                return ((node, s, t, i), (((x, s, i), ((y, i, t), rest)), i + 1))  #467 (line in Coconut source)
        if TYPE_CHECKING:  #468 (line in Coconut source)
            try: assert not _coconut.isinstance(node, Connect)  #468 (line in Coconut source)
            finally: pass  #468 (line in Coconut source)
        return ((node, s, t, i), (rest, i))  #468 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(step, None, lambda: {"T": lambda: T, "_coconut": lambda: _coconut})  #460 (line in Coconut source)


    return list(unfold(step, (((g, *ends), ()), new)))  #470 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_between)  #452 (line in Coconut source)


_coconut_typevar_A_43 = _coconut.typing.TypeVar("_coconut_typevar_A_43", infer_variance=True)  #473 (line in Coconut source)

@_coconut_tco  #473 (line in Coconut source)
def sparsify(g: Graph[_coconut_typevar_A_43]) -> Graph[Either[int, _coconut_typevar_A_43]]:  #473 (line in Coconut source)
    """
    sparsify :: Graph a -> Graph (Either Int a)
    -- a graph with about as many edges as the expression has leaves, where
    --  there's a path from Right(x) to Right(y) through Lefts if there's an
    --  edge from x to y in g
    """  #479 (line in Coconut source)
# (the last number isn't known until the others are, so it's None until then)
    parts = _between(g, (0, None), 1)  #481 (line in Coconut source)
    end = parts[-1][3]  #482 (line in Coconut source)
    at = lambda i: Left(end if i is None else i)  #483 (line in Coconut source)
    return _coconut_tail_call_of(overlays)(  #484 (line in Coconut source)
        (clique([at(s), Right(node.x), at(t)]) if (isinstance)(node, Vertex) else path([at(s), at(t)])  #485 (line in Coconut source)
        for node, s, t, _ in parts if not _children(node)))  #486 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sparsify)  #473 (line in Coconut source)


@_coconut_tco  #490 (line in Coconut source)
def sparsifyKL(n: int, g: Graph[int]) -> _KL.Graph:  #490 (line in Coconut source)
    """
    sparsifyKL :: Int -> Graph Int -> KL.Graph
    -- sparsify for a graph of numbers from 1 to n, as one of Data.Graph's,
    --  where the vertices after n are the Lefts
    """  #495 (line in Coconut source)
    parts = _between(g, (n + 1, n + 2), n + 3)  #496 (line in Coconut source)

    def found(node: Graph[int], s: int, t: int, i: int) -> T.List[(_coconut.typing.Tuple[int, int])]:  #498 (line in Coconut source)
        _coconut_case_match_to_3 = node  #498 (line in Coconut source)
        _coconut_case_match_check_3 = False  # type: _coconut.bool  #499 (line in Coconut source)
        if TYPE_CHECKING:  #499 (line in Coconut source)
            _coconut_case_match_to_3_orig = _coconut_case_match_to_3  #499 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #499 (line in Coconut source)
            x = _coconut_sentinel  #499 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_3, Vertex):  #499 (line in Coconut source)
            _coconut_match_temp_13 = _coconut_match_data_fields(_coconut_case_match_to_3, Vertex, 'Vertex', 1)  #499 (line in Coconut source)
            if _coconut_match_temp_13 is not None:  #499 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_13[0]  #499 (line in Coconut source)
                _coconut_case_match_check_3 = True  #499 (line in Coconut source)
        if _coconut_case_match_check_3:  #499 (line in Coconut source)
            x = _coconut_match_set_name_x  #499 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #499 (line in Coconut source)
            return [(s, x), (x, t)]  #499 (line in Coconut source)
        if _coconut_case_match_check_3 is False:  #500 (line in Coconut source)
            if TYPE_CHECKING:  #500 (line in Coconut source)
                _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #500 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_3, Connect):  #500 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_data_fields(_coconut_case_match_to_3, Connect, 'Connect', 2)  #500 (line in Coconut source)
                if _coconut_match_temp_14 is not None:  #500 (line in Coconut source)
                    _coconut_case_match_check_3 = True  #500 (line in Coconut source)
            if _coconut_case_match_check_3 is True:  #500 (line in Coconut source)
                return [(s, i), (i, t)]  #500 (line in Coconut source)
        return []  #501 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(found, None, lambda: {"Graph": lambda: Graph, "int": lambda: int, "T": lambda: T, "_coconut": lambda: _coconut})  #498 (line in Coconut source)


    return _coconut_tail_call_of(_KL.buildG)((1, parts[-1][3] - 1), [(n + 1, n + 2),] + list(flatten(starmap(found, parts))))  #503 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sparsifyKL)  #490 (line in Coconut source)


_coconut_typevar_A_44 = _coconut.typing.TypeVar("_coconut_typevar_A_44", infer_variance=True)  #506 (line in Coconut source)
if TYPE_CHECKING:  #506 (line in Coconut source)
    class _coconut_data_fields_Context(_coconut.typing.Tuple['T.List[_coconut_typevar_A_44]', 'T.List[_coconut_typevar_A_44]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_44]):  #506 (line in Coconut source)
        __match_args__ = ('inputs', 'outputs')  #506 (line in Coconut source)
        def __new__(cls, inputs: 'T.List[_coconut_typevar_A_44]', outputs: 'T.List[_coconut_typevar_A_44]'):  #506 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #506 (line in Coconut source)
        @_coconut.property  #506 (line in Coconut source)
        def inputs(self) -> 'T.List[_coconut_typevar_A_44]':  #506 (line in Coconut source)
            raise _coconut.NotImplementedError()  #506 (line in Coconut source)
        @_coconut.property  #506 (line in Coconut source)
        def outputs(self) -> 'T.List[_coconut_typevar_A_44]':  #506 (line in Coconut source)
            raise _coconut.NotImplementedError()  #506 (line in Coconut source)
else:  #506 (line in Coconut source)
    class _coconut_data_fields_Context(_coconut.typing.NamedTuple("Context", [("inputs", 'T.List[_coconut_typevar_A_44]'), ("outputs", 'T.List[_coconut_typevar_A_44]')]), _coconut.typing.Generic[_coconut_typevar_A_44]):  #506 (line in Coconut source)
        __slots__ = ()  #506 (line in Coconut source)
class Context(_coconut_data_fields_Context[_coconut_typevar_A_44], _coconut.typing.Generic[_coconut_typevar_A_44]):  #506 (line in Coconut source)
    """
    data Context a = Context {inputs :: [a], outputs :: [a]}
    -- the vertices with edges to and from some part of a graph
    """  #510 (line in Coconut source)
    __slots__ = ()  #506 (line in Coconut source)
    _coconut_is_data = True  #506 (line in Coconut source)
    __match_args__ = ('inputs', 'outputs')  #506 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #506 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #506 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #506 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #506 (line in Coconut source)
    def __eq__(self, other):  #506 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #506 (line in Coconut source)
    def __hash__(self):  #506 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #506 (line in Coconut source)
    if not TYPE_CHECKING:  #506 (line in Coconut source)
        inputs: T.List[_coconut_typevar_A_44]  #506 (line in Coconut source)
        outputs: T.List[_coconut_typevar_A_44]  #506 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #506 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #506 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #506 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #506 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #506 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (inputs, outputs,) = _coconut.data_field_getters(2)  #506 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #506 (line in Coconut source)
    __record_syntax__ = True  #511 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('inputs', 'outputs'))  #511 (line in Coconut source)

_coconut_typevar_A_45 = _coconut.typing.TypeVar("_coconut_typevar_A_45", infer_variance=True)  #514 (line in Coconut source)

@_coconut_tco  #514 (line in Coconut source)
def context(pred: _coconut.typing.Callable[[_coconut_typevar_A_45], bool], g: Graph[_coconut_typevar_A_45]) -> Maybe[Context[_coconut_typevar_A_45]]:  #514 (line in Coconut source)
    """
    context :: (a -> Bool) -> Graph a -> Maybe (Context a)
    -- of the vertices that satisfy it, or Nothing if none do
    """  #518 (line in Coconut source)
# (whether it has any of them, what's before them, what's after them, and all of its vertices)
    def connected(x: T.Any, y: T.Any) -> T.Any:  #520 (line in Coconut source)
        return (x[0] or y[0], (x[3] if y[0] else x[1]) + y[1], x[2] + (y[3] if x[0] else y[2]), x[3] + y[3])  #521 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(connected, None, lambda: {"T": lambda: T})  #520 (line in Coconut source)


    ok, before, after, _ = foldg(  #524 (line in Coconut source)
        (False, [], [], []),  #525 (line in Coconut source)
        lambda x: (pred(x), [], [], [x,]),  #526 (line in Coconut source)
        lambda x, y: (x[0] or y[0], x[1] + y[1], x[2] + y[2], x[3] + y[3]),  #527 (line in Coconut source)
        connected,  #528 (line in Coconut source)
        g)  #529 (line in Coconut source)
    if ok:  #531 (line in Coconut source)
        return _coconut_tail_call_of(Just)(Context(before, after))  #531 (line in Coconut source)
    return nothing  #531 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(context)  #514 (line in Coconut source)


__all__ = [  #534 (line in Coconut source)
    "vertex",  #535 (line in Coconut source)
    "edges",  #536 (line in Coconut source)
    "Graph",  #537 (line in Coconut source)
    "foldg",  #538 (line in Coconut source)
    "buildg",  #539 (line in Coconut source)
    "empty",  #540 (line in Coconut source)
    "edge",  #541 (line in Coconut source)
    "overlay",  #542 (line in Coconut source)
    "connect",  #543 (line in Coconut source)
    "vertices",  #544 (line in Coconut source)
    "overlays",  #545 (line in Coconut source)
    "connects",  #546 (line in Coconut source)
    "toAdjacencyMap",  #547 (line in Coconut source)
    "fromAdjacencyMap",  #548 (line in Coconut source)
    "isSubgraphOf",  #549 (line in Coconut source)
    "isSameAs",  #550 (line in Coconut source)
    "isEmpty",  #551 (line in Coconut source)
    "size",  #552 (line in Coconut source)
    "hasVertex",  #553 (line in Coconut source)
    "hasEdge",  #554 (line in Coconut source)
    "vertexCount",  #555 (line in Coconut source)
    "edgeCount",  #556 (line in Coconut source)
    "vertexList",  #557 (line in Coconut source)
    "edgeList",  #558 (line in Coconut source)
    "vertexSet",  #559 (line in Coconut source)
    "edgeSet",  #560 (line in Coconut source)
    "adjacencyList",  #561 (line in Coconut source)
    "path",  #562 (line in Coconut source)
    "circuit",  #563 (line in Coconut source)
    "clique",  #564 (line in Coconut source)
    "biclique",  #565 (line in Coconut source)
    "star",  #566 (line in Coconut source)
    "stars",  #567 (line in Coconut source)
    "tree",  #568 (line in Coconut source)
    "forest",  #569 (line in Coconut source)
    "mesh",  #570 (line in Coconut source)
    "torus",  #571 (line in Coconut source)
    "deBruijn",  #572 (line in Coconut source)
    "removeVertex",  #573 (line in Coconut source)
    "removeEdge",  #574 (line in Coconut source)
    "replaceVertex",  #575 (line in Coconut source)
    "mergeVertices",  #576 (line in Coconut source)
    "splitVertex",  #577 (line in Coconut source)
    "transpose",  #578 (line in Coconut source)
    "induce",  #579 (line in Coconut source)
    "induceJust",  #580 (line in Coconut source)
    "simplify",  #581 (line in Coconut source)
    "compose",  #582 (line in Coconut source)
    "box",  #583 (line in Coconut source)
    "sparsify",  #584 (line in Coconut source)
    "sparsifyKL",  #585 (line in Coconut source)
    "Context",  #586 (line in Coconut source)
    "context",  #587 (line in Coconut source)
    "Empty",  #588 (line in Coconut source)
    "Vertex",  #589 (line in Coconut source)
    "Overlay",  #590 (line in Coconut source)
    "Connect"]  #591 (line in Coconut source)
