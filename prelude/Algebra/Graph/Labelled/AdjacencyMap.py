#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x4f109996

# Compiled with Coconut version 3.4.0-post_dev36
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
    _coconut_header_info = ('3.4.0-post_dev36', '39', True)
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
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #14 (line in Coconut source)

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
    class _coconut_data_fields_AdjacencyMap(_coconut.typing.NamedTuple("AdjacencyMap", [("adjacencyMap", 'frozendict[_coconut_typevar_A_0, frozendict[_coconut_typevar_A_0, _coconut_typevar_E_0]]')]), _coconut.typing.Generic[_coconut_typevar_E_0, _coconut_typevar_A_0]):  #27 (line in Coconut source)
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
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #27 (line in Coconut source)
    def __hash__(self):  #27 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #27 (line in Coconut source)
    if not TYPE_CHECKING:  #27 (line in Coconut source)
        adjacencyMap: frozendict[_coconut_typevar_A_0, frozendict[_coconut_typevar_A_0, _coconut_typevar_E_0]]  #27 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #27 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #27 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #27 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #27 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #27 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (adjacencyMap,) = _coconut.data_field_getters(1)  #27 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #27 (line in Coconut source)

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
        return (skeleton(self).__orderKey__(), [e for e, _, _ in edgeList(self)])  #43 (line in Coconut source)


    @_coconut_tco  #45 (line in Coconut source)
    def __showsPrec__(self, d: int) -> (_coconut.typing.Callable[[str], str]):  #45 (line in Coconut source)
        return _coconut_tail_call_of(showGraph)(  #46 (line in Coconut source)
            d,  #47 (line in Coconut source)
            ("vertex", "vertices", "edge", "edges"),  #48 (line in Coconut source)
            (vertexList(self), edgeList(self), _AM._in_edges(skeleton(self))))  #49 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('adjacencyMap',))  #46 (line in Coconut source)

def _is_zero(e: T.Any) -> bool:  #53 (line in Coconut source)
    return e == (mempty if (isinstance)(e, Polymorphic) else (asTypeOf)(mempty, e))  #53 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_zero)  #53 (line in Coconut source)


@_coconut_tco  #56 (line in Coconut source)
def _graph(labels: _Labels) -> AdjacencyMap[T.Any, T.Any]:  #56 (line in Coconut source)
    """A graph without the edges whose label is zero."""  #57 (line in Coconut source)
    return _coconut_tail_call_of(AdjacencyMap)(frozendict({  #58 (line in Coconut source)
        x: frozendict({y: e for y, e in ys.items() if not _is_zero(e)}) for x, ys in labels.items()}))  #59 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_graph)  #56 (line in Coconut source)


def _combined(pairs: _coconut.typing.Iterable[(_coconut.typing.Tuple[T.Any, T.Any])]) -> T.Mapping[T.Any, T.Any]:  #63 (line in Coconut source)
    """A map of these, with the labels of the same vertex combined."""  #64 (line in Coconut source)
    return collectby(_coconut.operator.itemgetter((0)), pairs, _coconut.operator.itemgetter((1)), reduce_func=mappend)  #65 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_combined)  #63 (line in Coconut source)


def _united(maps: _coconut.typing.Iterable[(_coconut.typing.Tuple[T.Any, T.Mapping[T.Any, T.Any]])]) -> _Labels:  #68 (line in Coconut source)
    return {x: _combined(flatten(found)) for x, found in collectby(_coconut.operator.itemgetter((0)), maps, _coconut_base_compose(_coconut.operator.itemgetter((1)), (((lambda _coconut_obj: _coconut_obj.items()) if TYPE_CHECKING else _coconut.operator.methodcaller("items")), 0, False))).items()}  #69 (line in Coconut source)


#: empty :: AdjacencyMap e a
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_united)  #68 (line in Coconut source)


empty: AdjacencyMap[T.Any, T.Any] = AdjacencyMap(_coconut_frozendict())  #73 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #73 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #76 (line in Coconut source)

@_coconut_tco  #76 (line in Coconut source)
def vertex(x: _coconut_typevar_A_1) -> AdjacencyMap[T.Any, _coconut_typevar_A_1]:  #76 (line in Coconut source)
    """vertex :: a -> AdjacencyMap e a"""  #77 (line in Coconut source)
    return _coconut_tail_call_of(vertices)([x,])  #78 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vertex)  #76 (line in Coconut source)


_coconut_typevar_E_1 = _coconut.typing.TypeVar("_coconut_typevar_E_1", infer_variance=True)  #81 (line in Coconut source)
_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #81 (line in Coconut source)

@_coconut_tco  #81 (line in Coconut source)
def edge(e: _coconut_typevar_E_1, x: _coconut_typevar_A_2, y: _coconut_typevar_A_2) -> AdjacencyMap[_coconut_typevar_E_1, _coconut_typevar_A_2]:  #81 (line in Coconut source)
    """edge :: (Eq e, Monoid e, Ord a) => e -> a -> a -> AdjacencyMap e a"""  #82 (line in Coconut source)
    return _coconut_tail_call_of(edges)([(e, x, y),])  #83 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(edge)  #81 (line in Coconut source)


