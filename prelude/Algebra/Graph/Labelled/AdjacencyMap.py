#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x5984e9a2

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../../prelude-source/Algebra/Graph/Labelled/AdjacencyMap.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Algebra.Graph.Labelled.AdjacencyMap (from the algebraic-graphs package):
graphs whose edges have labels, as maps from each vertex to the labels of its
edges to others.

    network = edges([(distance(4), "a", "b"), (distance(1), "b", "c"), (distance(9), "a", "c")])
    edgeLabel("a", "c", closure(network)) == distance(5)

Labels are values of a Monoid, such as those of Algebra.Graph.Label. There's
no edge where the label is mempty, and the labels of two edges between the
same vertices are combined.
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



if TYPE_CHECKING:  #14 (line in Coconut source)
    import typing as T  #14 (line in Coconut source)
else:  #14 (line in Coconut source)
    try:  #14 (line in Coconut source)
        T = _coconut.typing  #14 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #14 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #14 (line in Coconut source)

from prelude.base.classes import Polymorphic  #16 (line in Coconut source)
from prelude.base.classes import asTypeOf  #16 (line in Coconut source)
from prelude.base.classes import mappend  #16 (line in Coconut source)
from prelude.base.classes import mempty  #16 (line in Coconut source)
from prelude.base.types import Just  #17 (line in Coconut source)
from prelude.base.types import Maybe  #17 (line in Coconut source)
from prelude.Algebra.Graph.Internal import Algebraic  #18 (line in Coconut source)
from prelude.Algebra.Graph.Internal import ordered  #18 (line in Coconut source)
from prelude.Algebra.Graph.Internal import showGraph  #18 (line in Coconut source)
from prelude.Algebra.Graph.Label import one  #19 (line in Coconut source)
from prelude.Algebra.Graph.Label import star  #19 (line in Coconut source)
from prelude.Algebra.Graph.Label import times  #19 (line in Coconut source)
import prelude.Algebra.Graph.AdjacencyMap as _AM  #20 (line in Coconut source)


if TYPE_CHECKING:  #23 (line in Coconut source)
    _Labels = _coconut.TypeAliasType("_Labels", 'T.Mapping[T.Any, T.Mapping[T.Any, T.Any]]')  # type: _coconut.typing.TypeAlias  #23 (line in Coconut source)
else:  #23 (line in Coconut source)
    _Labels = _coconut_type_alias('_Labels', 'T.Mapping[T.Any, T.Mapping[T.Any, T.Any]]', _coconut.globals())  #23 (line in Coconut source)



