#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x76f5294b

# Compiled with Coconut version 3.4.0-post_dev141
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
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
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



if TYPE_CHECKING:  #13 (line in Coconut source)
    import typing as T  #13 (line in Coconut source)
else:  #13 (line in Coconut source)
    try:  #13 (line in Coconut source)
        T = _coconut.typing  #13 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #13 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #13 (line in Coconut source)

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
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #61 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #68 (line in Coconut source)
if TYPE_CHECKING:  #28 (line in Coconut source)
    class _coconut_data_fields_Graph(_coconut.typing.Tuple['_G.Graph[_coconut_typevar_A_0]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #28 (line in Coconut source)
        __match_args__ = ('expression',)  #28 (line in Coconut source)
        def __new__(cls, expression: '_G.Graph[_coconut_typevar_A_0]'):  #28 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #28 (line in Coconut source)
        @_coconut.property  #28 (line in Coconut source)
        def expression(self) -> '_G.Graph[_coconut_typevar_A_0]':  #28 (line in Coconut source)
            raise _coconut.NotImplementedError()  #28 (line in Coconut source)
else:  #28 (line in Coconut source)
    class _coconut_data_fields_Graph(_coconut.NamedTuple("Graph", [("expression", '_G.Graph[_coconut_typevar_A_0]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #28 (line in Coconut source)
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
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #28 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (expression,) = _coconut.data_field_getters(1)  #28 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #28 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #28 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #28 (line in Coconut source)
        __iter_getitem__ = None  #28 (line in Coconut source)

    @_coconut_tco  #33 (line in Coconut source)
    def __overlay__(self, other: T.Any) -> T.Any:  #33 (line in Coconut source)
        return _coconut_tail_call_of(Graph)(  #33 (line in Coconut source)
            _G.overlay(self.expression, other.expression))  #34 (line in Coconut source)


    @_coconut_tco  #37 (line in Coconut source)
    def __connect__(self, other: T.Any) -> T.Any:  #37 (line in Coconut source)
        return _coconut_tail_call_of(Graph)(  #37 (line in Coconut source)
            _G.connect(self.expression, other.expression))  #38 (line in Coconut source)


    @staticmethod  #41 (line in Coconut source)
    @_coconut_tco  #42 (line in Coconut source)
    def __vertex__(x: T.Any) -> Graph[T.Any]:  #42 (line in Coconut source)
        return _coconut_tail_call_of(vertex)(x)  #42 (line in Coconut source)


    @staticmethod  #44 (line in Coconut source)
    def __mempty__() -> Graph[T.Any]:  #45 (line in Coconut source)
        return empty  #45 (line in Coconut source)


    @_coconut_tco  #47 (line in Coconut source)
    def __toAdjacencyMap__(self) -> T.Any:  #47 (line in Coconut source)
        return _coconut_tail_call_of(toRelation(self).__toAdjacencyMap__)()  #47 (line in Coconut source)


    def __eq__(self, other: object) -> bool:  #49 (line in Coconut source)
        return ((isinstance)(other, Graph) and toRelation(self) == toRelation(other))  #50 (line in Coconut source)


    def __ne__(self, other: object) -> bool:  #53 (line in Coconut source)
        return not self == other  #53 (line in Coconut source)


    def __hash__(self) -> int:  #55 (line in Coconut source)
        return hash(toRelation(self))  #55 (line in Coconut source)


    @_coconut_tco  #57 (line in Coconut source)
    def __orderKey__(self) -> T.Any:  #57 (line in Coconut source)
        return _coconut_tail_call_of(toRelation(self).__orderKey__)()  #57 (line in Coconut source)


    @_coconut_tco  #59 (line in Coconut source)
    def __showsPrec__(self, d: int) -> (_coconut.typing.Callable[[str], str]):  #59 (line in Coconut source)
        return _coconut_tail_call_of(showsPrec)(d, toRelation(self))  #59 (line in Coconut source)


    @_coconut_tco  #61 (line in Coconut source)
    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_0]) -> Graph[_coconut_typevar_B_0]:  #61 (line in Coconut source)
        return _coconut_tail_call_of(Graph)(  #61 (line in Coconut source)
            self.expression.__fmap__(func))  #62 (line in Coconut source)


    @staticmethod  #65 (line in Coconut source)
    @_coconut_tco  #66 (line in Coconut source)
    def __pure__(x: T.Any) -> Graph[T.Any]:  #66 (line in Coconut source)
        return _coconut_tail_call_of(vertex)(x)  #66 (line in Coconut source)


    @_coconut_tco  #68 (line in Coconut source)
    def __bind__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], Graph[_coconut_typevar_B_1]]) -> Graph[_coconut_typevar_B_1]:  #68 (line in Coconut source)
        return _coconut_tail_call_of(Graph)(  #68 (line in Coconut source)
            self.expression.__bind__(lambda x: func(x).expression))  #69 (line in Coconut source)


    @_coconut_tco  #72 (line in Coconut source)
    def __ap__(self, xs: T.Any) -> Graph[T.Any]:  #72 (line in Coconut source)
        return _coconut_tail_call_of(Graph)(  #72 (line in Coconut source)
            self.expression.__ap__(xs.expression))  #73 (line in Coconut source)


    @staticmethod  #76 (line in Coconut source)
    def __empty__() -> Graph[T.Any]:  #77 (line in Coconut source)
        return empty  #77 (line in Coconut source)


    @_coconut_tco  #79 (line in Coconut source)
    def __alt__(self, other: T.Any) -> T.Any:  #79 (line in Coconut source)
        return _coconut_tail_call_of(self.__overlay__)(other)  #79 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('expression',))  #79 (line in Coconut source)

_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #82 (line in Coconut source)

@_coconut_tco  #83 (line in Coconut source)
def toUndirected(g: _G.Graph[_coconut_typevar_A_1]) -> Graph[_coconut_typevar_A_1]:  #82 (line in Coconut source)
    """toUndirected :: G.Graph a -> Graph a"""  #83 (line in Coconut source)
    return _coconut_tail_call_of(Graph)(g)  #84 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toUndirected)  #82 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #87 (line in Coconut source)

@_coconut_tco  #88 (line in Coconut source)
def fromUndirected(g: Graph[_coconut_typevar_A_2]) -> _G.Graph[_coconut_typevar_A_2]:  #87 (line in Coconut source)
    """fromUndirected :: Ord a => Graph a -> G.Graph a -- with every edge in both directions"""  #88 (line in Coconut source)
    return _coconut_tail_call_of(_G.fromAdjacencyMap)(fromSymmetric(toRelation(g)))  #89 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromUndirected)  #87 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #92 (line in Coconut source)

@_coconut_tco  #93 (line in Coconut source)
def toRelation(g: Graph[_coconut_typevar_A_3]) -> Relation[_coconut_typevar_A_3]:  #92 (line in Coconut source)
    """toRelation :: Ord a => Graph a -> Relation a"""  #93 (line in Coconut source)
    return _coconut_tail_call_of(toSymmetric)(_Directed(_G.toAdjacencyMap(g.expression).adjacencyMap))  #94 (line in Coconut source)


#: empty :: Graph a
if not TYPE_CHECKING: _coconut_lazy_annotate_def(toRelation)  #92 (line in Coconut source)


empty: Graph[T.Any] = Graph(_G.empty)  #98 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #98 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #101 (line in Coconut source)

@_coconut_tco  #102 (line in Coconut source)
def vertex(x: _coconut_typevar_A_4) -> Graph[_coconut_typevar_A_4]:  #101 (line in Coconut source)
    """vertex :: a -> Graph a"""  #102 (line in Coconut source)
    return _coconut_tail_call_of(Graph)(_G.vertex(x))  #103 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vertex)  #101 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #106 (line in Coconut source)

@_coconut_tco  #107 (line in Coconut source)
def edge(x: _coconut_typevar_A_5, y: _coconut_typevar_A_5) -> Graph[_coconut_typevar_A_5]:  #106 (line in Coconut source)
    """edge :: a -> a -> Graph a"""  #107 (line in Coconut source)
    return _coconut_tail_call_of(Graph)(_G.edge(x, y))  #108 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(edge)  #106 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #111 (line in Coconut source)

@_coconut_tco  #112 (line in Coconut source)
def vertices(xs: _coconut.typing.Iterable[_coconut_typevar_A_6]) -> Graph[_coconut_typevar_A_6]:  #111 (line in Coconut source)
    """vertices :: [a] -> Graph a"""  #112 (line in Coconut source)
    return _coconut_tail_call_of(Graph)(_G.vertices(xs))  #113 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vertices)  #111 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #116 (line in Coconut source)

@_coconut_tco  #117 (line in Coconut source)
def edges(xs: _coconut.typing.Iterable[(_coconut.typing.Tuple[_coconut_typevar_A_7, _coconut_typevar_A_7])]) -> Graph[_coconut_typevar_A_7]:  #116 (line in Coconut source)
    """edges :: [(a, a)] -> Graph a"""  #117 (line in Coconut source)
    return _coconut_tail_call_of(Graph)(_G.edges(xs))  #118 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(edges)  #116 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #121 (line in Coconut source)

@_coconut_tco  #122 (line in Coconut source)
def overlays(graphs: _coconut.typing.Iterable[Graph[_coconut_typevar_A_8]]) -> Graph[_coconut_typevar_A_8]:  #121 (line in Coconut source)
    """overlays :: [Graph a] -> Graph a"""  #122 (line in Coconut source)
    return _coconut_tail_call_of(Graph)(_G.overlays((g.expression for g in graphs)))  #123 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(overlays)  #121 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #126 (line in Coconut source)

@_coconut_tco  #127 (line in Coconut source)
def connects(graphs: _coconut.typing.Iterable[Graph[_coconut_typevar_A_9]]) -> Graph[_coconut_typevar_A_9]:  #126 (line in Coconut source)
    """connects :: [Graph a] -> Graph a"""  #127 (line in Coconut source)
    return _coconut_tail_call_of(Graph)(_G.connects((g.expression for g in graphs)))  #128 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(connects)  #126 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #131 (line in Coconut source)

@_coconut_tco  #132 (line in Coconut source)
def path(xs: _coconut.typing.Iterable[_coconut_typevar_A_10]) -> Graph[_coconut_typevar_A_10]:  #131 (line in Coconut source)
    """path :: [a] -> Graph a"""  #132 (line in Coconut source)
    return _coconut_tail_call_of(Graph)(_G.path(xs))  #133 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(path)  #131 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #136 (line in Coconut source)

@_coconut_tco  #137 (line in Coconut source)
def circuit(xs: _coconut.typing.Iterable[_coconut_typevar_A_11]) -> Graph[_coconut_typevar_A_11]:  #136 (line in Coconut source)
    """circuit :: [a] -> Graph a"""  #137 (line in Coconut source)
    return _coconut_tail_call_of(Graph)(_G.circuit(xs))  #138 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(circuit)  #136 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #141 (line in Coconut source)

@_coconut_tco  #142 (line in Coconut source)
def clique(xs: _coconut.typing.Iterable[_coconut_typevar_A_12]) -> Graph[_coconut_typevar_A_12]:  #141 (line in Coconut source)
    """clique :: [a] -> Graph a"""  #142 (line in Coconut source)
    return _coconut_tail_call_of(Graph)(_G.clique(xs))  #143 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(clique)  #141 (line in Coconut source)


_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #146 (line in Coconut source)

@_coconut_tco  #147 (line in Coconut source)
def biclique(xs: _coconut.typing.Iterable[_coconut_typevar_A_13], ys: _coconut.typing.Iterable[_coconut_typevar_A_13]) -> Graph[_coconut_typevar_A_13]:  #146 (line in Coconut source)
    """biclique :: [a] -> [a] -> Graph a"""  #147 (line in Coconut source)
    return _coconut_tail_call_of(Graph)(_G.biclique(xs, ys))  #148 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(biclique)  #146 (line in Coconut source)


_coconut_typevar_A_14 = _coconut.typing.TypeVar("_coconut_typevar_A_14", infer_variance=True)  #151 (line in Coconut source)

@_coconut_tco  #152 (line in Coconut source)
def star(x: _coconut_typevar_A_14, ys: _coconut.typing.Iterable[_coconut_typevar_A_14]) -> Graph[_coconut_typevar_A_14]:  #151 (line in Coconut source)
    """star :: a -> [a] -> Graph a"""  #152 (line in Coconut source)
    return _coconut_tail_call_of(Graph)(_G.star(x, ys))  #153 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(star)  #151 (line in Coconut source)


_coconut_typevar_A_15 = _coconut.typing.TypeVar("_coconut_typevar_A_15", infer_variance=True)  #156 (line in Coconut source)

@_coconut_tco  #157 (line in Coconut source)
def stars(xs: _coconut.typing.Iterable[(_coconut.typing.Tuple[_coconut_typevar_A_15, _coconut.typing.Iterable[_coconut_typevar_A_15]])]) -> Graph[_coconut_typevar_A_15]:  #156 (line in Coconut source)
    """stars :: [(a, [a])] -> Graph a"""  #157 (line in Coconut source)
    return _coconut_tail_call_of(Graph)(_G.stars(xs))  #158 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(stars)  #156 (line in Coconut source)


_coconut_typevar_A_16 = _coconut.typing.TypeVar("_coconut_typevar_A_16", infer_variance=True)  #161 (line in Coconut source)

@_coconut_tco  #162 (line in Coconut source)
def tree(t: Node[_coconut_typevar_A_16]) -> Graph[_coconut_typevar_A_16]:  #161 (line in Coconut source)
    """tree :: Tree a -> Graph a"""  #162 (line in Coconut source)
    return _coconut_tail_call_of(Graph)(_G.tree(t))  #163 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tree)  #161 (line in Coconut source)


_coconut_typevar_A_17 = _coconut.typing.TypeVar("_coconut_typevar_A_17", infer_variance=True)  #166 (line in Coconut source)

@_coconut_tco  #167 (line in Coconut source)
def forest(trees: _coconut.typing.Iterable[Node[_coconut_typevar_A_17]]) -> Graph[_coconut_typevar_A_17]:  #166 (line in Coconut source)
    """forest :: Forest a -> Graph a"""  #167 (line in Coconut source)
    return _coconut_tail_call_of(Graph)(_G.forest(trees))  #168 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forest)  #166 (line in Coconut source)


_coconut_typevar_A_18 = _coconut.typing.TypeVar("_coconut_typevar_A_18", infer_variance=True)  #171 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #171 (line in Coconut source)

@_coconut_tco  #172 (line in Coconut source)
def overlay(x: Graph[_coconut_typevar_A_18], y: Graph[_coconut_typevar_B_2]) -> Graph[_coconut.Union[_coconut_typevar_A_18, _coconut_typevar_B_2]]:  #171 (line in Coconut source)
    """overlay :: Graph a -> Graph a -> Graph a"""  #172 (line in Coconut source)
    return _coconut_tail_call_of(x.__overlay__)(y)  #173 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(overlay)  #171 (line in Coconut source)


_coconut_typevar_A_19 = _coconut.typing.TypeVar("_coconut_typevar_A_19", infer_variance=True)  #176 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #176 (line in Coconut source)

@_coconut_tco  #177 (line in Coconut source)
def connect(x: Graph[_coconut_typevar_A_19], y: Graph[_coconut_typevar_B_3]) -> Graph[_coconut.Union[_coconut_typevar_A_19, _coconut_typevar_B_3]]:  #176 (line in Coconut source)
    """connect :: Graph a -> Graph a -> Graph a"""  #177 (line in Coconut source)
    return _coconut_tail_call_of(x.__connect__)(y)  #178 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(connect)  #176 (line in Coconut source)


_coconut_typevar_A_20 = _coconut.typing.TypeVar("_coconut_typevar_A_20", infer_variance=True)  #181 (line in Coconut source)
_coconut_typevar_R_0 = _coconut.typing.TypeVar("_coconut_typevar_R_0", infer_variance=True)  #181 (line in Coconut source)

@_coconut_tco  #185 (line in Coconut source)
def foldg(e: _coconut_typevar_R_0, v: _coconut.typing.Callable[[_coconut_typevar_A_20], _coconut_typevar_R_0], o: _coconut.typing.Callable[[_coconut_typevar_R_0, _coconut_typevar_R_0], _coconut_typevar_R_0], c: _coconut.typing.Callable[[_coconut_typevar_R_0, _coconut_typevar_R_0], _coconut_typevar_R_0], g: Graph[_coconut_typevar_A_20]) -> _coconut_typevar_R_0:  #181 (line in Coconut source)
    """
    foldg :: b -> (a -> b) -> (b -> b -> b) -> (b -> b -> b) -> Graph a -> b
    -- (for equal graphs to give equal results, c has to be commutative)
    """  #185 (line in Coconut source)
    return _coconut_tail_call_of(_G.foldg)(e, v, o, c, g.expression)  #186 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldg)  #181 (line in Coconut source)


_coconut_typevar_A_21 = _coconut.typing.TypeVar("_coconut_typevar_A_21", infer_variance=True)  #189 (line in Coconut source)

@_coconut_tco  #190 (line in Coconut source)
def isSubgraphOf(x: Graph[_coconut_typevar_A_21], y: Graph[_coconut_typevar_A_21]) -> bool:  #189 (line in Coconut source)
    """isSubgraphOf :: Ord a => Graph a -> Graph a -> Bool"""  #190 (line in Coconut source)
    return _coconut_tail_call_of(_AM.isSubgraphOf)(toRelation(x), toRelation(y))  #191 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isSubgraphOf)  #189 (line in Coconut source)


@_coconut_tco  #194 (line in Coconut source)
def isEmpty(g: Graph[T.Any]) -> bool:  #194 (line in Coconut source)
    """isEmpty :: Graph a -> Bool"""  #195 (line in Coconut source)
    return _coconut_tail_call_of(_G.isEmpty)(g.expression)  #196 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isEmpty)  #194 (line in Coconut source)


@_coconut_tco  #199 (line in Coconut source)
def size(g: Graph[T.Any]) -> int:  #199 (line in Coconut source)
    """size :: Graph a -> Int"""  #200 (line in Coconut source)
    return _coconut_tail_call_of(_G.size)(g.expression)  #201 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(size)  #199 (line in Coconut source)


@_coconut_tco  #204 (line in Coconut source)
def hasVertex(x: T.Any, g: Graph[T.Any]) -> bool:  #204 (line in Coconut source)
    """hasVertex :: Eq a => a -> Graph a -> Bool"""  #205 (line in Coconut source)
    return _coconut_tail_call_of(_G.hasVertex)(x, g.expression)  #206 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hasVertex)  #204 (line in Coconut source)


@_coconut_tco  #209 (line in Coconut source)
def hasEdge(x: T.Any, y: T.Any, g: Graph[T.Any]) -> bool:  #209 (line in Coconut source)
    """hasEdge :: Eq a => a -> a -> Graph a -> Bool"""  #210 (line in Coconut source)
    if TYPE_CHECKING:  #211 (line in Coconut source)
        return _G.hasEdge(x, y, g.expression) or _G.hasEdge(y, x, g.expression)  #211 (line in Coconut source)
    else:  #211 (line in Coconut source)
        _coconut_tail_operand_0 = _G.hasEdge(x, y, g.expression)  #211 (line in Coconut source)
        if _coconut_tail_operand_0:  #211 (line in Coconut source)
            return _coconut_tail_operand_0  #211 (line in Coconut source)
        return _coconut_tail_call_of(_G.hasEdge)(y, x, g.expression)  #211 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(hasEdge)  #209 (line in Coconut source)


@_coconut_tco  #214 (line in Coconut source)
def vertexCount(g: Graph[T.Any]) -> int:  #214 (line in Coconut source)
    """vertexCount :: Ord a => Graph a -> Int"""  #215 (line in Coconut source)
    return _coconut_tail_call_of(_G.vertexCount)(g.expression)  #216 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vertexCount)  #214 (line in Coconut source)


@_coconut_tco  #219 (line in Coconut source)
def edgeCount(g: Graph[T.Any]) -> int:  #219 (line in Coconut source)
    """edgeCount :: Ord a => Graph a -> Int"""  #220 (line in Coconut source)
    return _coconut_tail_call_of(_R.edgeCount)(toRelation(g))  #221 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(edgeCount)  #219 (line in Coconut source)


_coconut_typevar_A_22 = _coconut.typing.TypeVar("_coconut_typevar_A_22", infer_variance=True)  #224 (line in Coconut source)

@_coconut_tco  #225 (line in Coconut source)
def vertexList(g: Graph[_coconut_typevar_A_22]) -> T.List[_coconut_typevar_A_22]:  #224 (line in Coconut source)
    """vertexList :: Ord a => Graph a -> [a]"""  #225 (line in Coconut source)
    return _coconut_tail_call_of(_G.vertexList)(g.expression)  #226 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vertexList)  #224 (line in Coconut source)


_coconut_typevar_A_23 = _coconut.typing.TypeVar("_coconut_typevar_A_23", infer_variance=True)  #229 (line in Coconut source)

@_coconut_tco  #230 (line in Coconut source)
def edgeList(g: Graph[_coconut_typevar_A_23]) -> T.List[(_coconut.typing.Tuple[_coconut_typevar_A_23, _coconut_typevar_A_23])]:  #229 (line in Coconut source)
    """edgeList :: Ord a => Graph a -> [(a, a)] -- each with the lesser vertex first"""  #230 (line in Coconut source)
    return _coconut_tail_call_of(_R.edgeList)(toRelation(g))  #231 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(edgeList)  #229 (line in Coconut source)


_coconut_typevar_A_24 = _coconut.typing.TypeVar("_coconut_typevar_A_24", infer_variance=True)  #234 (line in Coconut source)

@_coconut_tco  #235 (line in Coconut source)
def vertexSet(g: Graph[_coconut_typevar_A_24]) -> T.FrozenSet[_coconut_typevar_A_24]:  #234 (line in Coconut source)
    """vertexSet :: Ord a => Graph a -> Set a"""  #235 (line in Coconut source)
    return _coconut_tail_call_of(_G.vertexSet)(g.expression)  #236 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vertexSet)  #234 (line in Coconut source)


_coconut_typevar_A_25 = _coconut.typing.TypeVar("_coconut_typevar_A_25", infer_variance=True)  #239 (line in Coconut source)

@_coconut_tco  #240 (line in Coconut source)
def edgeSet(g: Graph[_coconut_typevar_A_25]) -> T.FrozenSet[(_coconut.typing.Tuple[_coconut_typevar_A_25, _coconut_typevar_A_25])]:  #239 (line in Coconut source)
    """edgeSet :: Ord a => Graph a -> Set (a, a)"""  #240 (line in Coconut source)
    return _coconut_tail_call_of(_R.edgeSet)(toRelation(g))  #241 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(edgeSet)  #239 (line in Coconut source)


_coconut_typevar_A_26 = _coconut.typing.TypeVar("_coconut_typevar_A_26", infer_variance=True)  #244 (line in Coconut source)

@_coconut_tco  #245 (line in Coconut source)
def adjacencyList(g: Graph[_coconut_typevar_A_26]) -> T.List[(_coconut.typing.Tuple[_coconut_typevar_A_26, T.List[_coconut_typevar_A_26]])]:  #244 (line in Coconut source)
    """adjacencyList :: Ord a => Graph a -> [(a, [a])]"""  #245 (line in Coconut source)
    return _coconut_tail_call_of(_AM.adjacencyList)(toRelation(g))  #246 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(adjacencyList)  #244 (line in Coconut source)


_coconut_typevar_A_27 = _coconut.typing.TypeVar("_coconut_typevar_A_27", infer_variance=True)  #249 (line in Coconut source)

@_coconut_tco  #250 (line in Coconut source)
def neighbours(x: _coconut_typevar_A_27, g: Graph[_coconut_typevar_A_27]) -> T.FrozenSet[_coconut_typevar_A_27]:  #249 (line in Coconut source)
    """neighbours :: Ord a => a -> Graph a -> Set a"""  #250 (line in Coconut source)
    return _coconut_tail_call_of(_R.neighbours)(x, toRelation(g))  #251 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(neighbours)  #249 (line in Coconut source)


_coconut_typevar_A_28 = _coconut.typing.TypeVar("_coconut_typevar_A_28", infer_variance=True)  #254 (line in Coconut source)

@_coconut_tco  #255 (line in Coconut source)
def removeVertex(x: _coconut_typevar_A_28, g: Graph[_coconut_typevar_A_28]) -> Graph[_coconut_typevar_A_28]:  #254 (line in Coconut source)
    """removeVertex :: Eq a => a -> Graph a -> Graph a"""  #255 (line in Coconut source)
    return _coconut_tail_call_of(Graph)(_G.removeVertex(x, g.expression))  #256 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(removeVertex)  #254 (line in Coconut source)


_coconut_typevar_A_29 = _coconut.typing.TypeVar("_coconut_typevar_A_29", infer_variance=True)  #259 (line in Coconut source)

@_coconut_tco  #260 (line in Coconut source)
def removeEdge(x: _coconut_typevar_A_29, y: _coconut_typevar_A_29, g: Graph[_coconut_typevar_A_29]) -> Graph[_coconut_typevar_A_29]:  #259 (line in Coconut source)
    """removeEdge :: Eq a => a -> a -> Graph a -> Graph a"""  #260 (line in Coconut source)
    return _coconut_tail_call_of(Graph)(_G.removeEdge(x, y, _G.removeEdge(y, x, g.expression)))  #261 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(removeEdge)  #259 (line in Coconut source)


_coconut_typevar_A_30 = _coconut.typing.TypeVar("_coconut_typevar_A_30", infer_variance=True)  #264 (line in Coconut source)

@_coconut_tco  #265 (line in Coconut source)
def replaceVertex(x: _coconut_typevar_A_30, y: _coconut_typevar_A_30, g: Graph[_coconut_typevar_A_30]) -> Graph[_coconut_typevar_A_30]:  #264 (line in Coconut source)
    """replaceVertex :: Eq a => a -> a -> Graph a -> Graph a"""  #265 (line in Coconut source)
    return _coconut_tail_call_of(Graph)(_G.replaceVertex(x, y, g.expression))  #266 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(replaceVertex)  #264 (line in Coconut source)


_coconut_typevar_A_31 = _coconut.typing.TypeVar("_coconut_typevar_A_31", infer_variance=True)  #269 (line in Coconut source)

@_coconut_tco  #270 (line in Coconut source)
def mergeVertices(pred: _coconut.typing.Callable[[_coconut_typevar_A_31], bool], y: _coconut_typevar_A_31, g: Graph[_coconut_typevar_A_31]) -> Graph[_coconut_typevar_A_31]:  #269 (line in Coconut source)
    """mergeVertices :: (a -> Bool) -> a -> Graph a -> Graph a"""  #270 (line in Coconut source)
    return _coconut_tail_call_of(Graph)(_G.mergeVertices(pred, y, g.expression))  #271 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mergeVertices)  #269 (line in Coconut source)


_coconut_typevar_A_32 = _coconut.typing.TypeVar("_coconut_typevar_A_32", infer_variance=True)  #274 (line in Coconut source)

@_coconut_tco  #275 (line in Coconut source)
def induce(pred: _coconut.typing.Callable[[_coconut_typevar_A_32], bool], g: Graph[_coconut_typevar_A_32]) -> Graph[_coconut_typevar_A_32]:  #274 (line in Coconut source)
    """induce :: (a -> Bool) -> Graph a -> Graph a"""  #275 (line in Coconut source)
    return _coconut_tail_call_of(Graph)(_G.induce(pred, g.expression))  #276 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(induce)  #274 (line in Coconut source)


_coconut_typevar_A_33 = _coconut.typing.TypeVar("_coconut_typevar_A_33", infer_variance=True)  #279 (line in Coconut source)

@_coconut_tco  #280 (line in Coconut source)
def induceJust(g: Graph[Maybe[_coconut_typevar_A_33]]) -> Graph[_coconut_typevar_A_33]:  #279 (line in Coconut source)
    """induceJust :: Graph (Maybe a) -> Graph a"""  #280 (line in Coconut source)
    return _coconut_tail_call_of(Graph)(_G.induceJust(g.expression))  #281 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(induceJust)  #279 (line in Coconut source)


_coconut_typevar_A_34 = _coconut.typing.TypeVar("_coconut_typevar_A_34", infer_variance=True)  #284 (line in Coconut source)

@_coconut_tco  #288 (line in Coconut source)
def complement(g: Graph[_coconut_typevar_A_34]) -> Graph[_coconut_typevar_A_34]:  #284 (line in Coconut source)
    """
    complement :: Ord a => Graph a -> Graph a
    -- with an edge between two vertices if there isn't one here, and the same loops
    """  #288 (line in Coconut source)
    # (what's in only one of these: loops, and the edges that aren't there)
    before = edgeSet(g)  #290 (line in Coconut source)
    xs = vertexList(g)  #291 (line in Coconut source)
    every = _coconut.frozenset([*((x, y) for i, x in enumerate(xs) for y in _coconut_iter_getitem(xs, _coconut.slice(i + 1, None)))])  #292 (line in Coconut source)
    return _coconut_tail_call_of(Graph)(_G.overlay(_G.vertices(xs), _G.edges(sorted(before ^ every))))  #293 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(complement)  #284 (line in Coconut source)


__all__ = [  #296 (line in Coconut source)
    "Graph",  #297 (line in Coconut source)
    "toUndirected",  #298 (line in Coconut source)
    "fromUndirected",  #299 (line in Coconut source)
    "toRelation",  #300 (line in Coconut source)
    "empty",  #301 (line in Coconut source)
    "vertex",  #302 (line in Coconut source)
    "edge",  #303 (line in Coconut source)
    "vertices",  #304 (line in Coconut source)
    "edges",  #305 (line in Coconut source)
    "overlays",  #306 (line in Coconut source)
    "connects",  #307 (line in Coconut source)
    "path",  #308 (line in Coconut source)
    "circuit",  #309 (line in Coconut source)
    "clique",  #310 (line in Coconut source)
    "biclique",  #311 (line in Coconut source)
    "star",  #312 (line in Coconut source)
    "stars",  #313 (line in Coconut source)
    "tree",  #314 (line in Coconut source)
    "forest",  #315 (line in Coconut source)
    "overlay",  #316 (line in Coconut source)
    "connect",  #317 (line in Coconut source)
    "foldg",  #318 (line in Coconut source)
    "isSubgraphOf",  #319 (line in Coconut source)
    "isEmpty",  #320 (line in Coconut source)
    "size",  #321 (line in Coconut source)
    "hasVertex",  #322 (line in Coconut source)
    "hasEdge",  #323 (line in Coconut source)
    "vertexCount",  #324 (line in Coconut source)
    "edgeCount",  #325 (line in Coconut source)
    "vertexList",  #326 (line in Coconut source)
    "edgeList",  #327 (line in Coconut source)
    "vertexSet",  #328 (line in Coconut source)
    "edgeSet",  #329 (line in Coconut source)
    "adjacencyList",  #330 (line in Coconut source)
    "neighbours",  #331 (line in Coconut source)
    "removeVertex",  #332 (line in Coconut source)
    "removeEdge",  #333 (line in Coconut source)
    "replaceVertex",  #334 (line in Coconut source)
    "mergeVertices",  #335 (line in Coconut source)
    "induce",  #336 (line in Coconut source)
    "induceJust",  #337 (line in Coconut source)
    "complement"]  #338 (line in Coconut source)