_coconut_typevar_E_2 = _coconut.typing.TypeVar("_coconut_typevar_E_2", infer_variance=True)  #86 (line in Coconut source)
_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #86 (line in Coconut source)

@_coconut_tco  #86 (line in Coconut source)
def overlay(x: AdjacencyMap[_coconut_typevar_E_2, _coconut_typevar_A_3], y: AdjacencyMap[_coconut_typevar_E_2, _coconut_typevar_A_3]) -> AdjacencyMap[_coconut_typevar_E_2, _coconut_typevar_A_3]:  #86 (line in Coconut source)
    """overlay :: (Eq e, Monoid e, Ord a) => AdjacencyMap e a -> AdjacencyMap e a -> AdjacencyMap e a"""  #87 (line in Coconut source)
    return _coconut_tail_call_of(overlays)([x, y])  #88 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(overlay)  #86 (line in Coconut source)


_coconut_typevar_E_3 = _coconut.typing.TypeVar("_coconut_typevar_E_3", infer_variance=True)  #91 (line in Coconut source)
_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #91 (line in Coconut source)

@_coconut_tco  #91 (line in Coconut source)
def connect(e: _coconut_typevar_E_3, x: AdjacencyMap[_coconut_typevar_E_3, _coconut_typevar_A_4], y: AdjacencyMap[_coconut_typevar_E_3, _coconut_typevar_A_4]) -> AdjacencyMap[_coconut_typevar_E_3, _coconut_typevar_A_4]:  #91 (line in Coconut source)
    """
    connect :: (Eq e, Monoid e, Ord a) => e -> AdjacencyMap e a -> AdjacencyMap e a -> AdjacencyMap e a
    -- the overlay of both, with edges of this label from every vertex of x to every one of y
    """  #95 (line in Coconut source)
    label = (asTypeOf)(e, next(iter(_coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in (lambda: _labels(x), lambda: _labels(y))))), e))  #96 (line in Coconut source)
    targets = frozendict.fromkeys(y.adjacencyMap, label)  #97 (line in Coconut source)
    return _coconut_tail_call_of(overlays)([x, y, _graph(dict.fromkeys(x.adjacencyMap, targets))])  #98 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(connect)  #91 (line in Coconut source)


def _labels(g: AdjacencyMap[T.Any, T.Any]) -> T.Iterator[T.Any]:  #101 (line in Coconut source)
    return (e for ys in g.adjacencyMap.values() for e in ys.values())  #102 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_labels)  #101 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #105 (line in Coconut source)

@_coconut_tco  #105 (line in Coconut source)
def vertices(xs: _coconut.typing.Iterable[_coconut_typevar_A_5]) -> AdjacencyMap[T.Any, _coconut_typevar_A_5]:  #105 (line in Coconut source)
    """vertices :: Ord a => [a] -> AdjacencyMap e a"""  #106 (line in Coconut source)
    return _coconut_tail_call_of(AdjacencyMap)(frozendict.fromkeys(xs, _coconut_frozendict()))  #107 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vertices)  #105 (line in Coconut source)


_coconut_typevar_E_4 = _coconut.typing.TypeVar("_coconut_typevar_E_4", infer_variance=True)  #110 (line in Coconut source)
_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #110 (line in Coconut source)

@_coconut_tco  #110 (line in Coconut source)
def edges(xs: _coconut.typing.Iterable[(_coconut.typing.Tuple[_coconut_typevar_E_4, _coconut_typevar_A_6, _coconut_typevar_A_6])]) -> AdjacencyMap[_coconut_typevar_E_4, _coconut_typevar_A_6]:  #110 (line in Coconut source)
    """edges :: (Eq e, Monoid e, Ord a) => [(e, a, a)] -> AdjacencyMap e a"""  #111 (line in Coconut source)
    return _coconut_tail_call_of(fromAdjacencyMaps)(((x, {y: e}) for e, x, y in xs))  #112 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(edges)  #110 (line in Coconut source)


_coconut_typevar_E_5 = _coconut.typing.TypeVar("_coconut_typevar_E_5", infer_variance=True)  #115 (line in Coconut source)
_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #115 (line in Coconut source)

@_coconut_tco  #115 (line in Coconut source)
def overlays(graphs: _coconut.typing.Iterable[AdjacencyMap[_coconut_typevar_E_5, _coconut_typevar_A_7]]) -> AdjacencyMap[_coconut_typevar_E_5, _coconut_typevar_A_7]:  #115 (line in Coconut source)
    """overlays :: (Eq e, Monoid e, Ord a) => [AdjacencyMap e a] -> AdjacencyMap e a"""  #116 (line in Coconut source)
    return _coconut_tail_call_of(_graph)(_united(flatten((g.adjacencyMap.items() for g in graphs))))  #117 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(overlays)  #115 (line in Coconut source)


_coconut_typevar_E_6 = _coconut.typing.TypeVar("_coconut_typevar_E_6", infer_variance=True)  #120 (line in Coconut source)
_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #120 (line in Coconut source)