_coconut_typevar_E_0 = _coconut.typing.TypeVar("_coconut_typevar_E_0", infer_variance=True)  #27 (line in Coconut source)
_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #27 (line in Coconut source)
if TYPE_CHECKING:  #27 (line in Coconut source)
    class _coconut_data_fields_AdjacencyMap(_coconut.typing.Tuple['frozendict[_coconut_typevar_A_0, frozendict[_coconut_typevar_A_0, _coconut_typevar_E_0]]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_E_0, _coconut_typevar_A_0]):  #27 (line in Coconut source)
        __match_args__ = ('adjacencyMap',)  #27 (line in Coconut source)
        def __new__(cls, adjacencyMap: 'frozendict[_coconut_typevar_A_0, frozendict[_coconut_typevar_A_0, _coconut_typevar_E_0]]'):  #27 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #27 (line in Coconut source)
        @_coconut.property  #27 (line in Coconut source)
        def adjacencyMap(self) -> 'frozendict[_coconut_typevar_A_0, frozendict[_coconut_typevar_A_0, _coconut_typevar_E_0]]':  #27 (line in Coconut source)
            raise _coconut.NotImplementedError()  #27 (line in Coconut source)
else:  #27 (line in Coconut source)
    class _coconut_data_fields_AdjacencyMap(_coconut.NamedTuple("AdjacencyMap", [("adjacencyMap", 'frozendict[_coconut_typevar_A_0, frozendict[_coconut_typevar_A_0, _coconut_typevar_E_0]]')]), _coconut.typing.Generic[_coconut_typevar_E_0, _coconut_typevar_A_0]):  #27 (line in Coconut source)
        __slots__ = ()  #27 (line in Coconut source)
@ordered  #26 (line in Coconut source)
class AdjacencyMap(_coconut_data_fields_AdjacencyMap[_coconut_typevar_E_0, _coconut_typevar_A_0], Algebraic, _coconut.typing.Generic[_coconut_typevar_E_0, _coconut_typevar_A_0]):  #27 (line in Coconut source)
    """
    newtype AdjacencyMap e a = AM {adjacencyMap :: Map a (Map a e)}
    """  #30 (line in Coconut source)
    __slots__ = ()  #27 (line in Coconut source)
    _coconut_is_data = True  #27 (line in Coconut source)
    __match_args__ = ('adjacencyMap',)  #27 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #27 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #27 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #27 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #27 (line in Coconut source)
    def __eq__(self, other):  #27 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #27 (line in Coconut source)
    def __hash__(self):  #27 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #27 (line in Coconut source)
    if not TYPE_CHECKING:  #27 (line in Coconut source)
        adjacencyMap: frozendict[_coconut_typevar_A_0, frozendict[_coconut_typevar_A_0, _coconut_typevar_E_0]]  #27 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #27 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #27 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #27 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #27 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #27 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #27 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (adjacencyMap,) = _coconut.data_field_getters(1)  #27 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #27 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #27 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #27 (line in Coconut source)
        __iter_getitem__ = None  #27 (line in Coconut source)

    @_coconut_tco  #31 (line in Coconut source)
    def __overlay__(self, other: T.Any) -> T.Any:  #31 (line in Coconut source)
        return _coconut_tail_call_of(overlay)(self, other)  #31 (line in Coconut source)


    @_coconut_tco  #33 (line in Coconut source)
    def __connect__(self, other: T.Any) -> T.Any:  #33 (line in Coconut source)
        return _coconut_tail_call_of(connect)(one, self, other)  #33 (line in Coconut source)


    @staticmethod  #35 (line in Coconut source)
    @_coconut_tco  #36 (line in Coconut source)
    def __vertex__(x: T.Any) -> T.Any:  #36 (line in Coconut source)
        return _coconut_tail_call_of(vertex)(x)  #36 (line in Coconut source)


    @staticmethod  #38 (line in Coconut source)
    def __mempty__() -> T.Any:  #39 (line in Coconut source)
        return empty  #39 (line in Coconut source)


    @_coconut_tco  #41 (line in Coconut source)
    def __toAdjacencyMap__(self) -> T.Any:  #41 (line in Coconut source)
        return _coconut_tail_call_of(skeleton)(self)  #41 (line in Coconut source)


    def __orderKey__(self) -> T.Any:  #43 (line in Coconut source)
        return (skeleton(self).__orderKey__(), [e for e, _, _ in edgeList(self)])  #44 (line in Coconut source)


    @_coconut_tco  #47 (line in Coconut source)
    def __showsPrec__(self, d: int) -> (_coconut.typing.Callable[[str], str]):  #47 (line in Coconut source)
        return _coconut_tail_call_of(showGraph)(  #48 (line in Coconut source)
            d,  #49 (line in Coconut source)
            ("vertex", "vertices", "edge", "edges"),  #50 (line in Coconut source)
            (vertexList(self), edgeList(self), _AM._in_edges(skeleton(self))))  #51 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('adjacencyMap',))  #48 (line in Coconut source)

def _is_zero(e: T.Any) -> bool:  #55 (line in Coconut source)
    return e == (  #55 (line in Coconut source)
        mempty if (isinstance)(e, Polymorphic) else (asTypeOf)(mempty, e))  #56 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_zero)  #55 (line in Coconut source)


@_coconut_tco  #60 (line in Coconut source)
def _graph(labels: _Labels) -> AdjacencyMap[T.Any, T.Any]:  #60 (line in Coconut source)
    """A graph without the edges whose label is zero."""  #61 (line in Coconut source)
    return _coconut_tail_call_of(AdjacencyMap)(frozendict({  #62 (line in Coconut source)
        x: frozendict({y: e for y, e in ys.items() if not _is_zero(e)})  #63 (line in Coconut source)
        for x, ys in labels.items()}))  #64 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_graph)  #60 (line in Coconut source)


def _combined(pairs: _coconut.typing.Iterable[(_coconut.typing.Tuple[T.Any, T.Any])]) -> T.Mapping[T.Any, T.Any]:  #68 (line in Coconut source)
    """A map of these, with the labels of the same vertex combined."""  #69 (line in Coconut source)
    return collectby(_coconut.operator.itemgetter((0)), pairs, _coconut.operator.itemgetter((1)), reduce_func=mappend)  #70 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_combined)  #68 (line in Coconut source)


def _united(maps: _coconut.typing.Iterable[(_coconut.typing.Tuple[T.Any, T.Mapping[T.Any, T.Any]])]) -> _Labels:  #73 (line in Coconut source)
    return {  #74 (line in Coconut source)
        x: _combined(flatten(found))  #75 (line in Coconut source)
        for x, found in collectby(_coconut.operator.itemgetter((0)), maps, _coconut_base_compose(_coconut.operator.itemgetter((1)), (((lambda _coconut_obj: _coconut_obj.items()) if TYPE_CHECKING else _coconut.operator.methodcaller("items")), 0, False))).items()}  #76 (line in Coconut source)


#: empty :: AdjacencyMap e a
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_united)  #73 (line in Coconut source)


empty: AdjacencyMap[T.Any, T.Any] = AdjacencyMap(_coconut_frozendict())  #81 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #81 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #84 (line in Coconut source)

@_coconut_tco  #85 (line in Coconut source)
def vertex(x: _coconut_typevar_A_1) -> AdjacencyMap[T.Any, _coconut_typevar_A_1]:  #84 (line in Coconut source)
    """vertex :: a -> AdjacencyMap e a"""  #85 (line in Coconut source)
    return _coconut_tail_call_of(vertices)([x,])  #86 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vertex)  #84 (line in Coconut source)


_coconut_typevar_E_1 = _coconut.typing.TypeVar("_coconut_typevar_E_1", infer_variance=True)  #89 (line in Coconut source)
_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #89 (line in Coconut source)

@_coconut_tco  #90 (line in Coconut source)
def edge(e: _coconut_typevar_E_1, x: _coconut_typevar_A_2, y: _coconut_typevar_A_2) -> AdjacencyMap[_coconut_typevar_E_1, _coconut_typevar_A_2]:  #89 (line in Coconut source)
    """edge :: (Eq e, Monoid e, Ord a) => e -> a -> a -> AdjacencyMap e a"""  #90 (line in Coconut source)
    return _coconut_tail_call_of(edges)([(e, x, y),])  #91 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(edge)  #89 (line in Coconut source)


_coconut_typevar_E_2 = _coconut.typing.TypeVar("_coconut_typevar_E_2", infer_variance=True)  #94 (line in Coconut source)
_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #94 (line in Coconut source)

@_coconut_tco  #95 (line in Coconut source)
def overlay(x: AdjacencyMap[_coconut_typevar_E_2, _coconut_typevar_A_3], y: AdjacencyMap[_coconut_typevar_E_2, _coconut_typevar_A_3]) -> AdjacencyMap[_coconut_typevar_E_2, _coconut_typevar_A_3]:  #94 (line in Coconut source)
    """overlay :: (Eq e, Monoid e, Ord a) => AdjacencyMap e a -> AdjacencyMap e a -> AdjacencyMap e a"""  #95 (line in Coconut source)
    return _coconut_tail_call_of(overlays)([x, y])  #96 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(overlay)  #94 (line in Coconut source)


_coconut_typevar_E_3 = _coconut.typing.TypeVar("_coconut_typevar_E_3", infer_variance=True)  #99 (line in Coconut source)
_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #99 (line in Coconut source)

@_coconut_tco  #107 (line in Coconut source)
def connect(  #99 (line in Coconut source)
    e: _coconut_typevar_E_3,  #100 (line in Coconut source)
    x: AdjacencyMap[_coconut_typevar_E_3, _coconut_typevar_A_4],  #101 (line in Coconut source)
    y: AdjacencyMap[_coconut_typevar_E_3, _coconut_typevar_A_4]  #102 (line in Coconut source)
    ) -> AdjacencyMap[_coconut_typevar_E_3, _coconut_typevar_A_4]:  #103 (line in Coconut source)
    """
    connect :: (Eq e, Monoid e, Ord a) => e -> AdjacencyMap e a -> AdjacencyMap e a -> AdjacencyMap e a
    -- the overlay of both, with edges of this label from every vertex of x to every one of y
    """  #107 (line in Coconut source)
    label = (asTypeOf)(e, next(iter(_coconut_chain(_coconut_lazy_list(_coconut_func() for _coconut_func in (lambda: _labels(x), lambda: _labels(y))))), e))  #108 (line in Coconut source)
    targets = frozendict.fromkeys(y.adjacencyMap, label)  #109 (line in Coconut source)
    return _coconut_tail_call_of(overlays)([x, y, _graph(dict.fromkeys(x.adjacencyMap, targets))])  #110 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(connect)  #99 (line in Coconut source)


def _labels(g: AdjacencyMap[T.Any, T.Any]) -> T.Iterator[T.Any]:  #113 (line in Coconut source)
    return (e for ys in g.adjacencyMap.values() for e in ys.values())  #114 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_labels)  #113 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #117 (line in Coconut source)

@_coconut_tco  #118 (line in Coconut source)
def vertices(xs: _coconut.typing.Iterable[_coconut_typevar_A_5]) -> AdjacencyMap[T.Any, _coconut_typevar_A_5]:  #117 (line in Coconut source)
    """vertices :: Ord a => [a] -> AdjacencyMap e a"""  #118 (line in Coconut source)
    return _coconut_tail_call_of(AdjacencyMap)(frozendict.fromkeys(xs, _coconut_frozendict()))  #119 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vertices)  #117 (line in Coconut source)


_coconut_typevar_E_4 = _coconut.typing.TypeVar("_coconut_typevar_E_4", infer_variance=True)  #122 (line in Coconut source)
_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #122 (line in Coconut source)

@_coconut_tco  #123 (line in Coconut source)
def edges(xs: _coconut.typing.Iterable[(_coconut.typing.Tuple[_coconut_typevar_E_4, _coconut_typevar_A_6, _coconut_typevar_A_6])]) -> AdjacencyMap[_coconut_typevar_E_4, _coconut_typevar_A_6]:  #122 (line in Coconut source)
    """edges :: (Eq e, Monoid e, Ord a) => [(e, a, a)] -> AdjacencyMap e a"""  #123 (line in Coconut source)
    return _coconut_tail_call_of(fromAdjacencyMaps)(((x, {y: e}) for e, x, y in xs))  #124 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(edges)  #122 (line in Coconut source)


_coconut_typevar_E_5 = _coconut.typing.TypeVar("_coconut_typevar_E_5", infer_variance=True)  #127 (line in Coconut source)
_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #127 (line in Coconut source)

@_coconut_tco  #128 (line in Coconut source)
def overlays(graphs: _coconut.typing.Iterable[AdjacencyMap[_coconut_typevar_E_5, _coconut_typevar_A_7]]) -> AdjacencyMap[_coconut_typevar_E_5, _coconut_typevar_A_7]:  #127 (line in Coconut source)
    """overlays :: (Eq e, Monoid e, Ord a) => [AdjacencyMap e a] -> AdjacencyMap e a"""  #128 (line in Coconut source)
    return _coconut_tail_call_of(_graph)(_united(flatten((g.adjacencyMap.items() for g in graphs))))  #129 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(overlays)  #127 (line in Coconut source)


_coconut_typevar_E_6 = _coconut.typing.TypeVar("_coconut_typevar_E_6", infer_variance=True)  #132 (line in Coconut source)
_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #132 (line in Coconut source)

@_coconut_tco  #133 (line in Coconut source)
def fromAdjacencyMaps(maps: _coconut.typing.Iterable[(_coconut.typing.Tuple[_coconut_typevar_A_8, T.Mapping[_coconut_typevar_A_8, _coconut_typevar_E_6]])]) -> AdjacencyMap[_coconut_typevar_E_6, _coconut_typevar_A_8]:  #132 (line in Coconut source)
    """fromAdjacencyMaps :: (Eq e, Monoid e, Ord a) => [(a, Map a e)] -> AdjacencyMap e a"""  #133 (line in Coconut source)
    from_each = _united(maps)  #134 (line in Coconut source)
    return _coconut_tail_call_of(_graph)(dict.fromkeys(flatten(from_each.values()), _coconut_frozendict()) | dict(from_each))  #135 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromAdjacencyMaps)  #132 (line in Coconut source)


_coconut_typevar_E_7 = _coconut.typing.TypeVar("_coconut_typevar_E_7", infer_variance=True)  #138 (line in Coconut source)
_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #138 (line in Coconut source)

def isSubgraphOf(x: AdjacencyMap[_coconut_typevar_E_7, _coconut_typevar_A_9], y: AdjacencyMap[_coconut_typevar_E_7, _coconut_typevar_A_9]) -> bool:  #138 (line in Coconut source)
    """
    isSubgraphOf :: (Eq e, Monoid e, Ord a) => AdjacencyMap e a -> AdjacencyMap e a -> Bool
    -- whether putting x over y makes no difference
    """  #142 (line in Coconut source)
    return overlay(x, y) == y  #143 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isSubgraphOf)  #138 (line in Coconut source)


def isEmpty(g: AdjacencyMap[T.Any, T.Any]) -> bool:  #146 (line in Coconut source)
    """isEmpty :: AdjacencyMap e a -> Bool"""  #147 (line in Coconut source)
    return not g.adjacencyMap  #148 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isEmpty)  #146 (line in Coconut source)


def hasVertex(x: T.Any, g: AdjacencyMap[T.Any, T.Any]) -> bool:  #151 (line in Coconut source)
    """hasVertex :: Ord a => a -> AdjacencyMap e a -> Bool"""  #152 (line in Coconut source)
    return x in g.adjacencyMap  #153 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hasVertex)  #151 (line in Coconut source)


def hasEdge(x: T.Any, y: T.Any, g: AdjacencyMap[T.Any, T.Any]) -> bool:  #156 (line in Coconut source)
    """hasEdge :: Ord a => a -> a -> AdjacencyMap e a -> Bool"""  #157 (line in Coconut source)
    return y in g.adjacencyMap.get(x, _coconut_frozendict())  #158 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hasEdge)  #156 (line in Coconut source)


_coconut_typevar_E_8 = _coconut.typing.TypeVar("_coconut_typevar_E_8", infer_variance=True)  #161 (line in Coconut source)
_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #161 (line in Coconut source)

@_coconut_tco  #162 (line in Coconut source)
def edgeLabel(x: _coconut_typevar_A_10, y: _coconut_typevar_A_10, g: AdjacencyMap[_coconut_typevar_E_8, _coconut_typevar_A_10]) -> _coconut_typevar_E_8:  #161 (line in Coconut source)
    """edgeLabel :: (Monoid e, Ord a) => a -> a -> AdjacencyMap e a -> e -- mempty if there's no edge"""  #162 (line in Coconut source)
    return _coconut_tail_call_of(g.adjacencyMap.get(x, _coconut_frozendict()).get)(y, _zero_of(g))  # type: ignore  #163 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(edgeLabel)  #161 (line in Coconut source)


@_coconut_tco  #166 (line in Coconut source)
def _zero_of(g: AdjacencyMap[T.Any, T.Any]) -> T.Any:  #166 (line in Coconut source)
    return _coconut_tail_call_of((asTypeOf))(mempty, next(  #166 (line in Coconut source)
        _labels(g), mempty))  #167 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_zero_of)  #166 (line in Coconut source)


def vertexCount(g: AdjacencyMap[T.Any, T.Any]) -> int:  #171 (line in Coconut source)
    """vertexCount :: AdjacencyMap e a -> Int"""  #172 (line in Coconut source)
    return len(g.adjacencyMap)  #173 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vertexCount)  #171 (line in Coconut source)


def edgeCount(g: AdjacencyMap[T.Any, T.Any]) -> int:  #176 (line in Coconut source)
    """edgeCount :: AdjacencyMap e a -> Int"""  #177 (line in Coconut source)
    return sum(_coconut.map(len, g.adjacencyMap.values()))  #178 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(edgeCount)  #176 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #181 (line in Coconut source)

def vertexList(g: AdjacencyMap[T.Any, _coconut_typevar_A_11]) -> T.List[_coconut_typevar_A_11]:  #181 (line in Coconut source)
    """vertexList :: AdjacencyMap e a -> [a]"""  #182 (line in Coconut source)
    return sorted(g.adjacencyMap)  # type: ignore  #183 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vertexList)  #181 (line in Coconut source)


_coconut_typevar_E_9 = _coconut.typing.TypeVar("_coconut_typevar_E_9", infer_variance=True)  #186 (line in Coconut source)
_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #186 (line in Coconut source)

def edgeList(g: AdjacencyMap[_coconut_typevar_E_9, _coconut_typevar_A_12]) -> T.List[(_coconut.typing.Tuple[_coconut_typevar_E_9, _coconut_typevar_A_12, _coconut_typevar_A_12])]:  #186 (line in Coconut source)
    """edgeList :: AdjacencyMap e a -> [(e, a, a)] -- in order of their vertices"""  #187 (line in Coconut source)
    return [(ys[y], x, y) for x in vertexList(g) for ys in [g.adjacencyMap[x],] for y in sorted(ys)]  # type: ignore  #188 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(edgeList)  #186 (line in Coconut source)


_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #191 (line in Coconut source)

def vertexSet(g: AdjacencyMap[T.Any, _coconut_typevar_A_13]) -> T.FrozenSet[_coconut_typevar_A_13]:  #191 (line in Coconut source)
    """vertexSet :: AdjacencyMap e a -> Set a"""  #192 (line in Coconut source)
    return frozenset(g.adjacencyMap)  #193 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vertexSet)  #191 (line in Coconut source)


_coconut_typevar_E_10 = _coconut.typing.TypeVar("_coconut_typevar_E_10", infer_variance=True)  #196 (line in Coconut source)
_coconut_typevar_A_14 = _coconut.typing.TypeVar("_coconut_typevar_A_14", infer_variance=True)  #196 (line in Coconut source)

def edgeSet(g: AdjacencyMap[_coconut_typevar_E_10, _coconut_typevar_A_14]) -> T.FrozenSet[(_coconut.typing.Tuple[_coconut_typevar_E_10, _coconut_typevar_A_14, _coconut_typevar_A_14])]:  #196 (line in Coconut source)
    """edgeSet :: (Eq a, Eq e) => AdjacencyMap e a -> Set (e, a, a)"""  #197 (line in Coconut source)
    return frozenset(edgeList(g))  #198 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(edgeSet)  #196 (line in Coconut source)


_coconut_typevar_A_15 = _coconut.typing.TypeVar("_coconut_typevar_A_15", infer_variance=True)  #201 (line in Coconut source)

def preSet(x: _coconut_typevar_A_15, g: AdjacencyMap[T.Any, _coconut_typevar_A_15]) -> T.FrozenSet[_coconut_typevar_A_15]:  #201 (line in Coconut source)
    """preSet :: Ord a => a -> AdjacencyMap e a -> Set a"""  #202 (line in Coconut source)
    return frozenset((v for v, vs in g.adjacencyMap.items() if x in vs))  #203 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(preSet)  #201 (line in Coconut source)


_coconut_typevar_A_16 = _coconut.typing.TypeVar("_coconut_typevar_A_16", infer_variance=True)  #206 (line in Coconut source)

def postSet(x: _coconut_typevar_A_16, g: AdjacencyMap[T.Any, _coconut_typevar_A_16]) -> T.FrozenSet[_coconut_typevar_A_16]:  #206 (line in Coconut source)
    """postSet :: Ord a => a -> AdjacencyMap e a -> Set a"""  #207 (line in Coconut source)
    return frozenset(g.adjacencyMap.get(x, _coconut_frozendict()))  #208 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(postSet)  #206 (line in Coconut source)


_coconut_typevar_A_17 = _coconut.typing.TypeVar("_coconut_typevar_A_17", infer_variance=True)  #211 (line in Coconut source)

@_coconut_tco  #212 (line in Coconut source)
def skeleton(g: AdjacencyMap[T.Any, _coconut_typevar_A_17]) -> _AM.AdjacencyMap[_coconut_typevar_A_17]:  #211 (line in Coconut source)
    """skeleton :: Ord a => AdjacencyMap e a -> AM.AdjacencyMap a -- without the labels"""  #212 (line in Coconut source)
    return _coconut_tail_call_of(_AM.AdjacencyMap)(frozendict({x: frozenset(ys) for x, ys in g.adjacencyMap.items()}))  #213 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(skeleton)  #211 (line in Coconut source)


_coconut_typevar_E_11 = _coconut.typing.TypeVar("_coconut_typevar_E_11", infer_variance=True)  #216 (line in Coconut source)
_coconut_typevar_A_18 = _coconut.typing.TypeVar("_coconut_typevar_A_18", infer_variance=True)  #216 (line in Coconut source)

@_coconut_tco  #217 (line in Coconut source)
def removeVertex(x: _coconut_typevar_A_18, g: AdjacencyMap[_coconut_typevar_E_11, _coconut_typevar_A_18]) -> AdjacencyMap[_coconut_typevar_E_11, _coconut_typevar_A_18]:  #216 (line in Coconut source)
    """removeVertex :: Ord a => a -> AdjacencyMap e a -> AdjacencyMap e a"""  #217 (line in Coconut source)
    return _coconut_tail_call_of(induce)((_coconut_complex_partial(_coconut.operator.ne, {1: x}, 2, ())), g)  #218 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(removeVertex)  #216 (line in Coconut source)


_coconut_typevar_E_12 = _coconut.typing.TypeVar("_coconut_typevar_E_12", infer_variance=True)  #221 (line in Coconut source)
_coconut_typevar_A_19 = _coconut.typing.TypeVar("_coconut_typevar_A_19", infer_variance=True)  #221 (line in Coconut source)

@_coconut_tco  #222 (line in Coconut source)
def removeEdge(x: _coconut_typevar_A_19, y: _coconut_typevar_A_19, g: AdjacencyMap[_coconut_typevar_E_12, _coconut_typevar_A_19]) -> AdjacencyMap[_coconut_typevar_E_12, _coconut_typevar_A_19]:  #221 (line in Coconut source)
    """removeEdge :: Ord a => a -> a -> AdjacencyMap e a -> AdjacencyMap e a"""  #222 (line in Coconut source)
    if hasVertex(x, g):  #225 (line in Coconut source)
        return _coconut_tail_call_of(AdjacencyMap)(g.adjacencyMap | {  #223 (line in Coconut source)
            x: frozendict({z: e for z, e in g.adjacencyMap[x].items() if z != y})})  #224 (line in Coconut source)
    return g  #225 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(removeEdge)  #221 (line in Coconut source)


_coconut_typevar_E_13 = _coconut.typing.TypeVar("_coconut_typevar_E_13", infer_variance=True)  #228 (line in Coconut source)
_coconut_typevar_A_20 = _coconut.typing.TypeVar("_coconut_typevar_A_20", infer_variance=True)  #228 (line in Coconut source)

@_coconut_tco  #229 (line in Coconut source)
def replaceVertex(x: _coconut_typevar_A_20, y: _coconut_typevar_A_20, g: AdjacencyMap[_coconut_typevar_E_13, _coconut_typevar_A_20]) -> AdjacencyMap[_coconut_typevar_E_13, _coconut_typevar_A_20]:  #228 (line in Coconut source)
    """replaceVertex :: (Eq e, Monoid e, Ord a) => a -> a -> AdjacencyMap e a -> AdjacencyMap e a"""  #229 (line in Coconut source)
    return _coconut_tail_call_of(gmap)(lambda v: y if v == x else v, g)  #230 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(replaceVertex)  #228 (line in Coconut source)


_coconut_typevar_E_14 = _coconut.typing.TypeVar("_coconut_typevar_E_14", infer_variance=True)  #233 (line in Coconut source)
_coconut_typevar_A_21 = _coconut.typing.TypeVar("_coconut_typevar_A_21", infer_variance=True)  #233 (line in Coconut source)

@_coconut_tco  #234 (line in Coconut source)
def replaceEdge(e: _coconut_typevar_E_14, x: _coconut_typevar_A_21, y: _coconut_typevar_A_21, g: AdjacencyMap[_coconut_typevar_E_14, _coconut_typevar_A_21]) -> AdjacencyMap[_coconut_typevar_E_14, _coconut_typevar_A_21]:  #233 (line in Coconut source)
    """replaceEdge :: (Eq e, Monoid e, Ord a) => e -> a -> a -> AdjacencyMap e a -> AdjacencyMap e a"""  #234 (line in Coconut source)
    return _coconut_tail_call_of(overlay)(edge(e, x, y), removeEdge(x, y, g))  #235 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(replaceEdge)  #233 (line in Coconut source)


_coconut_typevar_E_15 = _coconut.typing.TypeVar("_coconut_typevar_E_15", infer_variance=True)  #238 (line in Coconut source)
_coconut_typevar_A_22 = _coconut.typing.TypeVar("_coconut_typevar_A_22", infer_variance=True)  #238 (line in Coconut source)

@_coconut_tco  #239 (line in Coconut source)
def transpose(g: AdjacencyMap[_coconut_typevar_E_15, _coconut_typevar_A_22]) -> AdjacencyMap[_coconut_typevar_E_15, _coconut_typevar_A_22]:  #238 (line in Coconut source)
    """transpose :: (Monoid e, Ord a) => AdjacencyMap e a -> AdjacencyMap e a"""  #239 (line in Coconut source)
    return _coconut_tail_call_of(overlay)(vertices(g.adjacencyMap), edges(((e, y, x) for e, x, y in edgeList(g))))  #240 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(transpose)  #238 (line in Coconut source)


_coconut_typevar_E_16 = _coconut.typing.TypeVar("_coconut_typevar_E_16", infer_variance=True)  #243 (line in Coconut source)
_coconut_typevar_A_23 = _coconut.typing.TypeVar("_coconut_typevar_A_23", infer_variance=True)  #243 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #243 (line in Coconut source)

@_coconut_tco  #244 (line in Coconut source)
def gmap(func: _coconut.typing.Callable[[_coconut_typevar_A_23], _coconut_typevar_B_0], g: AdjacencyMap[_coconut_typevar_E_16, _coconut_typevar_A_23]) -> AdjacencyMap[_coconut_typevar_E_16, _coconut_typevar_B_0]:  #243 (line in Coconut source)
    """gmap :: (Eq e, Monoid e, Ord a, Ord b) => (a -> b) -> AdjacencyMap e a -> AdjacencyMap e b"""  #244 (line in Coconut source)
    return _coconut_tail_call_of(_graph)(_united(((func(x), _combined(((func(y), ys[y]) for y in sorted(ys)))) for x in vertexList(g) for ys in [g.adjacencyMap[x],])))  # type: ignore  #245 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(gmap)  #243 (line in Coconut source)


_coconut_typevar_E_17 = _coconut.typing.TypeVar("_coconut_typevar_E_17", infer_variance=True)  #251 (line in Coconut source)
_coconut_typevar_F_0 = _coconut.typing.TypeVar("_coconut_typevar_F_0", infer_variance=True)  #251 (line in Coconut source)
_coconut_typevar_A_24 = _coconut.typing.TypeVar("_coconut_typevar_A_24", infer_variance=True)  #251 (line in Coconut source)

@_coconut_tco  #252 (line in Coconut source)
def emap(func: _coconut.typing.Callable[[_coconut_typevar_E_17], _coconut_typevar_F_0], g: AdjacencyMap[_coconut_typevar_E_17, _coconut_typevar_A_24]) -> AdjacencyMap[_coconut_typevar_F_0, _coconut_typevar_A_24]:  #251 (line in Coconut source)
    """emap :: (Eq f, Monoid f) => (e -> f) -> AdjacencyMap e a -> AdjacencyMap f a -- a function of the labels"""  #252 (line in Coconut source)
    return _coconut_tail_call_of(_graph)({x: {y: func(e) for y, e in ys.items()} for x, ys in g.adjacencyMap.items()})  #253 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(emap)  #251 (line in Coconut source)


_coconut_typevar_E_18 = _coconut.typing.TypeVar("_coconut_typevar_E_18", infer_variance=True)  #256 (line in Coconut source)
_coconut_typevar_A_25 = _coconut.typing.TypeVar("_coconut_typevar_A_25", infer_variance=True)  #256 (line in Coconut source)

@_coconut_tco  #257 (line in Coconut source)
def induce(pred: _coconut.typing.Callable[[_coconut_typevar_A_25], bool], g: AdjacencyMap[_coconut_typevar_E_18, _coconut_typevar_A_25]) -> AdjacencyMap[_coconut_typevar_E_18, _coconut_typevar_A_25]:  #256 (line in Coconut source)
    """induce :: (a -> Bool) -> AdjacencyMap e a -> AdjacencyMap e a"""  #257 (line in Coconut source)
    return _coconut_tail_call_of(AdjacencyMap)(frozendict({  #258 (line in Coconut source)
        x: frozendict({y: e for y, e in ys.items() if pred(y)})  #259 (line in Coconut source)
        for x, ys in g.adjacencyMap.items()  #260 (line in Coconut source)
        if pred(x)}))  #261 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(induce)  #256 (line in Coconut source)


_coconut_typevar_E_19 = _coconut.typing.TypeVar("_coconut_typevar_E_19", infer_variance=True)  #265 (line in Coconut source)
_coconut_typevar_A_26 = _coconut.typing.TypeVar("_coconut_typevar_A_26", infer_variance=True)  #265 (line in Coconut source)

@_coconut_tco  #266 (line in Coconut source)
def induceJust(g: AdjacencyMap[_coconut_typevar_E_19, Maybe[_coconut_typevar_A_26]]) -> AdjacencyMap[_coconut_typevar_E_19, _coconut_typevar_A_26]:  #265 (line in Coconut source)
    """induceJust :: Ord a => AdjacencyMap e (Maybe a) -> AdjacencyMap e a"""  #266 (line in Coconut source)
    return _coconut_tail_call_of(gmap)(((lambda _coconut_obj: _coconut_obj.x) if TYPE_CHECKING else _coconut.operator.attrgetter("x")), induce(_coconut_complex_partial(isinstance, {1: Just}, 2, ()), g))  # type: ignore  #267 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(induceJust)  #265 (line in Coconut source)


_coconut_typevar_E_20 = _coconut.typing.TypeVar("_coconut_typevar_E_20", infer_variance=True)  #270 (line in Coconut source)
_coconut_typevar_A_27 = _coconut.typing.TypeVar("_coconut_typevar_A_27", infer_variance=True)  #270 (line in Coconut source)

@_coconut_tco  #274 (line in Coconut source)
def closure(g: AdjacencyMap[_coconut_typevar_E_20, _coconut_typevar_A_27]) -> AdjacencyMap[_coconut_typevar_E_20, _coconut_typevar_A_27]:  #270 (line in Coconut source)
    """
    closure :: (Eq e, Ord a, StarSemiring e) => AdjacencyMap e a -> AdjacencyMap e a
    -- both reflexive and transitive: the labels of the paths between any two vertices
    """  #274 (line in Coconut source)
    return _coconut_tail_call_of(transitiveClosure)(reflexiveClosure(g))  #275 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(closure)  #270 (line in Coconut source)


_coconut_typevar_E_21 = _coconut.typing.TypeVar("_coconut_typevar_E_21", infer_variance=True)  #278 (line in Coconut source)
_coconut_typevar_A_28 = _coconut.typing.TypeVar("_coconut_typevar_A_28", infer_variance=True)  #278 (line in Coconut source)

@_coconut_tco  #282 (line in Coconut source)
def reflexiveClosure(g: AdjacencyMap[_coconut_typevar_E_21, _coconut_typevar_A_28]) -> AdjacencyMap[_coconut_typevar_E_21, _coconut_typevar_A_28]:  #278 (line in Coconut source)
    """
    reflexiveClosure :: (Ord a, Semiring e) => AdjacencyMap e a -> AdjacencyMap e a
    -- with an edge of label one from each vertex to itself
    """  #282 (line in Coconut source)
    label = (asTypeOf)(one, next(_labels(g), one))  #283 (line in Coconut source)
    return _coconut_tail_call_of(overlay)(edges(((label, x, x) for x in g.adjacencyMap)), g)  #284 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(reflexiveClosure)  #278 (line in Coconut source)


_coconut_typevar_E_22 = _coconut.typing.TypeVar("_coconut_typevar_E_22", infer_variance=True)  #287 (line in Coconut source)
_coconut_typevar_A_29 = _coconut.typing.TypeVar("_coconut_typevar_A_29", infer_variance=True)  #287 (line in Coconut source)

@_coconut_tco  #288 (line in Coconut source)
def symmetricClosure(g: AdjacencyMap[_coconut_typevar_E_22, _coconut_typevar_A_29]) -> AdjacencyMap[_coconut_typevar_E_22, _coconut_typevar_A_29]:  #287 (line in Coconut source)
    """symmetricClosure :: (Eq e, Monoid e, Ord a) => AdjacencyMap e a -> AdjacencyMap e a"""  #288 (line in Coconut source)
    return _coconut_tail_call_of(overlay)(g, transpose(g))  #289 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(symmetricClosure)  #287 (line in Coconut source)


_coconut_typevar_E_23 = _coconut.typing.TypeVar("_coconut_typevar_E_23", infer_variance=True)  #292 (line in Coconut source)
_coconut_typevar_A_30 = _coconut.typing.TypeVar("_coconut_typevar_A_30", infer_variance=True)  #292 (line in Coconut source)

@_coconut_tco  #297 (line in Coconut source)
def transitiveClosure(g: AdjacencyMap[_coconut_typevar_E_23, _coconut_typevar_A_30]) -> AdjacencyMap[_coconut_typevar_E_23, _coconut_typevar_A_30]:  #292 (line in Coconut source)
    """
    transitiveClosure :: (Eq e, Ord a, StarSemiring e) => AdjacencyMap e a -> AdjacencyMap e a
    -- the labels of the paths of at least one edge (by the algorithm of
    --  Warshall, Floyd, and Kleene)
    """  #297 (line in Coconut source)
    if edgeCount(g) == 0:  #298 (line in Coconut source)
        return g  #299 (line in Coconut source)

    def _onwards(e: T.Any, after: T.Mapping[T.Any, T.Any]) -> _coconut.typing.Iterable[(_coconut.typing.Tuple[T.Any, T.Any])]:  #301 (line in Coconut source)
        return ((y, times(e, f)) for y, f in after.items())  #302 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_onwards, None, lambda: {"T": lambda: T, "_coconut": lambda: _coconut})  #301 (line in Coconut source)


    def through(labels: _Labels, k: _coconut_typevar_A_30) -> _Labels:  #305 (line in Coconut source)
        """With the paths that go through k as well."""  #306 (line in Coconut source)
        after = labels[k]  #307 (line in Coconut source)
        around = star(after.get(k, _zero_of(g)))  #308 (line in Coconut source)
        return {  #309 (line in Coconut source)
            x: _combined(_coconut_chain(_coconut.next(_coconut_lazy_list(_coconut_func() for _coconut_func in  #310 (line in Coconut source)
                (lambda: ys.items(), lambda: _onwards(times(ys[k], around), after))) for ys in (ys,)))  #311 (line in Coconut source)
            ) if k in ys else ys  #312 (line in Coconut source)
            for x, ys in labels.items()}  #313 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(through, None, lambda: {"_Labels": lambda: _Labels, "_coconut_typevar_A_30": lambda: _coconut_typevar_A_30})  #305 (line in Coconut source)


    return _coconut_tail_call_of(_graph)(reduce(through, reversed(vertexList(g)), g.adjacencyMap))  #316 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(transitiveClosure)  #292 (line in Coconut source)


def consistent(g: AdjacencyMap[T.Any, T.Any]) -> bool:  #319 (line in Coconut source)
    """consistent :: (Ord a, Eq e, Monoid e) => AdjacencyMap e a -> Bool"""  #320 (line in Coconut source)
    return _AM.consistent(skeleton(g)) and not any(map(_is_zero, _labels(g)))  #321 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(consistent)  #319 (line in Coconut source)


_coconut_typevar_E_24 = _coconut.typing.TypeVar("_coconut_typevar_E_24", infer_variance=True)  #324 (line in Coconut source)
_coconut_typevar_A_31 = _coconut.typing.TypeVar("_coconut_typevar_A_31", infer_variance=True)  #324 (line in Coconut source)
if TYPE_CHECKING:  #324 (line in Coconut source)
    class _coconut_data_fields__From(_coconut.typing.Tuple['_coconut_typevar_A_31', '_coconut_typevar_E_24'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_E_24, _coconut_typevar_A_31]):  #324 (line in Coconut source)
        __match_args__ = ('x', 'e')  #324 (line in Coconut source)
        def __new__(cls, x: '_coconut_typevar_A_31', e: '_coconut_typevar_E_24'):  #324 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #324 (line in Coconut source)
        @_coconut.property  #324 (line in Coconut source)
        def x(self) -> '_coconut_typevar_A_31':  #324 (line in Coconut source)
            raise _coconut.NotImplementedError()  #324 (line in Coconut source)
        @_coconut.property  #324 (line in Coconut source)
        def e(self) -> '_coconut_typevar_E_24':  #324 (line in Coconut source)
            raise _coconut.NotImplementedError()  #324 (line in Coconut source)
else:  #324 (line in Coconut source)
    class _coconut_data_fields__From(_coconut.NamedTuple("_From", [("x", '_coconut_typevar_A_31'), ("e", '_coconut_typevar_E_24')]), _coconut.typing.Generic[_coconut_typevar_E_24, _coconut_typevar_A_31]):  #324 (line in Coconut source)
        __slots__ = ()  #324 (line in Coconut source)
class _From(_coconut_data_fields__From[_coconut_typevar_E_24, _coconut_typevar_A_31], _coconut.typing.Generic[_coconut_typevar_E_24, _coconut_typevar_A_31]):  #324 (line in Coconut source)
    """The beginning of an edge."""  #325 (line in Coconut source)




    __slots__ = ()  #324 (line in Coconut source)
    _coconut_is_data = True  #324 (line in Coconut source)
    __match_args__ = ('x', 'e')  #324 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #324 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #324 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #324 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #324 (line in Coconut source)
    def __eq__(self, other):  #324 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #324 (line in Coconut source)
    def __hash__(self):  #324 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #324 (line in Coconut source)
    if not TYPE_CHECKING:  #324 (line in Coconut source)
        x: _coconut_typevar_A_31  #324 (line in Coconut source)
        e: _coconut_typevar_E_24  #324 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #324 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #324 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #324 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #324 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #324 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #324 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x, e,) = _coconut.data_field_getters(2)  #324 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #324 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x', 'e'))  #324 (line in Coconut source)

_coconut_typevar_E_25 = _coconut.typing.TypeVar("_coconut_typevar_E_25", infer_variance=True)  #332 (line in Coconut source)
_coconut_typevar_A_32 = _coconut.typing.TypeVar("_coconut_typevar_A_32", infer_variance=True)  #332 (line in Coconut source)

def _coconut_op_U2d_U3c(x: _coconut_typevar_A_32, e: _coconut_typevar_E_25) -> _From[_coconut_typevar_E_25, _coconut_typevar_A_32]:  #332 (line in Coconut source)
    """(-<) :: a -> e -> (a, e) -- as in x -< e >- y, the edge of label e from x to y"""  #333 (line in Coconut source)
    return _From(x, e)  #334 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U2d_U3c)  #332 (line in Coconut source)


_coconut_typevar_E_26 = _coconut.typing.TypeVar("_coconut_typevar_E_26", infer_variance=True)  #337 (line in Coconut source)
_coconut_typevar_A_33 = _coconut.typing.TypeVar("_coconut_typevar_A_33", infer_variance=True)  #337 (line in Coconut source)

@_coconut_tco  #338 (line in Coconut source)
def _coconut_op_U3e_U2d(start: _From[_coconut_typevar_E_26, _coconut_typevar_A_33], y: _coconut_typevar_A_33) -> AdjacencyMap[_coconut_typevar_E_26, _coconut_typevar_A_33]:  #337 (line in Coconut source)
    """(>-) :: (Eq e, Monoid e, Ord a) => (a, e) -> a -> AdjacencyMap e a"""  #338 (line in Coconut source)
    return _coconut_tail_call_of(edge)(start.e, start.x, y)  #339 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3e_U2d)  #337 (line in Coconut source)


__all__ = [  #342 (line in Coconut source)
    "edges",  #343 (line in Coconut source)
    "AdjacencyMap",  #344 (line in Coconut source)
    "empty",  #345 (line in Coconut source)
    "vertex",  #346 (line in Coconut source)
    "edge",  #347 (line in Coconut source)
    "overlay",  #348 (line in Coconut source)
    "connect",  #349 (line in Coconut source)
    "vertices",  #350 (line in Coconut source)
    "overlays",  #351 (line in Coconut source)
    "fromAdjacencyMaps",  #352 (line in Coconut source)
    "isSubgraphOf",  #353 (line in Coconut source)
    "isEmpty",  #354 (line in Coconut source)
    "hasVertex",  #355 (line in Coconut source)
    "hasEdge",  #356 (line in Coconut source)
    "edgeLabel",  #357 (line in Coconut source)
    "vertexCount",  #358 (line in Coconut source)
    "edgeCount",  #359 (line in Coconut source)
    "vertexList",  #360 (line in Coconut source)
    "edgeList",  #361 (line in Coconut source)
    "vertexSet",  #362 (line in Coconut source)
    "edgeSet",  #363 (line in Coconut source)
    "preSet",  #364 (line in Coconut source)
    "postSet",  #365 (line in Coconut source)
    "skeleton",  #366 (line in Coconut source)
    "removeVertex",  #367 (line in Coconut source)
    "removeEdge",  #368 (line in Coconut source)
    "replaceVertex",  #369 (line in Coconut source)
    "replaceEdge",  #370 (line in Coconut source)
    "transpose",  #371 (line in Coconut source)
    "gmap",  #372 (line in Coconut source)
    "emap",  #373 (line in Coconut source)
    "induce",  #374 (line in Coconut source)
    "induceJust",  #375 (line in Coconut source)
    "closure",  #376 (line in Coconut source)
    "reflexiveClosure",  #377 (line in Coconut source)
    "symmetricClosure",  #378 (line in Coconut source)
    "transitiveClosure",  #379 (line in Coconut source)
    "consistent", "_coconut_op_U2d_U3c", "_coconut_op_U3e_U2d"]  #380 (line in Coconut source)
