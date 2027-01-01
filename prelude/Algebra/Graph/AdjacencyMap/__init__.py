#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x48a9fc94

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../../prelude-source/Algebra/Graph/AdjacencyMap/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Algebra.Graph.AdjacencyMap (from the algebraic-graphs package): graphs as
maps from each vertex to the set of those that it has an edge to.

    g = edges([(1, 2), (2, 3)]) + vertex(4)
    postSet(1, g) == {2}
    show(1 * (2 + vertex(3)))  # edges [(1,2),(1,3)]

These can be compared, and are sorted by their numbers of vertices, then
their vertices, and likewise their edges, so a graph is never greater than
one that it's a part of. Vertices can be anything that can be put in order.
A function that changes a graph gives one of the same type, for the types
that are based on this one, like Algebra.Graph.Relation's.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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



if TYPE_CHECKING:  #16 (line in Coconut source)
    import typing as T  #16 (line in Coconut source)
else:  #16 (line in Coconut source)
    try:  #16 (line in Coconut source)
        T = _coconut.typing  #16 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #16 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #16 (line in Coconut source)

from prelude.base.types import Just  #18 (line in Coconut source)
from prelude.base.types import Maybe  #18 (line in Coconut source)
from prelude.Algebra.Graph.Internal import Algebraic  #19 (line in Coconut source)
from prelude.Algebra.Graph.Internal import ordered  #19 (line in Coconut source)
from prelude.Algebra.Graph.Internal import showGraph  #19 (line in Coconut source)
from prelude.Data.Tree import Node  #20 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #24 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #44 (line in Coconut source)
if TYPE_CHECKING:  #24 (line in Coconut source)
    class _coconut_data_fields_AdjacencyMap(_coconut.typing.Tuple['frozendict[_coconut_typevar_A_0, T.FrozenSet[_coconut_typevar_A_0]]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #24 (line in Coconut source)
        __match_args__ = ('adjacencyMap',)  #24 (line in Coconut source)
        def __new__(cls, adjacencyMap: 'frozendict[_coconut_typevar_A_0, T.FrozenSet[_coconut_typevar_A_0]]'):  #24 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #24 (line in Coconut source)
        @_coconut.property  #24 (line in Coconut source)
        def adjacencyMap(self) -> 'frozendict[_coconut_typevar_A_0, T.FrozenSet[_coconut_typevar_A_0]]':  #24 (line in Coconut source)
            raise _coconut.NotImplementedError()  #24 (line in Coconut source)
else:  #24 (line in Coconut source)
    class _coconut_data_fields_AdjacencyMap(_coconut.NamedTuple("AdjacencyMap", [("adjacencyMap", 'frozendict[_coconut_typevar_A_0, T.FrozenSet[_coconut_typevar_A_0]]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #24 (line in Coconut source)
        __slots__ = ()  #24 (line in Coconut source)
@ordered  #23 (line in Coconut source)
class AdjacencyMap(_coconut_data_fields_AdjacencyMap[_coconut_typevar_A_0], Algebraic, _coconut.typing.Generic[_coconut_typevar_A_0]):  #24 (line in Coconut source)
    """
    newtype AdjacencyMap a = AM {adjacencyMap :: Map a (Set a)}
    """  #27 (line in Coconut source)
    __slots__ = ()  #24 (line in Coconut source)
    _coconut_is_data = True  #24 (line in Coconut source)
    __match_args__ = ('adjacencyMap',)  #24 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #24 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #24 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #24 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #24 (line in Coconut source)
    def __eq__(self, other):  #24 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #24 (line in Coconut source)
    def __hash__(self):  #24 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #24 (line in Coconut source)
    if not TYPE_CHECKING:  #24 (line in Coconut source)
        adjacencyMap: frozendict[_coconut_typevar_A_0, T.FrozenSet[_coconut_typevar_A_0]]  #24 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #24 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #24 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #24 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #24 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #24 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #24 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (adjacencyMap,) = _coconut.data_field_getters(1)  #24 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #24 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #24 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #24 (line in Coconut source)
        __iter_getitem__ = None  #24 (line in Coconut source)

    @_coconut_tco  #28 (line in Coconut source)
    def __overlay__(self, other: T.Any) -> T.Self:  #28 (line in Coconut source)
        return _coconut_tail_call_of(_like)(self, _unions([self, other]))  #28 (line in Coconut source)


    @_coconut_tco  #30 (line in Coconut source)
    def __connect__(self, other: T.Any) -> T.Self:  #30 (line in Coconut source)
        targets = vertexSet(other)  #31 (line in Coconut source)
        return _coconut_tail_call_of(_like)(  #32 (line in Coconut source)
            self,  #33 (line in Coconut source)
            _unions([  #34 (line in Coconut source)
                    self,  #36 (line in Coconut source)
                    other,  #37 (line in Coconut source)
                    AdjacencyMap(frozendict.fromkeys(self.adjacencyMap, targets))]))  #38 (line in Coconut source)


    @staticmethod  #43 (line in Coconut source)
    @_coconut_tco  #44 (line in Coconut source)
    def __vertex__(x: _coconut_typevar_B_0) -> AdjacencyMap[_coconut_typevar_B_0]:  #44 (line in Coconut source)
        return _coconut_tail_call_of(vertex)(x)  #44 (line in Coconut source)


    @staticmethod  #46 (line in Coconut source)
    def __mempty__() -> AdjacencyMap[T.Any]:  #47 (line in Coconut source)
        return empty  #47 (line in Coconut source)


    @_coconut_tco  #49 (line in Coconut source)
    def __toAdjacencyMap__(self) -> AdjacencyMap[_coconut_typevar_A_0]:  #49 (line in Coconut source)
        return _coconut_tail_call_of(AdjacencyMap)(self.adjacencyMap)  #49 (line in Coconut source)


    def __orderKey__(self) -> T.Any:  #51 (line in Coconut source)
        return (vertexCount(self), vertexList(self), edgeCount(self), edgeList(self))  #52 (line in Coconut source)


    @_coconut_tco  #55 (line in Coconut source)
    def __showsPrec__(self, d: int) -> (_coconut.typing.Callable[[str], str]):  #55 (line in Coconut source)
        return _coconut_tail_call_of(showGraph)(  #56 (line in Coconut source)
            d,  #57 (line in Coconut source)
            ("vertex", "vertices", "edge", "edges"),  #58 (line in Coconut source)
            (vertexList(self), edgeList(self), _in_edges(self)))  #59 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('adjacencyMap',))  #56 (line in Coconut source)

_coconut_typevar_G_0 = _coconut.typing.TypeVar("_coconut_typevar_G_0", bound='AdjacencyMap[T.Any]', infer_variance=True)  #63 (line in Coconut source)

def _like(  #63 (line in Coconut source)
    g: _coconut_typevar_G_0,  #64 (line in Coconut source)
    sets: T.Mapping[T.Any, T.FrozenSet[T.Any]]) -> _coconut_typevar_G_0:  #65 (line in Coconut source)
    """A graph of the same type as another one."""  #67 (line in Coconut source)
    return makedata(type(g), frozendict(sets))  #68 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_like)  #63 (line in Coconut source)


@_coconut_tco  #71 (line in Coconut source)
def _unions(graphs: _coconut.typing.Iterable[AdjacencyMap[T.Any]]) -> T.Mapping[T.Any, T.FrozenSet[T.Any]]:  #71 (line in Coconut source)
    return _coconut_tail_call_of(_grouped)(flatten((g.adjacencyMap.items() for g in graphs)))  #72 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_unions)  #71 (line in Coconut source)


def _grouped(  #75 (line in Coconut source)
    sets: _coconut.typing.Iterable[(_coconut.typing.Tuple[T.Any, T.AbstractSet[T.Any]])]  #76 (line in Coconut source)
    ) -> T.Mapping[T.Any, T.FrozenSet[T.Any]]:  #77 (line in Coconut source)
    """The union of all of the sets that are with each vertex."""  #78 (line in Coconut source)
    return {x: _coconut.frozenset().union(*found) for x, found in collectby(_coconut.operator.itemgetter((0)), sets, _coconut.operator.itemgetter((1))).items()}  #79 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_grouped)  #75 (line in Coconut source)


def _in_edges(g: AdjacencyMap[T.Any]) -> T.Set[T.Any]:  #82 (line in Coconut source)
    return {*flatten(((_coconut_chain(_coconut.next(_coconut_lazy_list(_coconut_func() for _coconut_func in (lambda: (x,), _coconut_eager_thunk(lambda: ys))) for x in (x,)))) for x, ys in g.adjacencyMap.items() if ys))}  #83 (line in Coconut source)


#: empty :: AdjacencyMap a
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_in_edges)  #82 (line in Coconut source)


empty: AdjacencyMap[T.Any] = AdjacencyMap(_coconut_frozendict())  #87 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #87 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #90 (line in Coconut source)

@_coconut_tco  #91 (line in Coconut source)
def vertex(x: _coconut_typevar_A_1) -> AdjacencyMap[_coconut_typevar_A_1]:  #90 (line in Coconut source)
    """vertex :: a -> AdjacencyMap a"""  #91 (line in Coconut source)
    return _coconut_tail_call_of(AdjacencyMap)(_coconut_frozendict({x: _coconut.frozenset()}))  #92 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vertex)  #90 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #95 (line in Coconut source)

@_coconut_tco  #96 (line in Coconut source)
def edge(x: _coconut_typevar_A_2, y: _coconut_typevar_A_2) -> AdjacencyMap[_coconut_typevar_A_2]:  #95 (line in Coconut source)
    """edge :: Ord a => a -> a -> AdjacencyMap a"""  #96 (line in Coconut source)
    return _coconut_tail_call_of(edges)([(x, y),])  #97 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(edge)  #95 (line in Coconut source)


_coconut_typevar_G_1 = _coconut.typing.TypeVar("_coconut_typevar_G_1", bound='AdjacencyMap[T.Any]', infer_variance=True)  #100 (line in Coconut source)

@_coconut_tco  #101 (line in Coconut source)
def overlay(x: _coconut_typevar_G_1, y: _coconut_typevar_G_1) -> _coconut_typevar_G_1:  #100 (line in Coconut source)
    """overlay :: Ord a => AdjacencyMap a -> AdjacencyMap a -> AdjacencyMap a -- the vertices and edges of both"""  #101 (line in Coconut source)
    return _coconut_tail_call_of(x.__overlay__)(y)  #102 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(overlay)  #100 (line in Coconut source)


_coconut_typevar_G_2 = _coconut.typing.TypeVar("_coconut_typevar_G_2", bound='AdjacencyMap[T.Any]', infer_variance=True)  #105 (line in Coconut source)

@_coconut_tco  #109 (line in Coconut source)
def connect(x: _coconut_typevar_G_2, y: _coconut_typevar_G_2) -> _coconut_typevar_G_2:  #105 (line in Coconut source)
    """
    connect :: Ord a => AdjacencyMap a -> AdjacencyMap a -> AdjacencyMap a
    -- the overlay of both, with an edge from every vertex of x to every one of y
    """  #109 (line in Coconut source)
    return _coconut_tail_call_of(x.__connect__)(y)  #110 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(connect)  #105 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #113 (line in Coconut source)

@_coconut_tco  #114 (line in Coconut source)
def vertices(xs: _coconut.typing.Iterable[_coconut_typevar_A_3]) -> AdjacencyMap[_coconut_typevar_A_3]:  #113 (line in Coconut source)
    """vertices :: Ord a => [a] -> AdjacencyMap a"""  #114 (line in Coconut source)
    return _coconut_tail_call_of(AdjacencyMap)(frozendict.fromkeys(xs, _coconut.frozenset()))  #115 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vertices)  #113 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #118 (line in Coconut source)

@_coconut_tco  #119 (line in Coconut source)
def edges(xs: _coconut.typing.Iterable[(_coconut.typing.Tuple[_coconut_typevar_A_4, _coconut_typevar_A_4])]) -> AdjacencyMap[_coconut_typevar_A_4]:  #118 (line in Coconut source)
    """edges :: Ord a => [(a, a)] -> AdjacencyMap a"""  #119 (line in Coconut source)
    return _coconut_tail_call_of(fromAdjacencySets)(((x, frozenset(ys)) for x, ys in collectby(_coconut.operator.itemgetter((0)), xs, _coconut.operator.itemgetter((1))).items()))  #120 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(edges)  #118 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #123 (line in Coconut source)

@_coconut_tco  #124 (line in Coconut source)
def overlays(graphs: _coconut.typing.Iterable[AdjacencyMap[_coconut_typevar_A_5]]) -> AdjacencyMap[_coconut_typevar_A_5]:  #123 (line in Coconut source)
    """overlays :: Ord a => [AdjacencyMap a] -> AdjacencyMap a"""  #124 (line in Coconut source)
    return _coconut_tail_call_of(AdjacencyMap)(frozendict(_unions(graphs)))  #125 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(overlays)  #123 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #128 (line in Coconut source)

def connects(graphs: _coconut.typing.Iterable[AdjacencyMap[_coconut_typevar_A_6]]) -> AdjacencyMap[_coconut_typevar_A_6]:  #128 (line in Coconut source)
    """connects :: Ord a => [AdjacencyMap a] -> AdjacencyMap a"""  #129 (line in Coconut source)
    return reduce(connect, graphs, empty)  #130 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(connects)  #128 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #133 (line in Coconut source)

@_coconut_tco  #134 (line in Coconut source)
def fromAdjacencySets(sets: _coconut.typing.Iterable[(_coconut.typing.Tuple[_coconut_typevar_A_7, T.AbstractSet[_coconut_typevar_A_7]])]) -> AdjacencyMap[_coconut_typevar_A_7]:  #133 (line in Coconut source)
    """fromAdjacencySets :: Ord a => [(a, Set a)] -> AdjacencyMap a"""  #134 (line in Coconut source)
    from_each = _grouped(sets)  #135 (line in Coconut source)
    return _coconut_tail_call_of(AdjacencyMap)(  #136 (line in Coconut source)
        frozendict.fromkeys(flatten(from_each.values()), _coconut.frozenset()) | from_each)  #137 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromAdjacencySets)  #133 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #141 (line in Coconut source)

def isSubgraphOf(x: AdjacencyMap[_coconut_typevar_A_8], y: AdjacencyMap[_coconut_typevar_A_8]) -> bool:  #141 (line in Coconut source)
    """isSubgraphOf :: Ord a => AdjacencyMap a -> AdjacencyMap a -> Bool"""  #142 (line in Coconut source)
    return all(  #143 (line in Coconut source)
        (v in y.adjacencyMap and vs <= y.adjacencyMap[v]  #144 (line in Coconut source)
        for v, vs in x.adjacencyMap.items()))  #145 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isSubgraphOf)  #141 (line in Coconut source)


def isEmpty(g: AdjacencyMap[T.Any]) -> bool:  #149 (line in Coconut source)
    """isEmpty :: AdjacencyMap a -> Bool"""  #150 (line in Coconut source)
    return not g.adjacencyMap  #151 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isEmpty)  #149 (line in Coconut source)


def hasVertex(x: T.Any, g: AdjacencyMap[T.Any]) -> bool:  #154 (line in Coconut source)
    """hasVertex :: Ord a => a -> AdjacencyMap a -> Bool"""  #155 (line in Coconut source)
    return x in g.adjacencyMap  #156 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hasVertex)  #154 (line in Coconut source)


def hasEdge(x: T.Any, y: T.Any, g: AdjacencyMap[T.Any]) -> bool:  #159 (line in Coconut source)
    """hasEdge :: Ord a => a -> a -> AdjacencyMap a -> Bool"""  #160 (line in Coconut source)
    return y in postSet(x, g)  #161 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hasEdge)  #159 (line in Coconut source)


def vertexCount(g: AdjacencyMap[T.Any]) -> int:  #164 (line in Coconut source)
    """vertexCount :: AdjacencyMap a -> Int"""  #165 (line in Coconut source)
    return len(g.adjacencyMap)  #166 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vertexCount)  #164 (line in Coconut source)


def edgeCount(g: AdjacencyMap[T.Any]) -> int:  #169 (line in Coconut source)
    """edgeCount :: AdjacencyMap a -> Int"""  #170 (line in Coconut source)
    return sum(_coconut.map(len, g.adjacencyMap.values()))  #171 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(edgeCount)  #169 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #174 (line in Coconut source)

def vertexList(g: AdjacencyMap[_coconut_typevar_A_9]) -> T.List[_coconut_typevar_A_9]:  #174 (line in Coconut source)
    """vertexList :: AdjacencyMap a -> [a] -- in order"""  #175 (line in Coconut source)
    return sorted(g.adjacencyMap)  # type: ignore  #176 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vertexList)  #174 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #179 (line in Coconut source)

def edgeList(g: AdjacencyMap[_coconut_typevar_A_10]) -> T.List[(_coconut.typing.Tuple[_coconut_typevar_A_10, _coconut_typevar_A_10])]:  #179 (line in Coconut source)
    """edgeList :: AdjacencyMap a -> [(a, a)] -- in order"""  #180 (line in Coconut source)
    return [(x, y) for x in vertexList(g) for y in sorted(g.adjacencyMap[x])]  # type: ignore  #181 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(edgeList)  #179 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #184 (line in Coconut source)

def adjacencyList(g: AdjacencyMap[_coconut_typevar_A_11]) -> T.List[(_coconut.typing.Tuple[_coconut_typevar_A_11, T.List[_coconut_typevar_A_11]])]:  #184 (line in Coconut source)
    """adjacencyList :: AdjacencyMap a -> [(a, [a])]"""  #185 (line in Coconut source)
    return [(x, sorted(g.adjacencyMap[x])) for x in vertexList(g)]  # type: ignore  #186 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(adjacencyList)  #184 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #189 (line in Coconut source)

def vertexSet(g: AdjacencyMap[_coconut_typevar_A_12]) -> T.FrozenSet[_coconut_typevar_A_12]:  #189 (line in Coconut source)
    """vertexSet :: AdjacencyMap a -> Set a"""  #190 (line in Coconut source)
    return frozenset(g.adjacencyMap)  #191 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vertexSet)  #189 (line in Coconut source)


_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #194 (line in Coconut source)

def edgeSet(g: AdjacencyMap[_coconut_typevar_A_13]) -> T.FrozenSet[(_coconut.typing.Tuple[_coconut_typevar_A_13, _coconut_typevar_A_13])]:  #194 (line in Coconut source)
    """edgeSet :: Eq a => AdjacencyMap a -> Set (a, a)"""  #195 (line in Coconut source)
    return frozenset(((x, y) for x, ys in g.adjacencyMap.items() for y in ys))  #196 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(edgeSet)  #194 (line in Coconut source)


_coconut_typevar_A_14 = _coconut.typing.TypeVar("_coconut_typevar_A_14", infer_variance=True)  #199 (line in Coconut source)

def preSet(x: _coconut_typevar_A_14, g: AdjacencyMap[_coconut_typevar_A_14]) -> T.FrozenSet[_coconut_typevar_A_14]:  #199 (line in Coconut source)
    """preSet :: Ord a => a -> AdjacencyMap a -> Set a -- the vertices with an edge to this one"""  #200 (line in Coconut source)
    return frozenset((v for v, vs in g.adjacencyMap.items() if x in vs))  #201 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(preSet)  #199 (line in Coconut source)


_coconut_typevar_A_15 = _coconut.typing.TypeVar("_coconut_typevar_A_15", infer_variance=True)  #204 (line in Coconut source)

@_coconut_tco  #205 (line in Coconut source)
def postSet(x: _coconut_typevar_A_15, g: AdjacencyMap[_coconut_typevar_A_15]) -> T.FrozenSet[_coconut_typevar_A_15]:  #204 (line in Coconut source)
    """postSet :: Ord a => a -> AdjacencyMap a -> Set a -- the vertices that this one has an edge to"""  #205 (line in Coconut source)
    return _coconut_tail_call_of(g.adjacencyMap.get)(x, _coconut.frozenset())  #206 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(postSet)  #204 (line in Coconut source)


_coconut_typevar_A_16 = _coconut.typing.TypeVar("_coconut_typevar_A_16", infer_variance=True)  #209 (line in Coconut source)

@_coconut_tco  #210 (line in Coconut source)
def path(xs: _coconut.typing.Iterable[_coconut_typevar_A_16]) -> AdjacencyMap[_coconut_typevar_A_16]:  #209 (line in Coconut source)
    """path :: Ord a => [a] -> AdjacencyMap a"""  #210 (line in Coconut source)
    items = list(xs)  #211 (line in Coconut source)
    if len(items) < 2:  #212 (line in Coconut source)
        return _coconut_tail_call_of(vertices)(items)  #212 (line in Coconut source)
    return _coconut_tail_call_of(edges)(zip(items, items[1:]))  #212 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(path)  #209 (line in Coconut source)


_coconut_typevar_A_17 = _coconut.typing.TypeVar("_coconut_typevar_A_17", infer_variance=True)  #215 (line in Coconut source)

@_coconut_tco  #216 (line in Coconut source)
def circuit(xs: _coconut.typing.Iterable[_coconut_typevar_A_17]) -> AdjacencyMap[_coconut_typevar_A_17]:  #215 (line in Coconut source)
    """circuit :: Ord a => [a] -> AdjacencyMap a"""  #216 (line in Coconut source)
    items = list(xs)  #217 (line in Coconut source)
    return _coconut_tail_call_of(path)(items + items[:1])  #218 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(circuit)  #215 (line in Coconut source)


_coconut_typevar_A_18 = _coconut.typing.TypeVar("_coconut_typevar_A_18", infer_variance=True)  #221 (line in Coconut source)

@_coconut_tco  #222 (line in Coconut source)
def clique(xs: _coconut.typing.Iterable[_coconut_typevar_A_18]) -> AdjacencyMap[_coconut_typevar_A_18]:  #221 (line in Coconut source)
    """clique :: Ord a => [a] -> AdjacencyMap a -- with an edge from each vertex to all of those after it"""  #222 (line in Coconut source)
    items = list(xs)  #223 (line in Coconut source)
    after = (  #224 (line in Coconut source)
        (reversed)(  #227 (line in Coconut source)
        (list)(  #226 (line in Coconut source)
        scan(lambda later, x: later | _coconut.frozenset([x]), reversed(items), _coconut.frozenset()))))  #225 (line in Coconut source)
    return _coconut_tail_call_of(fromAdjacencySets)(zip(items, _coconut_iter_getitem(after, _coconut.slice(1, None))))  #229 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(clique)  #221 (line in Coconut source)


_coconut_typevar_A_19 = _coconut.typing.TypeVar("_coconut_typevar_A_19", infer_variance=True)  #232 (line in Coconut source)

@_coconut_tco  #233 (line in Coconut source)
def biclique(xs: _coconut.typing.Iterable[_coconut_typevar_A_19], ys: _coconut.typing.Iterable[_coconut_typevar_A_19]) -> AdjacencyMap[_coconut_typevar_A_19]:  #232 (line in Coconut source)
    """biclique :: Ord a => [a] -> [a] -> AdjacencyMap a -- with an edge from each of xs to each of ys"""  #233 (line in Coconut source)
    return _coconut_tail_call_of(connect)(vertices(xs), vertices(ys))  #234 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(biclique)  #232 (line in Coconut source)


_coconut_typevar_A_20 = _coconut.typing.TypeVar("_coconut_typevar_A_20", infer_variance=True)  #237 (line in Coconut source)

@_coconut_tco  #238 (line in Coconut source)
def star(x: _coconut_typevar_A_20, ys: _coconut.typing.Iterable[_coconut_typevar_A_20]) -> AdjacencyMap[_coconut_typevar_A_20]:  #237 (line in Coconut source)
    """star :: Ord a => a -> [a] -> AdjacencyMap a -- with an edge from x to each of ys"""  #238 (line in Coconut source)
    return _coconut_tail_call_of(stars)([(x, ys),])  #239 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(star)  #237 (line in Coconut source)


_coconut_typevar_A_21 = _coconut.typing.TypeVar("_coconut_typevar_A_21", infer_variance=True)  #242 (line in Coconut source)

@_coconut_tco  #243 (line in Coconut source)
def stars(xs: _coconut.typing.Iterable[(_coconut.typing.Tuple[_coconut_typevar_A_21, _coconut.typing.Iterable[_coconut_typevar_A_21]])]) -> AdjacencyMap[_coconut_typevar_A_21]:  #242 (line in Coconut source)
    """stars :: Ord a => [(a, [a])] -> AdjacencyMap a -- the opposite of adjacencyList"""  #243 (line in Coconut source)
    return _coconut_tail_call_of(fromAdjacencySets)(((x, frozenset(ys)) for x, ys in xs))  #244 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(stars)  #242 (line in Coconut source)


def _tree_edges(trees: _coconut.typing.Sequence[Node[T.Any]]) -> _coconut.typing.Iterable[(_coconut.typing.Tuple[T.Any, T.List[T.Any]])]:  #247 (line in Coconut source)
    """Every node of these trees, with what's right below it, however deep they are."""  #248 (line in Coconut source)
    return (map)(  #249 (line in Coconut source)
        lambda t: (t.rootLabel, [below.rootLabel for below in t.subForest]),  #250 (line in Coconut source)
        flatten(takewhile(bool, iterate(lambda level: [t for above in level for t in above.subForest], trees))))  #249 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_tree_edges)  #247 (line in Coconut source)


_coconut_typevar_A_22 = _coconut.typing.TypeVar("_coconut_typevar_A_22", infer_variance=True)  #254 (line in Coconut source)

@_coconut_tco  #255 (line in Coconut source)
def tree(t: Node[_coconut_typevar_A_22]) -> AdjacencyMap[_coconut_typevar_A_22]:  #254 (line in Coconut source)
    """tree :: Ord a => Tree a -> AdjacencyMap a"""  #255 (line in Coconut source)
    return _coconut_tail_call_of(forest)([t,])  #256 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tree)  #254 (line in Coconut source)


_coconut_typevar_A_23 = _coconut.typing.TypeVar("_coconut_typevar_A_23", infer_variance=True)  #259 (line in Coconut source)

@_coconut_tco  #260 (line in Coconut source)
def forest(trees: _coconut.typing.Iterable[Node[_coconut_typevar_A_23]]) -> AdjacencyMap[_coconut_typevar_A_23]:  #259 (line in Coconut source)
    """forest :: Ord a => Forest a -> AdjacencyMap a"""  #260 (line in Coconut source)
    return _coconut_tail_call_of(stars)(_tree_edges(list(trees)))  #261 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forest)  #259 (line in Coconut source)


_coconut_typevar_G_3 = _coconut.typing.TypeVar("_coconut_typevar_G_3", bound='AdjacencyMap[T.Any]', infer_variance=True)  #264 (line in Coconut source)

@_coconut_tco  #265 (line in Coconut source)
def removeVertex(x: T.Any, g: _coconut_typevar_G_3) -> _coconut_typevar_G_3:  #264 (line in Coconut source)
    """removeVertex :: Ord a => a -> AdjacencyMap a -> AdjacencyMap a"""  #265 (line in Coconut source)
    return _coconut_tail_call_of(_like)(g, {v: vs - _coconut.frozenset([x]) for v, vs in g.adjacencyMap.items() if v != x})  #266 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(removeVertex)  #264 (line in Coconut source)


_coconut_typevar_G_4 = _coconut.typing.TypeVar("_coconut_typevar_G_4", bound='AdjacencyMap[T.Any]', infer_variance=True)  #269 (line in Coconut source)

@_coconut_tco  #270 (line in Coconut source)
def removeEdge(x: T.Any, y: T.Any, g: _coconut_typevar_G_4) -> _coconut_typevar_G_4:  #269 (line in Coconut source)
    """removeEdge :: Ord a => a -> a -> AdjacencyMap a -> AdjacencyMap a"""  #270 (line in Coconut source)
    if x in g.adjacencyMap:  #271 (line in Coconut source)
        return _coconut_tail_call_of(_like)(g, g.adjacencyMap | {x: postSet(x, g) - _coconut.frozenset([y])})  #271 (line in Coconut source)
    return g  #271 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(removeEdge)  #269 (line in Coconut source)


_coconut_typevar_G_5 = _coconut.typing.TypeVar("_coconut_typevar_G_5", bound='AdjacencyMap[T.Any]', infer_variance=True)  #274 (line in Coconut source)

@_coconut_tco  #275 (line in Coconut source)
def replaceVertex(x: T.Any, y: T.Any, g: _coconut_typevar_G_5) -> _coconut_typevar_G_5:  #274 (line in Coconut source)
    """replaceVertex :: Ord a => a -> a -> AdjacencyMap a -> AdjacencyMap a -- x by y"""  #275 (line in Coconut source)
    return _coconut_tail_call_of(mergeVertices)((_coconut_complex_partial(_coconut.operator.eq, {1: x}, 2, ())), y, g)  #276 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(replaceVertex)  #274 (line in Coconut source)


_coconut_typevar_G_6 = _coconut.typing.TypeVar("_coconut_typevar_G_6", bound='AdjacencyMap[T.Any]', infer_variance=True)  #279 (line in Coconut source)

@_coconut_tco  #280 (line in Coconut source)
def mergeVertices(pred: _coconut.typing.Callable[[T.Any], bool], y: T.Any, g: _coconut_typevar_G_6) -> _coconut_typevar_G_6:  #279 (line in Coconut source)
    """mergeVertices :: Ord a => (a -> Bool) -> a -> AdjacencyMap a -> AdjacencyMap a -- those that satisfy it into y"""  #280 (line in Coconut source)
    return _coconut_tail_call_of(_mapped)(lambda x: y if pred(x) else x, g)  #281 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mergeVertices)  #279 (line in Coconut source)


_coconut_typevar_G_7 = _coconut.typing.TypeVar("_coconut_typevar_G_7", bound='AdjacencyMap[T.Any]', infer_variance=True)  #284 (line in Coconut source)

@_coconut_tco  #285 (line in Coconut source)
def transpose(g: _coconut_typevar_G_7) -> _coconut_typevar_G_7:  #284 (line in Coconut source)
    """transpose :: Ord a => AdjacencyMap a -> AdjacencyMap a -- with every edge the other way"""  #285 (line in Coconut source)
    return _coconut_tail_call_of(_like)(g, frozendict.fromkeys(g.adjacencyMap, _coconut.frozenset()) | {  #286 (line in Coconut source)
        y: frozenset(xs)  #287 (line in Coconut source)
        for y,  #288 (line in Coconut source)
        xs in collectby(  #289 (line in Coconut source)
            _coconut.operator.itemgetter((1)), ((x, y) for x, ys in g.adjacencyMap.items() for y in ys), _coconut.operator.itemgetter((0))  #290 (line in Coconut source)
        ).items()})  #291 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(transpose)  #284 (line in Coconut source)


_coconut_typevar_G_8 = _coconut.typing.TypeVar("_coconut_typevar_G_8", bound='AdjacencyMap[T.Any]', infer_variance=True)  #295 (line in Coconut source)

@_coconut_tco  #296 (line in Coconut source)
def _mapped(func: _coconut.typing.Callable[[T.Any], T.Any], g: _coconut_typevar_G_8) -> _coconut_typevar_G_8:  #295 (line in Coconut source)
    return _coconut_tail_call_of(_like)(g, _grouped(((func(x), _coconut.frozenset([*map(func, ys)])) for x, ys in g.adjacencyMap.items())))  #296 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_mapped)  #295 (line in Coconut source)


_coconut_typevar_A_24 = _coconut.typing.TypeVar("_coconut_typevar_A_24", infer_variance=True)  #299 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #299 (line in Coconut source)

@_coconut_tco  #300 (line in Coconut source)
def gmap(func: _coconut.typing.Callable[[_coconut_typevar_A_24], _coconut_typevar_B_1], g: AdjacencyMap[_coconut_typevar_A_24]) -> AdjacencyMap[_coconut_typevar_B_1]:  #299 (line in Coconut source)
    """gmap :: (Ord a, Ord b) => (a -> b) -> AdjacencyMap a -> AdjacencyMap b"""  #300 (line in Coconut source)
    return _coconut_tail_call_of(_mapped)(func, g)  # type: ignore  #301 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(gmap)  #299 (line in Coconut source)


_coconut_typevar_G_9 = _coconut.typing.TypeVar("_coconut_typevar_G_9", bound='AdjacencyMap[T.Any]', infer_variance=True)  #304 (line in Coconut source)

@_coconut_tco  #305 (line in Coconut source)
def induce(pred: _coconut.typing.Callable[[T.Any], bool], g: _coconut_typevar_G_9) -> _coconut_typevar_G_9:  #304 (line in Coconut source)
    """induce :: (a -> Bool) -> AdjacencyMap a -> AdjacencyMap a -- only the vertices that satisfy it"""  #305 (line in Coconut source)
    return _coconut_tail_call_of(_like)(g, {x: _coconut.frozenset([*filter(pred, ys)]) for x, ys in g.adjacencyMap.items() if pred(x)})  #306 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(induce)  #304 (line in Coconut source)


_coconut_typevar_A_25 = _coconut.typing.TypeVar("_coconut_typevar_A_25", infer_variance=True)  #309 (line in Coconut source)

@_coconut_tco  #310 (line in Coconut source)
def induceJust(g: AdjacencyMap[Maybe[_coconut_typevar_A_25]]) -> AdjacencyMap[_coconut_typevar_A_25]:  #309 (line in Coconut source)
    """induceJust :: Ord a => AdjacencyMap (Maybe a) -> AdjacencyMap a"""  #310 (line in Coconut source)
    return _coconut_tail_call_of(gmap)(((lambda _coconut_obj: _coconut_obj.x) if TYPE_CHECKING else _coconut.operator.attrgetter("x")), induce(_coconut_complex_partial(isinstance, {1: Just}, 2, ()), g))  # type: ignore  #311 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(induceJust)  #309 (line in Coconut source)


_coconut_typevar_G_10 = _coconut.typing.TypeVar("_coconut_typevar_G_10", bound='AdjacencyMap[T.Any]', infer_variance=True)  #314 (line in Coconut source)

@_coconut_tco  #318 (line in Coconut source)
def compose(x: _coconut_typevar_G_10, y: _coconut_typevar_G_10) -> _coconut_typevar_G_10:  #314 (line in Coconut source)
    """
    compose :: Ord a => AdjacencyMap a -> AdjacencyMap a -> AdjacencyMap a
    -- an edge from u to w for each from u to v in x and from v to w in y
    """  #318 (line in Coconut source)
    found = [  #319 (line in Coconut source)
        (u, frozenset().union(*(postSet(v, y) for v in vs)))  #320 (line in Coconut source)
        for u, vs in x.adjacencyMap.items()]  #321 (line in Coconut source)
    return _coconut_tail_call_of(_like)(x, fromAdjacencySets(((u, ws) for u, ws in found if ws)).adjacencyMap)  #323 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(compose)  #314 (line in Coconut source)


_coconut_typevar_A_26 = _coconut.typing.TypeVar("_coconut_typevar_A_26", infer_variance=True)  #326 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #326 (line in Coconut source)

@_coconut_tco  #330 (line in Coconut source)
def box(x: AdjacencyMap[_coconut_typevar_A_26], y: AdjacencyMap[_coconut_typevar_B_2]) -> AdjacencyMap[(_coconut.typing.Tuple[_coconut_typevar_A_26, _coconut_typevar_B_2])]:  #326 (line in Coconut source)
    """
    box :: (Ord a, Ord b) => AdjacencyMap a -> AdjacencyMap b -> AdjacencyMap (a, b)
    -- their Cartesian product, so a box of two paths is a grid
    """  #330 (line in Coconut source)
    return _coconut_tail_call_of(_like)(x, {(a, b): _coconut.frozenset([*((a_, b) for a_ in as_)]) | _coconut.frozenset([*((a, b_) for b_ in bs)]) for a, as_ in x.adjacencyMap.items() for b, bs in y.adjacencyMap.items()})  # type: ignore  #331 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(box)  #326 (line in Coconut source)


_coconut_typevar_G_11 = _coconut.typing.TypeVar("_coconut_typevar_G_11", bound='AdjacencyMap[T.Any]', infer_variance=True)  #337 (line in Coconut source)

@_coconut_tco  #338 (line in Coconut source)
def closure(g: _coconut_typevar_G_11) -> _coconut_typevar_G_11:  #337 (line in Coconut source)
    """closure :: Ord a => AdjacencyMap a -> AdjacencyMap a -- both reflexive and transitive"""  #338 (line in Coconut source)
    return _coconut_tail_call_of(reflexiveClosure)(transitiveClosure(g))  #339 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(closure)  #337 (line in Coconut source)


_coconut_typevar_G_12 = _coconut.typing.TypeVar("_coconut_typevar_G_12", bound='AdjacencyMap[T.Any]', infer_variance=True)  #342 (line in Coconut source)

@_coconut_tco  #343 (line in Coconut source)
def reflexiveClosure(g: _coconut_typevar_G_12) -> _coconut_typevar_G_12:  #342 (line in Coconut source)
    """reflexiveClosure :: Ord a => AdjacencyMap a -> AdjacencyMap a -- with an edge from every vertex to itself"""  #343 (line in Coconut source)
    return _coconut_tail_call_of(_like)(g, {x: ys | _coconut.frozenset([x]) for x, ys in g.adjacencyMap.items()})  #344 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(reflexiveClosure)  #342 (line in Coconut source)


_coconut_typevar_G_13 = _coconut.typing.TypeVar("_coconut_typevar_G_13", bound='AdjacencyMap[T.Any]', infer_variance=True)  #347 (line in Coconut source)

@_coconut_tco  #348 (line in Coconut source)
def symmetricClosure(g: _coconut_typevar_G_13) -> _coconut_typevar_G_13:  #347 (line in Coconut source)
    """symmetricClosure :: Ord a => AdjacencyMap a -> AdjacencyMap a -- with every edge in both directions"""  #348 (line in Coconut source)
    return _coconut_tail_call_of(overlay)(g, transpose(g))  #349 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(symmetricClosure)  #347 (line in Coconut source)


_coconut_typevar_A_27 = _coconut.typing.TypeVar("_coconut_typevar_A_27", infer_variance=True)  #352 (line in Coconut source)

@_coconut_tco  #357 (line in Coconut source)
def _reached(  #352 (line in Coconut source)
    g: AdjacencyMap[_coconut_typevar_A_27],  #353 (line in Coconut source)
    found: T.FrozenSet[_coconut_typevar_A_27],  #354 (line in Coconut source)
    new: T.FrozenSet[_coconut_typevar_A_27]  #355 (line in Coconut source)
    ) -> T.FrozenSet[_coconut_typevar_A_27]:  #356 (line in Coconut source)
    """Everything that there's a path to, going on from what's new."""  #357 (line in Coconut source)
    if not new:  #358 (line in Coconut source)
        return found  #359 (line in Coconut source)
    return _coconut_tail_call_of(_reached)(  #360 (line in Coconut source)
        g,  #361 (line in Coconut source)
        found | new,  #362 (line in Coconut source)
        frozenset().union(*(g.adjacencyMap[x] for x in new)) - found - new)  #363 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_reached)  #352 (line in Coconut source)


_coconut_typevar_G_14 = _coconut.typing.TypeVar("_coconut_typevar_G_14", bound='AdjacencyMap[T.Any]', infer_variance=True)  #367 (line in Coconut source)

@_coconut_tco  #368 (line in Coconut source)
def transitiveClosure(g: _coconut_typevar_G_14) -> _coconut_typevar_G_14:  #367 (line in Coconut source)
    """transitiveClosure :: Ord a => AdjacencyMap a -> AdjacencyMap a -- with an edge wherever there's a path"""  #368 (line in Coconut source)
    return _coconut_tail_call_of(_like)(g, {x: _reached(g, _coconut.frozenset(), ys) for x, ys in g.adjacencyMap.items()})  #369 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(transitiveClosure)  #367 (line in Coconut source)


def consistent(g: AdjacencyMap[T.Any]) -> bool:  #372 (line in Coconut source)
    """
    consistent :: Ord a => AdjacencyMap a -> Bool
    -- whether every vertex that has an edge to it is a vertex, as is always so
    """  #376 (line in Coconut source)
    return _in_edges(g) <= vertexSet(g)  #377 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(consistent)  #372 (line in Coconut source)


__all__ = [  #380 (line in Coconut source)
    "AdjacencyMap",  #381 (line in Coconut source)
    "empty",  #382 (line in Coconut source)
    "vertex",  #383 (line in Coconut source)
    "edge",  #384 (line in Coconut source)
    "overlay",  #385 (line in Coconut source)
    "connect",  #386 (line in Coconut source)
    "vertices",  #387 (line in Coconut source)
    "edges",  #388 (line in Coconut source)
    "overlays",  #389 (line in Coconut source)
    "connects",  #390 (line in Coconut source)
    "fromAdjacencySets",  #391 (line in Coconut source)
    "isSubgraphOf",  #392 (line in Coconut source)
    "isEmpty",  #393 (line in Coconut source)
    "hasVertex",  #394 (line in Coconut source)
    "hasEdge",  #395 (line in Coconut source)
    "vertexCount",  #396 (line in Coconut source)
    "edgeCount",  #397 (line in Coconut source)
    "vertexList",  #398 (line in Coconut source)
    "edgeList",  #399 (line in Coconut source)
    "adjacencyList",  #400 (line in Coconut source)
    "vertexSet",  #401 (line in Coconut source)
    "edgeSet",  #402 (line in Coconut source)
    "preSet",  #403 (line in Coconut source)
    "postSet",  #404 (line in Coconut source)
    "path",  #405 (line in Coconut source)
    "circuit",  #406 (line in Coconut source)
    "clique",  #407 (line in Coconut source)
    "biclique",  #408 (line in Coconut source)
    "star",  #409 (line in Coconut source)
    "stars",  #410 (line in Coconut source)
    "tree",  #411 (line in Coconut source)
    "forest",  #412 (line in Coconut source)
    "removeVertex",  #413 (line in Coconut source)
    "removeEdge",  #414 (line in Coconut source)
    "replaceVertex",  #415 (line in Coconut source)
    "mergeVertices",  #416 (line in Coconut source)
    "transpose",  #417 (line in Coconut source)
    "gmap",  #418 (line in Coconut source)
    "induce",  #419 (line in Coconut source)
    "induceJust",  #420 (line in Coconut source)
    "compose",  #421 (line in Coconut source)
    "box",  #422 (line in Coconut source)
    "closure",  #423 (line in Coconut source)
    "reflexiveClosure",  #424 (line in Coconut source)
    "symmetricClosure",  #425 (line in Coconut source)
    "transitiveClosure",  #426 (line in Coconut source)
    "consistent"]  #427 (line in Coconut source)