@_coconut_tco  #120 (line in Coconut source)
def fromAdjacencyMaps(maps: _coconut.typing.Iterable[(_coconut.typing.Tuple[_coconut_typevar_A_8, T.Mapping[_coconut_typevar_A_8, _coconut_typevar_E_6]])]) -> AdjacencyMap[_coconut_typevar_E_6, _coconut_typevar_A_8]:  #120 (line in Coconut source)
    """fromAdjacencyMaps :: (Eq e, Monoid e, Ord a) => [(a, Map a e)] -> AdjacencyMap e a"""  #121 (line in Coconut source)
    from_each = _united(maps)  #122 (line in Coconut source)
    return _coconut_tail_call_of(_graph)(dict.fromkeys(flatten(from_each.values()), _coconut_frozendict()) | dict(from_each))  #123 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromAdjacencyMaps)  #120 (line in Coconut source)


_coconut_typevar_E_7 = _coconut.typing.TypeVar("_coconut_typevar_E_7", infer_variance=True)  #126 (line in Coconut source)
_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #126 (line in Coconut source)

def isSubgraphOf(x: AdjacencyMap[_coconut_typevar_E_7, _coconut_typevar_A_9], y: AdjacencyMap[_coconut_typevar_E_7, _coconut_typevar_A_9]) -> bool:  #126 (line in Coconut source)
    """
    isSubgraphOf :: (Eq e, Monoid e, Ord a) => AdjacencyMap e a -> AdjacencyMap e a -> Bool
    -- whether putting x over y makes no difference
    """  #130 (line in Coconut source)
    return overlay(x, y) == y  #131 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isSubgraphOf)  #126 (line in Coconut source)


def isEmpty(g: AdjacencyMap[T.Any, T.Any]) -> bool:  #134 (line in Coconut source)
    """isEmpty :: AdjacencyMap e a -> Bool"""  #135 (line in Coconut source)
    return not g.adjacencyMap  #136 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isEmpty)  #134 (line in Coconut source)


def hasVertex(x: T.Any, g: AdjacencyMap[T.Any, T.Any]) -> bool:  #139 (line in Coconut source)
    """hasVertex :: Ord a => a -> AdjacencyMap e a -> Bool"""  #140 (line in Coconut source)
    return x in g.adjacencyMap  #141 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hasVertex)  #139 (line in Coconut source)


def hasEdge(x: T.Any, y: T.Any, g: AdjacencyMap[T.Any, T.Any]) -> bool:  #144 (line in Coconut source)
    """hasEdge :: Ord a => a -> a -> AdjacencyMap e a -> Bool"""  #145 (line in Coconut source)
    return y in g.adjacencyMap.get(x, _coconut_frozendict())  #146 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hasEdge)  #144 (line in Coconut source)


_coconut_typevar_E_8 = _coconut.typing.TypeVar("_coconut_typevar_E_8", infer_variance=True)  #149 (line in Coconut source)
_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #149 (line in Coconut source)

@_coconut_tco  #149 (line in Coconut source)
def edgeLabel(x: _coconut_typevar_A_10, y: _coconut_typevar_A_10, g: AdjacencyMap[_coconut_typevar_E_8, _coconut_typevar_A_10]) -> _coconut_typevar_E_8:  #149 (line in Coconut source)
    """edgeLabel :: (Monoid e, Ord a) => a -> a -> AdjacencyMap e a -> e -- mempty if there's no edge"""  #150 (line in Coconut source)
    return _coconut_tail_call_of(g.adjacencyMap.get(x, _coconut_frozendict()).get)(y, _zero_of(g))  # type: ignore  #151 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(edgeLabel)  #149 (line in Coconut source)


@_coconut_tco  #154 (line in Coconut source)
def _zero_of(g: AdjacencyMap[T.Any, T.Any]) -> T.Any:  #154 (line in Coconut source)
    return _coconut_tail_call_of((asTypeOf))(mempty, next(_labels(g), mempty))  #154 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_zero_of)  #154 (line in Coconut source)


def vertexCount(g: AdjacencyMap[T.Any, T.Any]) -> int:  #157 (line in Coconut source)
    """vertexCount :: AdjacencyMap e a -> Int"""  #158 (line in Coconut source)
    return len(g.adjacencyMap)  #159 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vertexCount)  #157 (line in Coconut source)


def edgeCount(g: AdjacencyMap[T.Any, T.Any]) -> int:  #162 (line in Coconut source)
    """edgeCount :: AdjacencyMap e a -> Int"""  #163 (line in Coconut source)
    return sum(map(len, g.adjacencyMap.values()))  #164 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(edgeCount)  #162 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #167 (line in Coconut source)

def vertexList(g: AdjacencyMap[T.Any, _coconut_typevar_A_11]) -> T.List[_coconut_typevar_A_11]:  #167 (line in Coconut source)
    """vertexList :: AdjacencyMap e a -> [a]"""  #168 (line in Coconut source)
    return sorted(g.adjacencyMap)  # type: ignore  #169 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vertexList)  #167 (line in Coconut source)


_coconut_typevar_E_9 = _coconut.typing.TypeVar("_coconut_typevar_E_9", infer_variance=True)  #172 (line in Coconut source)
_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #172 (line in Coconut source)

def edgeList(g: AdjacencyMap[_coconut_typevar_E_9, _coconut_typevar_A_12]) -> T.List[(_coconut.typing.Tuple[_coconut_typevar_E_9, _coconut_typevar_A_12, _coconut_typevar_A_12])]:  #172 (line in Coconut source)
    """edgeList :: AdjacencyMap e a -> [(e, a, a)] -- in order of their vertices"""  #173 (line in Coconut source)
    return [(ys[y], x, y) for x in vertexList(g) for ys in [g.adjacencyMap[x],] for y in sorted(ys)]  # type: ignore  #174 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(edgeList)  #172 (line in Coconut source)


