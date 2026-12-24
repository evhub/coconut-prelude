#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x2a511011

# Compiled with Coconut version 3.4.0-post_dev44
# This file was compiled from ../../../prelude-source/Algebra/Graph/Undirected.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Algebra.Graph.Undirected (from the algebraic-graphs package): graphs as
expressions, whose edges have no direction.

    edge(1, 2) == edge(2, 1)
    star(1, [2, 3]) * 4 == 4 * star(1, [2, 3])
    complement(path([1, 2, 3])) == edge(1, 3) + vertex(2)

The rest of the functions of graph expressions are Algebra.Graph's, which
take what's in one: g.expression.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev44', '39', True)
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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



if TYPE_CHECKING:  #13 (line in Coconut source)
    import typing as T  #13 (line in Coconut source)
else:  #13 (line in Coconut source)
    try:  #13 (line in Coconut source)
        T = _coconut.typing  #13 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #13 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #13 (line in Coconut source)

from prelude.base.classes import Monadic  #15 (line in Coconut source)
from prelude.base.show import showsPrec  #16 (line in Coconut source)
from prelude.base.types import Maybe  #17 (line in Coconut source)
from prelude.Algebra.Graph.Internal import Algebraic  #18 (line in Coconut source)
from prelude.Algebra.Graph.Internal import ordered  #18 (line in Coconut source)
from prelude.Algebra.Graph.Relation.Symmetric import Relation  #19 (line in Coconut source)
from prelude.Algebra.Graph.Relation.Symmetric import fromSymmetric  #19 (line in Coconut source)
from prelude.Algebra.Graph.Relation.Symmetric import toSymmetric  #19 (line in Coconut source)
from prelude.Algebra.Graph.Relation import Relation as _Directed  #20 (line in Coconut source)
from prelude.Data.Tree import Node  #21 (line in Coconut source)
import prelude.Algebra.Graph as _G  #22 (line in Coconut source)
import prelude.Algebra.Graph.AdjacencyMap as _AM  #23 (line in Coconut source)
import prelude.Algebra.Graph.Relation.Symmetric as _R  #24 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #28 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #60 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #67 (line in Coconut source)
if TYPE_CHECKING:  #28 (line in Coconut source)
    class _coconut_data_fields_Graph(_coconut.typing.Tuple['_G.Graph[_coconut_typevar_A_0]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #28 (line in Coconut source)
        __match_args__ = ('expression',)  #28 (line in Coconut source)
        def __new__(cls, expression: '_G.Graph[_coconut_typevar_A_0]'):  #28 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #28 (line in Coconut source)
        @_coconut.property  #28 (line in Coconut source)
        def expression(self) -> '_G.Graph[_coconut_typevar_A_0]':  #28 (line in Coconut source)
            raise _coconut.NotImplementedError()  #28 (line in Coconut source)
else:  #28 (line in Coconut source)
    class _coconut_data_fields_Graph(_coconut.typing.NamedTuple("Graph", [("expression", '_G.Graph[_coconut_typevar_A_0]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #28 (line in Coconut source)
        __slots__ = ()  #28 (line in Coconut source)
@ordered  #27 (line in Coconut source)
class Graph(_coconut_data_fields_Graph[_coconut_typevar_A_0], Monadic[_coconut_typevar_A_0], Algebraic, _coconut.typing.Generic[_coconut_typevar_A_0]):  #28 (line in Coconut source)
    """
    newtype Graph a = UG (G.Graph a)
    """  #31 (line in Coconut source)
    __slots__ = ()  #28 (line in Coconut source)
    _coconut_is_data = True  #28 (line in Coconut source)
    __match_args__ = ('expression',)  #28 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #28 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #28 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #28 (line in Coconut source)
    if not TYPE_CHECKING:  #28 (line in Coconut source)
        expression: _G.Graph[_coconut_typevar_A_0]  #28 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #28 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #28 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #28 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #28 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #28 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (expression,) = _coconut.data_field_getters(1)  #28 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #28 (line in Coconut source)

    @_coconut_tco  #32 (line in Coconut source)
    def __overlay__(self, other: T.Any) -> T.Any:  #32 (line in Coconut source)
        return _coconut_tail_call_of(Graph)(  #32 (line in Coconut source)
            _G.overlay(self.expression, other.expression))  #33 (line in Coconut source)


    @_coconut_tco  #36 (line in Coconut source)
    def __connect__(self, other: T.Any) -> T.Any:  #36 (line in Coconut source)
        return _coconut_tail_call_of(Graph)(  #36 (line in Coconut source)
            _G.connect(self.expression, other.expression))  #37 (line in Coconut source)


    @staticmethod  #40 (line in Coconut source)
    @_coconut_tco  #41 (line in Coconut source)
    def __vertex__(x: T.Any) -> Graph[T.Any]:  #41 (line in Coconut source)
        return _coconut_tail_call_of(vertex)(x)  #41 (line in Coconut source)


    @staticmethod  #43 (line in Coconut source)
    def __mempty__() -> Graph[T.Any]:  #44 (line in Coconut source)
        return empty  #44 (line in Coconut source)


    @_coconut_tco  #46 (line in Coconut source)
    def __toAdjacencyMap__(self) -> T.Any:  #46 (line in Coconut source)
        return _coconut_tail_call_of(toRelation(self).__toAdjacencyMap__)()  #46 (line in Coconut source)


    def __eq__(self, other: object) -> bool:  #48 (line in Coconut source)
        return ((isinstance)(other, Graph) and toRelation(self) == toRelation(other))  #49 (line in Coconut source)


    def __ne__(self, other: object) -> bool:  #52 (line in Coconut source)
        return not self == other  #52 (line in Coconut source)


    def __hash__(self) -> int:  #54 (line in Coconut source)
        return hash(toRelation(self))  #54 (line in Coconut source)


    @_coconut_tco  #56 (line in Coconut source)
    def __orderKey__(self) -> T.Any:  #56 (line in Coconut source)
        return _coconut_tail_call_of(toRelation(self).__orderKey__)()  #56 (line in Coconut source)


    @_coconut_tco  #58 (line in Coconut source)
    def __showsPrec__(self, d: int) -> (_coconut.typing.Callable[[str], str]):  #58 (line in Coconut source)
        return _coconut_tail_call_of(showsPrec)(d, toRelation(self))  #58 (line in Coconut source)


    @_coconut_tco  #60 (line in Coconut source)
    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_0]) -> Graph[_coconut_typevar_B_0]:  #60 (line in Coconut source)
        return _coconut_tail_call_of(Graph)(  #60 (line in Coconut source)
            self.expression.__fmap__(func))  #61 (line in Coconut source)


    @staticmethod  #64 (line in Coconut source)
    @_coconut_tco  #65 (line in Coconut source)
    def __pure__(x: T.Any) -> Graph[T.Any]:  #65 (line in Coconut source)
        return _coconut_tail_call_of(vertex)(x)  #65 (line in Coconut source)


    @_coconut_tco  #67 (line in Coconut source)
    def __bind__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], Graph[_coconut_typevar_B_1]]) -> Graph[_coconut_typevar_B_1]:  #67 (line in Coconut source)
        return _coconut_tail_call_of(Graph)(  #67 (line in Coconut source)
            self.expression.__bind__(lambda x: func(x).expression))  #68 (line in Coconut source)


    @_coconut_tco  #71 (line in Coconut source)
    def __ap__(self, xs: T.Any) -> Graph[T.Any]:  #71 (line in Coconut source)
        return _coconut_tail_call_of(Graph)(  #71 (line in Coconut source)
            self.expression.__ap__(xs.expression))  #72 (line in Coconut source)


    @staticmethod  #75 (line in Coconut source)
    def __empty__() -> Graph[T.Any]:  #76 (line in Coconut source)
        return empty  #76 (line in Coconut source)


    @_coconut_tco  #78 (line in Coconut source)
    def __alt__(self, other: T.Any) -> T.Any:  #78 (line in Coconut source)
        return _coconut_tail_call_of(self.__overlay__)(other)  #78 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('expression',))  #78 (line in Coconut source)

_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #81 (line in Coconut source)

@_coconut_tco  #82 (line in Coconut source)
def toUndirected(g: _G.Graph[_coconut_typevar_A_1]) -> Graph[_coconut_typevar_A_1]:  #81 (line in Coconut source)
    """toUndirected :: G.Graph a -> Graph a"""  #82 (line in Coconut source)
    return _coconut_tail_call_of(Graph)(g)  #83 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toUndirected)  #81 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #86 (line in Coconut source)

@_coconut_tco  #87 (line in Coconut source)
def fromUndirected(g: Graph[_coconut_typevar_A_2]) -> _G.Graph[_coconut_typevar_A_2]:  #86 (line in Coconut source)
    """fromUndirected :: Ord a => Graph a -> G.Graph a -- with every edge in both directions"""  #87 (line in Coconut source)
    return _coconut_tail_call_of(_G.fromAdjacencyMap)(fromSymmetric(toRelation(g)))  #88 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromUndirected)  #86 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #91 (line in Coconut source)

@_coconut_tco  #92 (line in Coconut source)
def toRelation(g: Graph[_coconut_typevar_A_3]) -> Relation[_coconut_typevar_A_3]:  #91 (line in Coconut source)
    """toRelation :: Ord a => Graph a -> Relation a"""  #92 (line in Coconut source)
    return _coconut_tail_call_of(toSymmetric)(_Directed(_G.toAdjacencyMap(g.expression).adjacencyMap))  #93 (line in Coconut source)


#: empty :: Graph a
if not TYPE_CHECKING: _coconut_lazy_annotate_def(toRelation)  #91 (line in Coconut source)


empty: Graph[T.Any] = Graph(_G.empty)  #97 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #97 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #100 (line in Coconut source)

@_coconut_tco  #101 (line in Coconut source)
def vertex(x: _coconut_typevar_A_4) -> Graph[_coconut_typevar_A_4]:  #100 (line in Coconut source)
    """vertex :: a -> Graph a"""  #101 (line in Coconut source)
    return _coconut_tail_call_of(Graph)(_G.vertex(x))  #102 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vertex)  #100 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #105 (line in Coconut source)

@_coconut_tco  #106 (line in Coconut source)
def edge(x: _coconut_typevar_A_5, y: _coconut_typevar_A_5) -> Graph[_coconut_typevar_A_5]:  #105 (line in Coconut source)
    """edge :: a -> a -> Graph a"""  #106 (line in Coconut source)
    return _coconut_tail_call_of(Graph)(_G.edge(x, y))  #107 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(edge)  #105 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #110 (line in Coconut source)

@_coconut_tco  #111 (line in Coconut source)
def vertices(xs: _coconut.typing.Iterable[_coconut_typevar_A_6]) -> Graph[_coconut_typevar_A_6]:  #110 (line in Coconut source)
    """vertices :: [a] -> Graph a"""  #111 (line in Coconut source)
    return _coconut_tail_call_of(Graph)(_G.vertices(xs))  #112 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vertices)  #110 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #115 (line in Coconut source)

@_coconut_tco  #116 (line in Coconut source)
def edges(xs: _coconut.typing.Iterable[(_coconut.typing.Tuple[_coconut_typevar_A_7, _coconut_typevar_A_7])]) -> Graph[_coconut_typevar_A_7]:  #115 (line in Coconut source)
    """edges :: [(a, a)] -> Graph a"""  #116 (line in Coconut source)
    return _coconut_tail_call_of(Graph)(_G.edges(xs))  #117 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(edges)  #115 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #120 (line in Coconut source)

@_coconut_tco  #121 (line in Coconut source)
def overlays(graphs: _coconut.typing.Iterable[Graph[_coconut_typevar_A_8]]) -> Graph[_coconut_typevar_A_8]:  #120 (line in Coconut source)
    """overlays :: [Graph a] -> Graph a"""  #121 (line in Coconut source)
    return _coconut_tail_call_of(Graph)(_G.overlays((g.expression for g in graphs)))  #122 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(overlays)  #120 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #125 (line in Coconut source)

@_coconut_tco  #126 (line in Coconut source)
def connects(graphs: _coconut.typing.Iterable[Graph[_coconut_typevar_A_9]]) -> Graph[_coconut_typevar_A_9]:  #125 (line in Coconut source)
    """connects :: [Graph a] -> Graph a"""  #126 (line in Coconut source)
    return _coconut_tail_call_of(Graph)(_G.connects((g.expression for g in graphs)))  #127 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(connects)  #125 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #130 (line in Coconut source)

@_coconut_tco  #131 (line in Coconut source)
def path(xs: _coconut.typing.Iterable[_coconut_typevar_A_10]) -> Graph[_coconut_typevar_A_10]:  #130 (line in Coconut source)
    """path :: [a] -> Graph a"""  #131 (line in Coconut source)
    return _coconut_tail_call_of(Graph)(_G.path(xs))  #132 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(path)  #130 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #135 (line in Coconut source)

@_coconut_tco  #136 (line in Coconut source)
def circuit(xs: _coconut.typing.Iterable[_coconut_typevar_A_11]) -> Graph[_coconut_typevar_A_11]:  #135 (line in Coconut source)
    """circuit :: [a] -> Graph a"""  #136 (line in Coconut source)
    return _coconut_tail_call_of(Graph)(_G.circuit(xs))  #137 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(circuit)  #135 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #140 (line in Coconut source)

@_coconut_tco  #141 (line in Coconut source)
def clique(xs: _coconut.typing.Iterable[_coconut_typevar_A_12]) -> Graph[_coconut_typevar_A_12]:  #140 (line in Coconut source)
    """clique :: [a] -> Graph a"""  #141 (line in Coconut source)
    return _coconut_tail_call_of(Graph)(_G.clique(xs))  #142 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(clique)  #140 (line in Coconut source)


_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #145 (line in Coconut source)

@_coconut_tco  #146 (line in Coconut source)
def biclique(xs: _coconut.typing.Iterable[_coconut_typevar_A_13], ys: _coconut.typing.Iterable[_coconut_typevar_A_13]) -> Graph[_coconut_typevar_A_13]:  #145 (line in Coconut source)
    """biclique :: [a] -> [a] -> Graph a"""  #146 (line in Coconut source)
    return _coconut_tail_call_of(Graph)(_G.biclique(xs, ys))  #147 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(biclique)  #145 (line in Coconut source)


_coconut_typevar_A_14 = _coconut.typing.TypeVar("_coconut_typevar_A_14", infer_variance=True)  #150 (line in Coconut source)

@_coconut_tco  #151 (line in Coconut source)
def star(x: _coconut_typevar_A_14, ys: _coconut.typing.Iterable[_coconut_typevar_A_14]) -> Graph[_coconut_typevar_A_14]:  #150 (line in Coconut source)
    """star :: a -> [a] -> Graph a"""  #151 (line in Coconut source)
    return _coconut_tail_call_of(Graph)(_G.star(x, ys))  #152 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(star)  #150 (line in Coconut source)


_coconut_typevar_A_15 = _coconut.typing.TypeVar("_coconut_typevar_A_15", infer_variance=True)  #155 (line in Coconut source)

@_coconut_tco  #156 (line in Coconut source)
def stars(xs: _coconut.typing.Iterable[(_coconut.typing.Tuple[_coconut_typevar_A_15, _coconut.typing.Iterable[_coconut_typevar_A_15]])]) -> Graph[_coconut_typevar_A_15]:  #155 (line in Coconut source)
    """stars :: [(a, [a])] -> Graph a"""  #156 (line in Coconut source)
    return _coconut_tail_call_of(Graph)(_G.stars(xs))  #157 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(stars)  #155 (line in Coconut source)


_coconut_typevar_A_16 = _coconut.typing.TypeVar("_coconut_typevar_A_16", infer_variance=True)  #160 (line in Coconut source)

@_coconut_tco  #161 (line in Coconut source)
def tree(t: Node[_coconut_typevar_A_16]) -> Graph[_coconut_typevar_A_16]:  #160 (line in Coconut source)
    """tree :: Tree a -> Graph a"""  #161 (line in Coconut source)
    return _coconut_tail_call_of(Graph)(_G.tree(t))  #162 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tree)  #160 (line in Coconut source)


_coconut_typevar_A_17 = _coconut.typing.TypeVar("_coconut_typevar_A_17", infer_variance=True)  #165 (line in Coconut source)

@_coconut_tco  #166 (line in Coconut source)
def forest(trees: _coconut.typing.Iterable[Node[_coconut_typevar_A_17]]) -> Graph[_coconut_typevar_A_17]:  #165 (line in Coconut source)
    """forest :: Forest a -> Graph a"""  #166 (line in Coconut source)
    return _coconut_tail_call_of(Graph)(_G.forest(trees))  #167 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forest)  #165 (line in Coconut source)


_coconut_typevar_A_18 = _coconut.typing.TypeVar("_coconut_typevar_A_18", infer_variance=True)  #170 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #170 (line in Coconut source)

@_coconut_tco  #171 (line in Coconut source)
def overlay(x: Graph[_coconut_typevar_A_18], y: Graph[_coconut_typevar_B_2]) -> Graph[_coconut.typing.Union[_coconut_typevar_A_18, _coconut_typevar_B_2]]:  #170 (line in Coconut source)
    """overlay :: Graph a -> Graph a -> Graph a"""  #171 (line in Coconut source)
    return _coconut_tail_call_of(x.__overlay__)(y)  #172 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(overlay)  #170 (line in Coconut source)


_coconut_typevar_A_19 = _coconut.typing.TypeVar("_coconut_typevar_A_19", infer_variance=True)  #175 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #175 (line in Coconut source)

@_coconut_tco  #176 (line in Coconut source)
def connect(x: Graph[_coconut_typevar_A_19], y: Graph[_coconut_typevar_B_3]) -> Graph[_coconut.typing.Union[_coconut_typevar_A_19, _coconut_typevar_B_3]]:  #175 (line in Coconut source)
    """connect :: Graph a -> Graph a -> Graph a"""  #176 (line in Coconut source)
    return _coconut_tail_call_of(x.__connect__)(y)  #177 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(connect)  #175 (line in Coconut source)


_coconut_typevar_A_20 = _coconut.typing.TypeVar("_coconut_typevar_A_20", infer_variance=True)  #180 (line in Coconut source)
_coconut_typevar_R_0 = _coconut.typing.TypeVar("_coconut_typevar_R_0", infer_variance=True)  #180 (line in Coconut source)

@_coconut_tco  #184 (line in Coconut source)
def foldg(e: _coconut_typevar_R_0, v: _coconut.typing.Callable[[_coconut_typevar_A_20], _coconut_typevar_R_0], o: _coconut.typing.Callable[[_coconut_typevar_R_0, _coconut_typevar_R_0], _coconut_typevar_R_0], c: _coconut.typing.Callable[[_coconut_typevar_R_0, _coconut_typevar_R_0], _coconut_typevar_R_0], g: Graph[_coconut_typevar_A_20]) -> _coconut_typevar_R_0:  #180 (line in Coconut source)
    """
    foldg :: b -> (a -> b) -> (b -> b -> b) -> (b -> b -> b) -> Graph a -> b
    -- (for equal graphs to give equal results, c has to be commutative)
    """  #184 (line in Coconut source)
    return _coconut_tail_call_of(_G.foldg)(e, v, o, c, g.expression)  #185 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldg)  #180 (line in Coconut source)


_coconut_typevar_A_21 = _coconut.typing.TypeVar("_coconut_typevar_A_21", infer_variance=True)  #188 (line in Coconut source)

@_coconut_tco  #189 (line in Coconut source)
def isSubgraphOf(x: Graph[_coconut_typevar_A_21], y: Graph[_coconut_typevar_A_21]) -> bool:  #188 (line in Coconut source)
    """isSubgraphOf :: Ord a => Graph a -> Graph a -> Bool"""  #189 (line in Coconut source)
    return _coconut_tail_call_of(_AM.isSubgraphOf)(toRelation(x), toRelation(y))  #190 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isSubgraphOf)  #188 (line in Coconut source)


@_coconut_tco  #193 (line in Coconut source)
def isEmpty(g: Graph[T.Any]) -> bool:  #193 (line in Coconut source)
    """isEmpty :: Graph a -> Bool"""  #194 (line in Coconut source)
    return _coconut_tail_call_of(_G.isEmpty)(g.expression)  #195 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isEmpty)  #193 (line in Coconut source)


@_coconut_tco  #198 (line in Coconut source)
def size(g: Graph[T.Any]) -> int:  #198 (line in Coconut source)
    """size :: Graph a -> Int"""  #199 (line in Coconut source)
    return _coconut_tail_call_of(_G.size)(g.expression)  #200 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(size)  #198 (line in Coconut source)


@_coconut_tco  #203 (line in Coconut source)
def hasVertex(x: T.Any, g: Graph[T.Any]) -> bool:  #203 (line in Coconut source)
    """hasVertex :: Eq a => a -> Graph a -> Bool"""  #204 (line in Coconut source)
    return _coconut_tail_call_of(_G.hasVertex)(x, g.expression)  #205 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hasVertex)  #203 (line in Coconut source)


@_coconut_tco  #208 (line in Coconut source)
def hasEdge(x: T.Any, y: T.Any, g: Graph[T.Any]) -> bool:  #208 (line in Coconut source)
    """hasEdge :: Eq a => a -> a -> Graph a -> Bool"""  #209 (line in Coconut source)
    if TYPE_CHECKING:  #210 (line in Coconut source)
        return _G.hasEdge(x, y, g.expression) or _G.hasEdge(y, x, g.expression)  #210 (line in Coconut source)
    else:  #210 (line in Coconut source)
        _coconut_tail_operand_0 = _G.hasEdge(x, y, g.expression)  #210 (line in Coconut source)
        if _coconut_tail_operand_0:  #210 (line in Coconut source)
            return _coconut_tail_operand_0  #210 (line in Coconut source)
        return _coconut_tail_call_of(_G.hasEdge)(y, x, g.expression)  #210 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(hasEdge)  #208 (line in Coconut source)


@_coconut_tco  #213 (line in Coconut source)
def vertexCount(g: Graph[T.Any]) -> int:  #213 (line in Coconut source)
    """vertexCount :: Ord a => Graph a -> Int"""  #214 (line in Coconut source)
    return _coconut_tail_call_of(_G.vertexCount)(g.expression)  #215 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vertexCount)  #213 (line in Coconut source)


@_coconut_tco  #218 (line in Coconut source)
def edgeCount(g: Graph[T.Any]) -> int:  #218 (line in Coconut source)
    """edgeCount :: Ord a => Graph a -> Int"""  #219 (line in Coconut source)
    return _coconut_tail_call_of(_R.edgeCount)(toRelation(g))  #220 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(edgeCount)  #218 (line in Coconut source)


_coconut_typevar_A_22 = _coconut.typing.TypeVar("_coconut_typevar_A_22", infer_variance=True)  #223 (line in Coconut source)

@_coconut_tco  #224 (line in Coconut source)
def vertexList(g: Graph[_coconut_typevar_A_22]) -> T.List[_coconut_typevar_A_22]:  #223 (line in Coconut source)
    """vertexList :: Ord a => Graph a -> [a]"""  #224 (line in Coconut source)
    return _coconut_tail_call_of(_G.vertexList)(g.expression)  #225 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vertexList)  #223 (line in Coconut source)


_coconut_typevar_A_23 = _coconut.typing.TypeVar("_coconut_typevar_A_23", infer_variance=True)  #228 (line in Coconut source)

@_coconut_tco  #229 (line in Coconut source)
def edgeList(g: Graph[_coconut_typevar_A_23]) -> T.List[(_coconut.typing.Tuple[_coconut_typevar_A_23, _coconut_typevar_A_23])]:  #228 (line in Coconut source)
    """edgeList :: Ord a => Graph a -> [(a, a)] -- each with the lesser vertex first"""  #229 (line in Coconut source)
    return _coconut_tail_call_of(_R.edgeList)(toRelation(g))  #230 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(edgeList)  #228 (line in Coconut source)


_coconut_typevar_A_24 = _coconut.typing.TypeVar("_coconut_typevar_A_24", infer_variance=True)  #233 (line in Coconut source)

@_coconut_tco  #234 (line in Coconut source)
def vertexSet(g: Graph[_coconut_typevar_A_24]) -> T.FrozenSet[_coconut_typevar_A_24]:  #233 (line in Coconut source)
    """vertexSet :: Ord a => Graph a -> Set a"""  #234 (line in Coconut source)
    return _coconut_tail_call_of(_G.vertexSet)(g.expression)  #235 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vertexSet)  #233 (line in Coconut source)


_coconut_typevar_A_25 = _coconut.typing.TypeVar("_coconut_typevar_A_25", infer_variance=True)  #238 (line in Coconut source)

@_coconut_tco  #239 (line in Coconut source)
def edgeSet(g: Graph[_coconut_typevar_A_25]) -> T.FrozenSet[(_coconut.typing.Tuple[_coconut_typevar_A_25, _coconut_typevar_A_25])]:  #238 (line in Coconut source)
    """edgeSet :: Ord a => Graph a -> Set (a, a)"""  #239 (line in Coconut source)
    return _coconut_tail_call_of(_R.edgeSet)(toRelation(g))  #240 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(edgeSet)  #238 (line in Coconut source)


_coconut_typevar_A_26 = _coconut.typing.TypeVar("_coconut_typevar_A_26", infer_variance=True)  #243 (line in Coconut source)

@_coconut_tco  #244 (line in Coconut source)
def adjacencyList(g: Graph[_coconut_typevar_A_26]) -> T.List[(_coconut.typing.Tuple[_coconut_typevar_A_26, T.List[_coconut_typevar_A_26]])]:  #243 (line in Coconut source)
    """adjacencyList :: Ord a => Graph a -> [(a, [a])]"""  #244 (line in Coconut source)
    return _coconut_tail_call_of(_AM.adjacencyList)(toRelation(g))  #245 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(adjacencyList)  #243 (line in Coconut source)


_coconut_typevar_A_27 = _coconut.typing.TypeVar("_coconut_typevar_A_27", infer_variance=True)  #248 (line in Coconut source)

@_coconut_tco  #249 (line in Coconut source)
def neighbours(x: _coconut_typevar_A_27, g: Graph[_coconut_typevar_A_27]) -> T.FrozenSet[_coconut_typevar_A_27]:  #248 (line in Coconut source)
    """neighbours :: Ord a => a -> Graph a -> Set a"""  #249 (line in Coconut source)
    return _coconut_tail_call_of(_R.neighbours)(x, toRelation(g))  #250 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(neighbours)  #248 (line in Coconut source)


_coconut_typevar_A_28 = _coconut.typing.TypeVar("_coconut_typevar_A_28", infer_variance=True)  #253 (line in Coconut source)

@_coconut_tco  #254 (line in Coconut source)
def removeVertex(x: _coconut_typevar_A_28, g: Graph[_coconut_typevar_A_28]) -> Graph[_coconut_typevar_A_28]:  #253 (line in Coconut source)
    """removeVertex :: Eq a => a -> Graph a -> Graph a"""  #254 (line in Coconut source)
    return _coconut_tail_call_of(Graph)(_G.removeVertex(x, g.expression))  #255 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(removeVertex)  #253 (line in Coconut source)


_coconut_typevar_A_29 = _coconut.typing.TypeVar("_coconut_typevar_A_29", infer_variance=True)  #258 (line in Coconut source)

@_coconut_tco  #259 (line in Coconut source)
def removeEdge(x: _coconut_typevar_A_29, y: _coconut_typevar_A_29, g: Graph[_coconut_typevar_A_29]) -> Graph[_coconut_typevar_A_29]:  #258 (line in Coconut source)
    """removeEdge :: Eq a => a -> a -> Graph a -> Graph a"""  #259 (line in Coconut source)
    return _coconut_tail_call_of(Graph)(_G.removeEdge(x, y, _G.removeEdge(y, x, g.expression)))  #260 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(removeEdge)  #258 (line in Coconut source)


_coconut_typevar_A_30 = _coconut.typing.TypeVar("_coconut_typevar_A_30", infer_variance=True)  #263 (line in Coconut source)

@_coconut_tco  #264 (line in Coconut source)
def replaceVertex(x: _coconut_typevar_A_30, y: _coconut_typevar_A_30, g: Graph[_coconut_typevar_A_30]) -> Graph[_coconut_typevar_A_30]:  #263 (line in Coconut source)
    """replaceVertex :: Eq a => a -> a -> Graph a -> Graph a"""  #264 (line in Coconut source)
    return _coconut_tail_call_of(Graph)(_G.replaceVertex(x, y, g.expression))  #265 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(replaceVertex)  #263 (line in Coconut source)


_coconut_typevar_A_31 = _coconut.typing.TypeVar("_coconut_typevar_A_31", infer_variance=True)  #268 (line in Coconut source)

@_coconut_tco  #269 (line in Coconut source)
def mergeVertices(pred: _coconut.typing.Callable[[_coconut_typevar_A_31], bool], y: _coconut_typevar_A_31, g: Graph[_coconut_typevar_A_31]) -> Graph[_coconut_typevar_A_31]:  #268 (line in Coconut source)
    """mergeVertices :: (a -> Bool) -> a -> Graph a -> Graph a"""  #269 (line in Coconut source)
    return _coconut_tail_call_of(Graph)(_G.mergeVertices(pred, y, g.expression))  #270 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mergeVertices)  #268 (line in Coconut source)


_coconut_typevar_A_32 = _coconut.typing.TypeVar("_coconut_typevar_A_32", infer_variance=True)  #273 (line in Coconut source)

@_coconut_tco  #274 (line in Coconut source)
def induce(pred: _coconut.typing.Callable[[_coconut_typevar_A_32], bool], g: Graph[_coconut_typevar_A_32]) -> Graph[_coconut_typevar_A_32]:  #273 (line in Coconut source)
    """induce :: (a -> Bool) -> Graph a -> Graph a"""  #274 (line in Coconut source)
    return _coconut_tail_call_of(Graph)(_G.induce(pred, g.expression))  #275 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(induce)  #273 (line in Coconut source)


_coconut_typevar_A_33 = _coconut.typing.TypeVar("_coconut_typevar_A_33", infer_variance=True)  #278 (line in Coconut source)

@_coconut_tco  #279 (line in Coconut source)
def induceJust(g: Graph[Maybe[_coconut_typevar_A_33]]) -> Graph[_coconut_typevar_A_33]:  #278 (line in Coconut source)
    """induceJust :: Graph (Maybe a) -> Graph a"""  #279 (line in Coconut source)
    return _coconut_tail_call_of(Graph)(_G.induceJust(g.expression))  #280 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(induceJust)  #278 (line in Coconut source)


_coconut_typevar_A_34 = _coconut.typing.TypeVar("_coconut_typevar_A_34", infer_variance=True)  #283 (line in Coconut source)

@_coconut_tco  #287 (line in Coconut source)
def complement(g: Graph[_coconut_typevar_A_34]) -> Graph[_coconut_typevar_A_34]:  #283 (line in Coconut source)
    """
    complement :: Ord a => Graph a -> Graph a
    -- with an edge between two vertices if there isn't one here, and the same loops
    """  #287 (line in Coconut source)
# (what's in only one of these: loops, and the edges that aren't there)
    before = edgeSet(g)  #289 (line in Coconut source)
    xs = vertexList(g)  #290 (line in Coconut source)
    every = _coconut.frozenset([*((x, y) for i, x in enumerate(xs) for y in _coconut_iter_getitem(xs, _coconut.slice(i + 1, None)))])  #291 (line in Coconut source)
    return _coconut_tail_call_of(Graph)(_G.overlay(_G.vertices(xs), _G.edges(sorted(before ^ every))))  #292 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(complement)  #283 (line in Coconut source)


__all__ = [  #295 (line in Coconut source)
    "Graph",  #296 (line in Coconut source)
    "toUndirected",  #297 (line in Coconut source)
    "fromUndirected",  #298 (line in Coconut source)
    "toRelation",  #299 (line in Coconut source)
    "empty",  #300 (line in Coconut source)
    "vertex",  #301 (line in Coconut source)
    "edge",  #302 (line in Coconut source)
    "vertices",  #303 (line in Coconut source)
    "edges",  #304 (line in Coconut source)
    "overlays",  #305 (line in Coconut source)
    "connects",  #306 (line in Coconut source)
    "path",  #307 (line in Coconut source)
    "circuit",  #308 (line in Coconut source)
    "clique",  #309 (line in Coconut source)
    "biclique",  #310 (line in Coconut source)
    "star",  #311 (line in Coconut source)
    "stars",  #312 (line in Coconut source)
    "tree",  #313 (line in Coconut source)
    "forest",  #314 (line in Coconut source)
    "overlay",  #315 (line in Coconut source)
    "connect",  #316 (line in Coconut source)
    "foldg",  #317 (line in Coconut source)
    "isSubgraphOf",  #318 (line in Coconut source)
    "isEmpty",  #319 (line in Coconut source)
    "size",  #320 (line in Coconut source)
    "hasVertex",  #321 (line in Coconut source)
    "hasEdge",  #322 (line in Coconut source)
    "vertexCount",  #323 (line in Coconut source)
    "edgeCount",  #324 (line in Coconut source)
    "vertexList",  #325 (line in Coconut source)
    "edgeList",  #326 (line in Coconut source)
    "vertexSet",  #327 (line in Coconut source)
    "edgeSet",  #328 (line in Coconut source)
    "adjacencyList",  #329 (line in Coconut source)
    "neighbours",  #330 (line in Coconut source)
    "removeVertex",  #331 (line in Coconut source)
    "removeEdge",  #332 (line in Coconut source)
    "replaceVertex",  #333 (line in Coconut source)
    "mergeVertices",  #334 (line in Coconut source)
    "induce",  #335 (line in Coconut source)
    "induceJust",  #336 (line in Coconut source)
    "complement"]  #337 (line in Coconut source)