_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #177 (line in Coconut source)

def vertexSet(g: AdjacencyMap[T.Any, _coconut_typevar_A_13]) -> T.FrozenSet[_coconut_typevar_A_13]:  #177 (line in Coconut source)
    """vertexSet :: AdjacencyMap e a -> Set a"""  #178 (line in Coconut source)
    return frozenset(g.adjacencyMap)  #179 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vertexSet)  #177 (line in Coconut source)


_coconut_typevar_E_10 = _coconut.typing.TypeVar("_coconut_typevar_E_10", infer_variance=True)  #182 (line in Coconut source)
_coconut_typevar_A_14 = _coconut.typing.TypeVar("_coconut_typevar_A_14", infer_variance=True)  #182 (line in Coconut source)

def edgeSet(g: AdjacencyMap[_coconut_typevar_E_10, _coconut_typevar_A_14]) -> T.FrozenSet[(_coconut.typing.Tuple[_coconut_typevar_E_10, _coconut_typevar_A_14, _coconut_typevar_A_14])]:  #182 (line in Coconut source)
    """edgeSet :: (Eq a, Eq e) => AdjacencyMap e a -> Set (e, a, a)"""  #183 (line in Coconut source)
    return frozenset(edgeList(g))  #184 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(edgeSet)  #182 (line in Coconut source)


_coconut_typevar_A_15 = _coconut.typing.TypeVar("_coconut_typevar_A_15", infer_variance=True)  #187 (line in Coconut source)

def preSet(x: _coconut_typevar_A_15, g: AdjacencyMap[T.Any, _coconut_typevar_A_15]) -> T.FrozenSet[_coconut_typevar_A_15]:  #187 (line in Coconut source)
    """preSet :: Ord a => a -> AdjacencyMap e a -> Set a"""  #188 (line in Coconut source)
    return frozenset((v for v, vs in g.adjacencyMap.items() if x in vs))  #189 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(preSet)  #187 (line in Coconut source)


_coconut_typevar_A_16 = _coconut.typing.TypeVar("_coconut_typevar_A_16", infer_variance=True)  #192 (line in Coconut source)

def postSet(x: _coconut_typevar_A_16, g: AdjacencyMap[T.Any, _coconut_typevar_A_16]) -> T.FrozenSet[_coconut_typevar_A_16]:  #192 (line in Coconut source)
    """postSet :: Ord a => a -> AdjacencyMap e a -> Set a"""  #193 (line in Coconut source)
    return frozenset(g.adjacencyMap.get(x, _coconut_frozendict()))  #194 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(postSet)  #192 (line in Coconut source)


_coconut_typevar_A_17 = _coconut.typing.TypeVar("_coconut_typevar_A_17", infer_variance=True)  #197 (line in Coconut source)

@_coconut_tco  #197 (line in Coconut source)
def skeleton(g: AdjacencyMap[T.Any, _coconut_typevar_A_17]) -> _AM.AdjacencyMap[_coconut_typevar_A_17]:  #197 (line in Coconut source)
    """skeleton :: Ord a => AdjacencyMap e a -> AM.AdjacencyMap a -- without the labels"""  #198 (line in Coconut source)
    return _coconut_tail_call_of(_AM.AdjacencyMap)(frozendict({x: frozenset(ys) for x, ys in g.adjacencyMap.items()}))  #199 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(skeleton)  #197 (line in Coconut source)


_coconut_typevar_E_11 = _coconut.typing.TypeVar("_coconut_typevar_E_11", infer_variance=True)  #202 (line in Coconut source)
_coconut_typevar_A_18 = _coconut.typing.TypeVar("_coconut_typevar_A_18", infer_variance=True)  #202 (line in Coconut source)

@_coconut_tco  #202 (line in Coconut source)
def removeVertex(x: _coconut_typevar_A_18, g: AdjacencyMap[_coconut_typevar_E_11, _coconut_typevar_A_18]) -> AdjacencyMap[_coconut_typevar_E_11, _coconut_typevar_A_18]:  #202 (line in Coconut source)
    """removeVertex :: Ord a => a -> AdjacencyMap e a -> AdjacencyMap e a"""  #203 (line in Coconut source)
    return _coconut_tail_call_of(induce)((_coconut_complex_partial(_coconut.operator.ne, {1: x}, 2, ())), g)  #204 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(removeVertex)  #202 (line in Coconut source)


_coconut_typevar_E_12 = _coconut.typing.TypeVar("_coconut_typevar_E_12", infer_variance=True)  #207 (line in Coconut source)
_coconut_typevar_A_19 = _coconut.typing.TypeVar("_coconut_typevar_A_19", infer_variance=True)  #207 (line in Coconut source)

@_coconut_tco  #207 (line in Coconut source)
def removeEdge(x: _coconut_typevar_A_19, y: _coconut_typevar_A_19, g: AdjacencyMap[_coconut_typevar_E_12, _coconut_typevar_A_19]) -> AdjacencyMap[_coconut_typevar_E_12, _coconut_typevar_A_19]:  #207 (line in Coconut source)
    """removeEdge :: Ord a => a -> a -> AdjacencyMap e a -> AdjacencyMap e a"""  #208 (line in Coconut source)
    if hasVertex(x, g):  #211 (line in Coconut source)
        return _coconut_tail_call_of(AdjacencyMap)(g.adjacencyMap | {  #209 (line in Coconut source)
            x: frozendict({z: e for z, e in g.adjacencyMap[x].items() if z != y})})  #210 (line in Coconut source)
    return g  #211 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(removeEdge)  #207 (line in Coconut source)


_coconut_typevar_E_13 = _coconut.typing.TypeVar("_coconut_typevar_E_13", infer_variance=True)  #214 (line in Coconut source)
_coconut_typevar_A_20 = _coconut.typing.TypeVar("_coconut_typevar_A_20", infer_variance=True)  #214 (line in Coconut source)

@_coconut_tco  #214 (line in Coconut source)
def replaceVertex(x: _coconut_typevar_A_20, y: _coconut_typevar_A_20, g: AdjacencyMap[_coconut_typevar_E_13, _coconut_typevar_A_20]) -> AdjacencyMap[_coconut_typevar_E_13, _coconut_typevar_A_20]:  #214 (line in Coconut source)
    """replaceVertex :: (Eq e, Monoid e, Ord a) => a -> a -> AdjacencyMap e a -> AdjacencyMap e a"""  #215 (line in Coconut source)
    return _coconut_tail_call_of(gmap)(lambda v: y if v == x else v, g)  #216 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(replaceVertex)  #214 (line in Coconut source)


_coconut_typevar_E_14 = _coconut.typing.TypeVar("_coconut_typevar_E_14", infer_variance=True)  #219 (line in Coconut source)
_coconut_typevar_A_21 = _coconut.typing.TypeVar("_coconut_typevar_A_21", infer_variance=True)  #219 (line in Coconut source)

@_coconut_tco  #219 (line in Coconut source)
def replaceEdge(e: _coconut_typevar_E_14, x: _coconut_typevar_A_21, y: _coconut_typevar_A_21, g: AdjacencyMap[_coconut_typevar_E_14, _coconut_typevar_A_21]) -> AdjacencyMap[_coconut_typevar_E_14, _coconut_typevar_A_21]:  #219 (line in Coconut source)
    """replaceEdge :: (Eq e, Monoid e, Ord a) => e -> a -> a -> AdjacencyMap e a -> AdjacencyMap e a"""  #220 (line in Coconut source)
    return _coconut_tail_call_of(overlay)(edge(e, x, y), removeEdge(x, y, g))  #221 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(replaceEdge)  #219 (line in Coconut source)


_coconut_typevar_E_15 = _coconut.typing.TypeVar("_coconut_typevar_E_15", infer_variance=True)  #224 (line in Coconut source)
_coconut_typevar_A_22 = _coconut.typing.TypeVar("_coconut_typevar_A_22", infer_variance=True)  #224 (line in Coconut source)

@_coconut_tco  #224 (line in Coconut source)
def transpose(g: AdjacencyMap[_coconut_typevar_E_15, _coconut_typevar_A_22]) -> AdjacencyMap[_coconut_typevar_E_15, _coconut_typevar_A_22]:  #224 (line in Coconut source)
    """transpose :: (Monoid e, Ord a) => AdjacencyMap e a -> AdjacencyMap e a"""  #225 (line in Coconut source)
    return _coconut_tail_call_of(overlay)(vertices(g.adjacencyMap), edges(((e, y, x) for e, x, y in edgeList(g))))  #226 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(transpose)  #224 (line in Coconut source)


_coconut_typevar_E_16 = _coconut.typing.TypeVar("_coconut_typevar_E_16", infer_variance=True)  #229 (line in Coconut source)
_coconut_typevar_A_23 = _coconut.typing.TypeVar("_coconut_typevar_A_23", infer_variance=True)  #229 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #229 (line in Coconut source)

@_coconut_tco  #229 (line in Coconut source)
def gmap(func: _coconut.typing.Callable[[_coconut_typevar_A_23], _coconut_typevar_B_0], g: AdjacencyMap[_coconut_typevar_E_16, _coconut_typevar_A_23]) -> AdjacencyMap[_coconut_typevar_E_16, _coconut_typevar_B_0]:  #229 (line in Coconut source)
    """gmap :: (Eq e, Monoid e, Ord a, Ord b) => (a -> b) -> AdjacencyMap e a -> AdjacencyMap e b"""  #230 (line in Coconut source)
    return _coconut_tail_call_of(_graph)(_united(((func(x), _combined(((func(y), ys[y]) for y in sorted(ys)))) for x in vertexList(g) for ys in [g.adjacencyMap[x],])))  # type: ignore  #231 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(gmap)  #229 (line in Coconut source)


_coconut_typevar_E_17 = _coconut.typing.TypeVar("_coconut_typevar_E_17", infer_variance=True)  #237 (line in Coconut source)
_coconut_typevar_F_0 = _coconut.typing.TypeVar("_coconut_typevar_F_0", infer_variance=True)  #237 (line in Coconut source)
_coconut_typevar_A_24 = _coconut.typing.TypeVar("_coconut_typevar_A_24", infer_variance=True)  #237 (line in Coconut source)

@_coconut_tco  #237 (line in Coconut source)
def emap(func: _coconut.typing.Callable[[_coconut_typevar_E_17], _coconut_typevar_F_0], g: AdjacencyMap[_coconut_typevar_E_17, _coconut_typevar_A_24]) -> AdjacencyMap[_coconut_typevar_F_0, _coconut_typevar_A_24]:  #237 (line in Coconut source)
    """emap :: (Eq f, Monoid f) => (e -> f) -> AdjacencyMap e a -> AdjacencyMap f a -- a function of the labels"""  #238 (line in Coconut source)
    return _coconut_tail_call_of(_graph)({x: {y: func(e) for y, e in ys.items()} for x, ys in g.adjacencyMap.items()})  #239 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(emap)  #237 (line in Coconut source)


_coconut_typevar_E_18 = _coconut.typing.TypeVar("_coconut_typevar_E_18", infer_variance=True)  #242 (line in Coconut source)
_coconut_typevar_A_25 = _coconut.typing.TypeVar("_coconut_typevar_A_25", infer_variance=True)  #242 (line in Coconut source)

@_coconut_tco  #242 (line in Coconut source)
def induce(pred: _coconut.typing.Callable[[_coconut_typevar_A_25], bool], g: AdjacencyMap[_coconut_typevar_E_18, _coconut_typevar_A_25]) -> AdjacencyMap[_coconut_typevar_E_18, _coconut_typevar_A_25]:  #242 (line in Coconut source)
    """induce :: (a -> Bool) -> AdjacencyMap e a -> AdjacencyMap e a"""  #243 (line in Coconut source)
    return _coconut_tail_call_of(AdjacencyMap)(frozendict({  #244 (line in Coconut source)
        x: frozendict({y: e for y, e in ys.items() if pred(y)}) for x, ys in g.adjacencyMap.items() if pred(x)}))  #245 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(induce)  #242 (line in Coconut source)


_coconut_typevar_E_19 = _coconut.typing.TypeVar("_coconut_typevar_E_19", infer_variance=True)  #249 (line in Coconut source)
_coconut_typevar_A_26 = _coconut.typing.TypeVar("_coconut_typevar_A_26", infer_variance=True)  #249 (line in Coconut source)

@_coconut_tco  #249 (line in Coconut source)
def induceJust(g: AdjacencyMap[_coconut_typevar_E_19, Maybe[_coconut_typevar_A_26]]) -> AdjacencyMap[_coconut_typevar_E_19, _coconut_typevar_A_26]:  #249 (line in Coconut source)
    """induceJust :: Ord a => AdjacencyMap e (Maybe a) -> AdjacencyMap e a"""  #250 (line in Coconut source)
    return _coconut_tail_call_of(gmap)(((lambda _coconut_obj: _coconut_obj.x) if TYPE_CHECKING else _coconut.operator.attrgetter("x")), induce(_coconut_complex_partial(isinstance, {1: Just}, 2, ()), g))  # type: ignore  #251 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(induceJust)  #249 (line in Coconut source)


_coconut_typevar_E_20 = _coconut.typing.TypeVar("_coconut_typevar_E_20", infer_variance=True)  #254 (line in Coconut source)
_coconut_typevar_A_27 = _coconut.typing.TypeVar("_coconut_typevar_A_27", infer_variance=True)  #254 (line in Coconut source)

@_coconut_tco  #254 (line in Coconut source)
def closure(g: AdjacencyMap[_coconut_typevar_E_20, _coconut_typevar_A_27]) -> AdjacencyMap[_coconut_typevar_E_20, _coconut_typevar_A_27]:  #254 (line in Coconut source)
    """
    closure :: (Eq e, Ord a, StarSemiring e) => AdjacencyMap e a -> AdjacencyMap e a
    -- both reflexive and transitive: the labels of the paths between any two vertices
    """  #258 (line in Coconut source)
    return _coconut_tail_call_of(transitiveClosure)(reflexiveClosure(g))  #259 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(closure)  #254 (line in Coconut source)


_coconut_typevar_E_21 = _coconut.typing.TypeVar("_coconut_typevar_E_21", infer_variance=True)  #262 (line in Coconut source)
_coconut_typevar_A_28 = _coconut.typing.TypeVar("_coconut_typevar_A_28", infer_variance=True)  #262 (line in Coconut source)

@_coconut_tco  #262 (line in Coconut source)
def reflexiveClosure(g: AdjacencyMap[_coconut_typevar_E_21, _coconut_typevar_A_28]) -> AdjacencyMap[_coconut_typevar_E_21, _coconut_typevar_A_28]:  #262 (line in Coconut source)
    """
    reflexiveClosure :: (Ord a, Semiring e) => AdjacencyMap e a -> AdjacencyMap e a
    -- with an edge of label one from each vertex to itself
    """  #266 (line in Coconut source)
    label = (asTypeOf)(one, next(_labels(g), one))  #267 (line in Coconut source)
    return _coconut_tail_call_of(overlay)(edges(((label, x, x) for x in g.adjacencyMap)), g)  #268 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(reflexiveClosure)  #262 (line in Coconut source)


_coconut_typevar_E_22 = _coconut.typing.TypeVar("_coconut_typevar_E_22", infer_variance=True)  #271 (line in Coconut source)
_coconut_typevar_A_29 = _coconut.typing.TypeVar("_coconut_typevar_A_29", infer_variance=True)  #271 (line in Coconut source)

@_coconut_tco  #271 (line in Coconut source)
def symmetricClosure(g: AdjacencyMap[_coconut_typevar_E_22, _coconut_typevar_A_29]) -> AdjacencyMap[_coconut_typevar_E_22, _coconut_typevar_A_29]:  #271 (line in Coconut source)
    """symmetricClosure :: (Eq e, Monoid e, Ord a) => AdjacencyMap e a -> AdjacencyMap e a"""  #272 (line in Coconut source)
    return _coconut_tail_call_of(overlay)(g, transpose(g))  #273 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(symmetricClosure)  #271 (line in Coconut source)


_coconut_typevar_E_23 = _coconut.typing.TypeVar("_coconut_typevar_E_23", infer_variance=True)  #276 (line in Coconut source)
_coconut_typevar_A_30 = _coconut.typing.TypeVar("_coconut_typevar_A_30", infer_variance=True)  #276 (line in Coconut source)

@_coconut_tco  #276 (line in Coconut source)
def transitiveClosure(g: AdjacencyMap[_coconut_typevar_E_23, _coconut_typevar_A_30]) -> AdjacencyMap[_coconut_typevar_E_23, _coconut_typevar_A_30]:  #276 (line in Coconut source)
    """
    transitiveClosure :: (Eq e, Ord a, StarSemiring e) => AdjacencyMap e a -> AdjacencyMap e a
    -- the labels of the paths of at least one edge (by the algorithm of
    --  Warshall, Floyd, and Kleene)
    """  #281 (line in Coconut source)
    if edgeCount(g) == 0:  #282 (line in Coconut source)
        return g  #283 (line in Coconut source)

    def _onwards(e: T.Any, after: T.Mapping[T.Any, T.Any]) -> _coconut.typing.Iterable[(_coconut.typing.Tuple[T.Any, T.Any])]:  #285 (line in Coconut source)
        return ((y, times(e, f)) for y, f in after.items())  #285 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_onwards, None, lambda: {"T": lambda: T, "_coconut": lambda: _coconut})  #285 (line in Coconut source)


    def through(labels: _Labels, k: _coconut_typevar_A_30) -> _Labels:  #287 (line in Coconut source)
        """With the paths that go through k as well."""  #288 (line in Coconut source)
        after = labels[k]  #289 (line in Coconut source)
        around = star(after.get(k, _zero_of(g)))  #290 (line in Coconut source)
        return {  #291 (line in Coconut source)
            x: _combined(_coconut_flatten(_coconut.next(_coconut_reiterable(_coconut_func() for _coconut_func in (lambda: ys.items(), lambda: _onwards(times(ys[k], around), after))) for ys in (ys,)))) if k in ys else ys  #292 (line in Coconut source)
            for x, ys in labels.items()}  #293 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(through, None, lambda: {"_Labels": lambda: _Labels, "_coconut_typevar_A_30": lambda: _coconut_typevar_A_30})  #287 (line in Coconut source)


    return _coconut_tail_call_of(_graph)(reduce(through, reversed(vertexList(g)), g.adjacencyMap))  #296 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(transitiveClosure)  #276 (line in Coconut source)


def consistent(g: AdjacencyMap[T.Any, T.Any]) -> bool:  #299 (line in Coconut source)
    """consistent :: (Ord a, Eq e, Monoid e) => AdjacencyMap e a -> Bool"""  #300 (line in Coconut source)
    return _AM.consistent(skeleton(g)) and not any(map(_is_zero, _labels(g)))  #301 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(consistent)  #299 (line in Coconut source)


_coconut_typevar_E_24 = _coconut.typing.TypeVar("_coconut_typevar_E_24", infer_variance=True)  #304 (line in Coconut source)
_coconut_typevar_A_31 = _coconut.typing.TypeVar("_coconut_typevar_A_31", infer_variance=True)  #304 (line in Coconut source)
if TYPE_CHECKING:  #304 (line in Coconut source)
    class _coconut_data_fields__From(_coconut.typing.Tuple['_coconut_typevar_A_31', '_coconut_typevar_E_24'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_E_24, _coconut_typevar_A_31]):  #304 (line in Coconut source)
        __match_args__ = ('x', 'e')  #304 (line in Coconut source)
        def __new__(cls, x: '_coconut_typevar_A_31', e: '_coconut_typevar_E_24'):  #304 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #304 (line in Coconut source)
        @_coconut.property  #304 (line in Coconut source)
        def x(self) -> '_coconut_typevar_A_31':  #304 (line in Coconut source)
            raise _coconut.NotImplementedError()  #304 (line in Coconut source)
        @_coconut.property  #304 (line in Coconut source)
        def e(self) -> '_coconut_typevar_E_24':  #304 (line in Coconut source)
            raise _coconut.NotImplementedError()  #304 (line in Coconut source)
else:  #304 (line in Coconut source)
    class _coconut_data_fields__From(_coconut.typing.NamedTuple("_From", [("x", '_coconut_typevar_A_31'), ("e", '_coconut_typevar_E_24')]), _coconut.typing.Generic[_coconut_typevar_E_24, _coconut_typevar_A_31]):  #304 (line in Coconut source)
        __slots__ = ()  #304 (line in Coconut source)
class _From(_coconut_data_fields__From[_coconut_typevar_E_24, _coconut_typevar_A_31], _coconut.typing.Generic[_coconut_typevar_E_24, _coconut_typevar_A_31]):  #304 (line in Coconut source)
    """The beginning of an edge."""  #305 (line in Coconut source)




    __slots__ = ()  #304 (line in Coconut source)
    _coconut_is_data = True  #304 (line in Coconut source)
    __match_args__ = ('x', 'e')  #304 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #304 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #304 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #304 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #304 (line in Coconut source)
    def __eq__(self, other):  #304 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #304 (line in Coconut source)
    def __hash__(self):  #304 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #304 (line in Coconut source)
    if not TYPE_CHECKING:  #304 (line in Coconut source)
        x: _coconut_typevar_A_31  #304 (line in Coconut source)
        e: _coconut_typevar_E_24  #304 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #304 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #304 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #304 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #304 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #304 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x, e,) = _coconut.data_field_getters(2)  #304 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #304 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x', 'e'))  #304 (line in Coconut source)

_coconut_typevar_E_25 = _coconut.typing.TypeVar("_coconut_typevar_E_25", infer_variance=True)  #312 (line in Coconut source)
_coconut_typevar_A_32 = _coconut.typing.TypeVar("_coconut_typevar_A_32", infer_variance=True)  #312 (line in Coconut source)

def _coconut_op_U2d_U3c(x: _coconut_typevar_A_32, e: _coconut_typevar_E_25) -> _From[_coconut_typevar_E_25, _coconut_typevar_A_32]:  #312 (line in Coconut source)
    """(-<) :: a -> e -> (a, e) -- as in x -< e >- y, the edge of label e from x to y"""  #313 (line in Coconut source)
    return _From(x, e)  #314 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U2d_U3c)  #312 (line in Coconut source)


_coconut_typevar_E_26 = _coconut.typing.TypeVar("_coconut_typevar_E_26", infer_variance=True)  #317 (line in Coconut source)
_coconut_typevar_A_33 = _coconut.typing.TypeVar("_coconut_typevar_A_33", infer_variance=True)  #317 (line in Coconut source)

@_coconut_tco  #317 (line in Coconut source)
def _coconut_op_U3e_U2d(start: _From[_coconut_typevar_E_26, _coconut_typevar_A_33], y: _coconut_typevar_A_33) -> AdjacencyMap[_coconut_typevar_E_26, _coconut_typevar_A_33]:  #317 (line in Coconut source)
    """(>-) :: (Eq e, Monoid e, Ord a) => (a, e) -> a -> AdjacencyMap e a"""  #318 (line in Coconut source)
    return _coconut_tail_call_of(edge)(start.e, start.x, y)  #319 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3e_U2d)  #317 (line in Coconut source)


__all__ = [  #322 (line in Coconut source)
    "edges",  #323 (line in Coconut source)
    "AdjacencyMap",  #324 (line in Coconut source)
    "empty",  #325 (line in Coconut source)
    "vertex",  #326 (line in Coconut source)
    "edge",  #327 (line in Coconut source)
    "overlay",  #328 (line in Coconut source)
    "connect",  #329 (line in Coconut source)
    "vertices",  #330 (line in Coconut source)
    "overlays",  #331 (line in Coconut source)
    "fromAdjacencyMaps",  #332 (line in Coconut source)
    "isSubgraphOf",  #333 (line in Coconut source)
    "isEmpty",  #334 (line in Coconut source)
    "hasVertex",  #335 (line in Coconut source)
    "hasEdge",  #336 (line in Coconut source)
    "edgeLabel",  #337 (line in Coconut source)
    "vertexCount",  #338 (line in Coconut source)
    "edgeCount",  #339 (line in Coconut source)
    "vertexList",  #340 (line in Coconut source)
    "edgeList",  #341 (line in Coconut source)
    "vertexSet",  #342 (line in Coconut source)
    "edgeSet",  #343 (line in Coconut source)
    "preSet",  #344 (line in Coconut source)
    "postSet",  #345 (line in Coconut source)
    "skeleton",  #346 (line in Coconut source)
    "removeVertex",  #347 (line in Coconut source)
    "removeEdge",  #348 (line in Coconut source)
    "replaceVertex",  #349 (line in Coconut source)
    "replaceEdge",  #350 (line in Coconut source)
    "transpose",  #351 (line in Coconut source)
    "gmap",  #352 (line in Coconut source)
    "emap",  #353 (line in Coconut source)
    "induce",  #354 (line in Coconut source)
    "induceJust",  #355 (line in Coconut source)
    "closure",  #356 (line in Coconut source)
    "reflexiveClosure",  #357 (line in Coconut source)
    "symmetricClosure",  #358 (line in Coconut source)
    "transitiveClosure",  #359 (line in Coconut source)
    "consistent", "_coconut_op_U2d_U3c", "_coconut_op_U3e_U2d"]  #360 (line in Coconut source)
