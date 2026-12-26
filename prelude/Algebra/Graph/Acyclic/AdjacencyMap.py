#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x143fd977

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../../prelude-source/Algebra/Graph/Acyclic/AdjacencyMap.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Algebra.Graph.Acyclic.AdjacencyMap (from the algebraic-graphs package):
graphs that have no cycles, so topSort always has an answer.

    toAcyclic(AM.path([1, 2, 3]))        # Just(…)
    toAcyclic(AM.circuit([1, 2, 3]))     # nothing
    topSort(toAcyclicOrd(AM.clique([3, 1, 2]))) == [1, 2, 3]
    shrink(AM.edges([(1, 2), (2, 1), (2, 3)]))  # the graph of 1 (for 1 and 2) and 3

fromAcyclic gives the graph, whose functions are Algebra.Graph.AdjacencyMap's;
those here are the ones that keep it acyclic.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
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
from __coconut__ import *  # pyright: ignore[reportAssignmentType]
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_StdlibProtocol, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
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

from prelude.base.show import showParen  #16 (line in Coconut source)
from prelude.base.show import showsPrec  #16 (line in Coconut source)
from prelude.base.types import Either  #17 (line in Coconut source)
from prelude.base.types import Just  #17 (line in Coconut source)
from prelude.base.types import Left  #17 (line in Coconut source)
from prelude.base.types import Maybe  #17 (line in Coconut source)
from prelude.base.types import Right  #17 (line in Coconut source)
from prelude.base.types import nothing  #17 (line in Coconut source)
from prelude.Algebra.Graph.Internal import ordered  #18 (line in Coconut source)
from prelude.Algebra.Graph.NonEmpty.AdjacencyMap import AdjacencyMap as _NonEmptyMap  #19 (line in Coconut source)
import prelude.Algebra.Graph.AdjacencyMap as _AM  #20 (line in Coconut source)
import prelude.Algebra.Graph.AdjacencyMap.Algorithm as _A  #21 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #25 (line in Coconut source)
if TYPE_CHECKING:  #25 (line in Coconut source)
    class _coconut_data_fields_AdjacencyMap(_coconut.typing.Tuple['_AM.AdjacencyMap[_coconut_typevar_A_0]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #25 (line in Coconut source)
        __match_args__ = ('fromAcyclic',)  #25 (line in Coconut source)
        def __new__(cls, fromAcyclic: '_AM.AdjacencyMap[_coconut_typevar_A_0]'):  #25 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #25 (line in Coconut source)
        @_coconut.property  #25 (line in Coconut source)
        def fromAcyclic(self) -> '_AM.AdjacencyMap[_coconut_typevar_A_0]':  #25 (line in Coconut source)
            raise _coconut.NotImplementedError()  #25 (line in Coconut source)
else:  #25 (line in Coconut source)
    class _coconut_data_fields_AdjacencyMap(_coconut.NamedTuple("AdjacencyMap", [("fromAcyclic", '_AM.AdjacencyMap[_coconut_typevar_A_0]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #25 (line in Coconut source)
        __slots__ = ()  #25 (line in Coconut source)
@ordered  #24 (line in Coconut source)
class AdjacencyMap(_coconut_data_fields_AdjacencyMap[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #25 (line in Coconut source)
    """
    newtype AdjacencyMap a = AAM {fromAcyclic :: AM.AdjacencyMap a}
    -- (make one with toAcyclic, so that it's sure to have no cycles)
    """  #29 (line in Coconut source)
    __slots__ = ()  #25 (line in Coconut source)
    _coconut_is_data = True  #25 (line in Coconut source)
    __match_args__ = ('fromAcyclic',)  #25 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #25 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #25 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #25 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #25 (line in Coconut source)
    def __eq__(self, other):  #25 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #25 (line in Coconut source)
    def __hash__(self):  #25 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #25 (line in Coconut source)
    if not TYPE_CHECKING:  #25 (line in Coconut source)
        fromAcyclic: _AM.AdjacencyMap[_coconut_typevar_A_0]  #25 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #25 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #25 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #25 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #25 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #25 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (fromAcyclic,) = _coconut.data_field_getters(1)  #25 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #25 (line in Coconut source)

    def __toAdjacencyMap__(self) -> _AM.AdjacencyMap[_coconut_typevar_A_0]:  #30 (line in Coconut source)
        return self.fromAcyclic  #30 (line in Coconut source)


    @_coconut_tco  #32 (line in Coconut source)
    def __orderKey__(self) -> T.Any:  #32 (line in Coconut source)
        return _coconut_tail_call_of(self.fromAcyclic.__orderKey__)()  #32 (line in Coconut source)


    @_coconut_tco  #34 (line in Coconut source)
    def __showsPrec__(self, d: int) -> (_coconut.typing.Callable[[str], str]):  #34 (line in Coconut source)
        if edgeCount(self) == 0:  #35 (line in Coconut source)
            return _coconut_tail_call_of(showsPrec)(d, self.fromAcyclic)  #35 (line in Coconut source)
        return _coconut_tail_call_of(showParen)(  #35 (line in Coconut source)
            d > 10,  #36 (line in Coconut source)
            lambda s: "(fromJust . toAcyclic) (" + showsPrec(0, self.fromAcyclic)(")" + s))  #37 (line in Coconut source)


    #: empty :: AdjacencyMap a

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('fromAcyclic',))  #35 (line in Coconut source)

empty: AdjacencyMap[T.Any] = AdjacencyMap(_AM.empty)  #42 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #42 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #45 (line in Coconut source)

def fromAcyclic(g: AdjacencyMap[_coconut_typevar_A_1]) -> _AM.AdjacencyMap[_coconut_typevar_A_1]:  #45 (line in Coconut source)
    """fromAcyclic :: AdjacencyMap a -> AM.AdjacencyMap a"""  #46 (line in Coconut source)
    return g.fromAcyclic  #47 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromAcyclic)  #45 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #50 (line in Coconut source)

@_coconut_tco  #51 (line in Coconut source)
def toAcyclic(g: _AM.AdjacencyMap[_coconut_typevar_A_2]) -> Maybe[AdjacencyMap[_coconut_typevar_A_2]]:  #50 (line in Coconut source)
    """toAcyclic :: Ord a => AM.AdjacencyMap a -> Maybe (AdjacencyMap a)"""  #51 (line in Coconut source)
    if _A.isAcyclic(g):  #52 (line in Coconut source)
        return _coconut_tail_call_of(Just)(AdjacencyMap(g))  #52 (line in Coconut source)
    return nothing  #52 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toAcyclic)  #50 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #55 (line in Coconut source)

@_coconut_tco  #56 (line in Coconut source)
def toAcyclicOrd(g: _AM.AdjacencyMap[_coconut_typevar_A_3]) -> AdjacencyMap[_coconut_typevar_A_3]:  #55 (line in Coconut source)
    """toAcyclicOrd :: Ord a => AM.AdjacencyMap a -> AdjacencyMap a -- with only the edges to a greater vertex"""  #56 (line in Coconut source)
    return _coconut_tail_call_of(AdjacencyMap)(_AM.AdjacencyMap(frozendict({x: _coconut.frozenset([*(y for y in ys if x < y)]) for x, ys in g.adjacencyMap.items()})))  # type: ignore  #57 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toAcyclicOrd)  #55 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #62 (line in Coconut source)

@_coconut_tco  #66 (line in Coconut source)
def shrink(g: _AM.AdjacencyMap[_coconut_typevar_A_4]) -> AdjacencyMap[_coconut_typevar_A_4]:  #62 (line in Coconut source)
    """
    shrink :: Ord a => AM.AdjacencyMap a -> AdjacencyMap a
    -- where the least vertex of each strongly connected component is there for all of it
    """  #66 (line in Coconut source)
    return _coconut_tail_call_of(AdjacencyMap)(_AM.gmap(_coconut_base_compose(_AM.vertexList, (_coconut.operator.itemgetter((0)), 0, False)), _A.scc(g)))  #67 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shrink)  #62 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #70 (line in Coconut source)

@_coconut_tco  #71 (line in Coconut source)
def scc(g: _AM.AdjacencyMap[_coconut_typevar_A_5]) -> AdjacencyMap[_NonEmptyMap[_coconut_typevar_A_5]]:  #70 (line in Coconut source)
    """scc :: Ord a => AM.AdjacencyMap a -> AdjacencyMap (NonEmpty.AdjacencyMap a)"""  #71 (line in Coconut source)
    return _coconut_tail_call_of(AdjacencyMap)(_A.scc(g))  #72 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scc)  #70 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #75 (line in Coconut source)

@_coconut_tco  #76 (line in Coconut source)
def vertex(x: _coconut_typevar_A_6) -> AdjacencyMap[_coconut_typevar_A_6]:  #75 (line in Coconut source)
    """vertex :: a -> AdjacencyMap a"""  #76 (line in Coconut source)
    return _coconut_tail_call_of(AdjacencyMap)(_AM.vertex(x))  #77 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vertex)  #75 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #80 (line in Coconut source)

@_coconut_tco  #81 (line in Coconut source)
def vertices(xs: _coconut.typing.Iterable[_coconut_typevar_A_7]) -> AdjacencyMap[_coconut_typevar_A_7]:  #80 (line in Coconut source)
    """vertices :: Ord a => [a] -> AdjacencyMap a"""  #81 (line in Coconut source)
    return _coconut_tail_call_of(AdjacencyMap)(_AM.vertices(xs))  #82 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vertices)  #80 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #85 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #85 (line in Coconut source)

@_coconut_tco  #86 (line in Coconut source)
def union(x: AdjacencyMap[_coconut_typevar_A_8], y: AdjacencyMap[_coconut_typevar_B_0]) -> AdjacencyMap[Either[_coconut_typevar_A_8, _coconut_typevar_B_0]]:  #85 (line in Coconut source)
    """union :: (Ord a, Ord b) => AdjacencyMap a -> AdjacencyMap b -> AdjacencyMap (Either a b)"""  #86 (line in Coconut source)
    return _coconut_tail_call_of(AdjacencyMap)(_AM.overlay(*_sides(x, y)))  #87 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(union)  #85 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #90 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #90 (line in Coconut source)

@_coconut_tco  #94 (line in Coconut source)
def join(x: AdjacencyMap[_coconut_typevar_A_9], y: AdjacencyMap[_coconut_typevar_B_1]) -> AdjacencyMap[Either[_coconut_typevar_A_9, _coconut_typevar_B_1]]:  #90 (line in Coconut source)
    """
    join :: (Ord a, Ord b) => AdjacencyMap a -> AdjacencyMap b -> AdjacencyMap (Either a b)
    -- both, with an edge from every vertex of x to every one of y
    """  #94 (line in Coconut source)
    return _coconut_tail_call_of(AdjacencyMap)(_AM.connect(*_sides(x, y)))  #95 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(join)  #90 (line in Coconut source)


def _sides(  #98 (line in Coconut source)
    x: AdjacencyMap[T.Any],  #99 (line in Coconut source)
    y: AdjacencyMap[T.Any]) -> (  #100 (line in Coconut source)
    _coconut.typing.Tuple[_AM.AdjacencyMap[T.Any], _AM.AdjacencyMap[T.Any]]):  #101 (line in Coconut source)
    return (_AM.gmap(Left, x.fromAcyclic), _AM.gmap(Right, y.fromAcyclic))  #102 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sides)  #98 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #105 (line in Coconut source)

@_coconut_tco  #106 (line in Coconut source)
def isSubgraphOf(x: AdjacencyMap[_coconut_typevar_A_10], y: AdjacencyMap[_coconut_typevar_A_10]) -> bool:  #105 (line in Coconut source)
    """isSubgraphOf :: Ord a => AdjacencyMap a -> AdjacencyMap a -> Bool"""  #106 (line in Coconut source)
    return _coconut_tail_call_of(_AM.isSubgraphOf)(x.fromAcyclic, y.fromAcyclic)  #107 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isSubgraphOf)  #105 (line in Coconut source)


@_coconut_tco  #110 (line in Coconut source)
def isEmpty(g: AdjacencyMap[T.Any]) -> bool:  #110 (line in Coconut source)
    """isEmpty :: AdjacencyMap a -> Bool"""  #111 (line in Coconut source)
    return _coconut_tail_call_of(_AM.isEmpty)(g.fromAcyclic)  #112 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isEmpty)  #110 (line in Coconut source)


@_coconut_tco  #115 (line in Coconut source)
def hasVertex(x: T.Any, g: AdjacencyMap[T.Any]) -> bool:  #115 (line in Coconut source)
    """hasVertex :: Ord a => a -> AdjacencyMap a -> Bool"""  #116 (line in Coconut source)
    return _coconut_tail_call_of(_AM.hasVertex)(x, g.fromAcyclic)  #117 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hasVertex)  #115 (line in Coconut source)


@_coconut_tco  #120 (line in Coconut source)
def hasEdge(x: T.Any, y: T.Any, g: AdjacencyMap[T.Any]) -> bool:  #120 (line in Coconut source)
    """hasEdge :: Ord a => a -> a -> AdjacencyMap a -> Bool"""  #121 (line in Coconut source)
    return _coconut_tail_call_of(_AM.hasEdge)(x, y, g.fromAcyclic)  #122 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hasEdge)  #120 (line in Coconut source)


@_coconut_tco  #125 (line in Coconut source)
def vertexCount(g: AdjacencyMap[T.Any]) -> int:  #125 (line in Coconut source)
    """vertexCount :: AdjacencyMap a -> Int"""  #126 (line in Coconut source)
    return _coconut_tail_call_of(_AM.vertexCount)(g.fromAcyclic)  #127 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vertexCount)  #125 (line in Coconut source)


@_coconut_tco  #130 (line in Coconut source)
def edgeCount(g: AdjacencyMap[T.Any]) -> int:  #130 (line in Coconut source)
    """edgeCount :: AdjacencyMap a -> Int"""  #131 (line in Coconut source)
    return _coconut_tail_call_of(_AM.edgeCount)(g.fromAcyclic)  #132 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(edgeCount)  #130 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #135 (line in Coconut source)

@_coconut_tco  #136 (line in Coconut source)
def vertexList(g: AdjacencyMap[_coconut_typevar_A_11]) -> T.List[_coconut_typevar_A_11]:  #135 (line in Coconut source)
    """vertexList :: AdjacencyMap a -> [a]"""  #136 (line in Coconut source)
    return _coconut_tail_call_of(_AM.vertexList)(g.fromAcyclic)  #137 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vertexList)  #135 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #140 (line in Coconut source)

@_coconut_tco  #141 (line in Coconut source)
def edgeList(g: AdjacencyMap[_coconut_typevar_A_12]) -> T.List[(_coconut.typing.Tuple[_coconut_typevar_A_12, _coconut_typevar_A_12])]:  #140 (line in Coconut source)
    """edgeList :: AdjacencyMap a -> [(a, a)]"""  #141 (line in Coconut source)
    return _coconut_tail_call_of(_AM.edgeList)(g.fromAcyclic)  #142 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(edgeList)  #140 (line in Coconut source)


_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #145 (line in Coconut source)

@_coconut_tco  #146 (line in Coconut source)
def adjacencyList(g: AdjacencyMap[_coconut_typevar_A_13]) -> T.List[(_coconut.typing.Tuple[_coconut_typevar_A_13, T.List[_coconut_typevar_A_13]])]:  #145 (line in Coconut source)
    """adjacencyList :: AdjacencyMap a -> [(a, [a])]"""  #146 (line in Coconut source)
    return _coconut_tail_call_of(_AM.adjacencyList)(g.fromAcyclic)  #147 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(adjacencyList)  #145 (line in Coconut source)


_coconut_typevar_A_14 = _coconut.typing.TypeVar("_coconut_typevar_A_14", infer_variance=True)  #150 (line in Coconut source)

@_coconut_tco  #151 (line in Coconut source)
def vertexSet(g: AdjacencyMap[_coconut_typevar_A_14]) -> T.FrozenSet[_coconut_typevar_A_14]:  #150 (line in Coconut source)
    """vertexSet :: AdjacencyMap a -> Set a"""  #151 (line in Coconut source)
    return _coconut_tail_call_of(_AM.vertexSet)(g.fromAcyclic)  #152 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vertexSet)  #150 (line in Coconut source)


_coconut_typevar_A_15 = _coconut.typing.TypeVar("_coconut_typevar_A_15", infer_variance=True)  #155 (line in Coconut source)

@_coconut_tco  #156 (line in Coconut source)
def edgeSet(g: AdjacencyMap[_coconut_typevar_A_15]) -> T.FrozenSet[(_coconut.typing.Tuple[_coconut_typevar_A_15, _coconut_typevar_A_15])]:  #155 (line in Coconut source)
    """edgeSet :: Eq a => AdjacencyMap a -> Set (a, a)"""  #156 (line in Coconut source)
    return _coconut_tail_call_of(_AM.edgeSet)(g.fromAcyclic)  #157 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(edgeSet)  #155 (line in Coconut source)


_coconut_typevar_A_16 = _coconut.typing.TypeVar("_coconut_typevar_A_16", infer_variance=True)  #160 (line in Coconut source)

@_coconut_tco  #161 (line in Coconut source)
def preSet(x: _coconut_typevar_A_16, g: AdjacencyMap[_coconut_typevar_A_16]) -> T.FrozenSet[_coconut_typevar_A_16]:  #160 (line in Coconut source)
    """preSet :: Ord a => a -> AdjacencyMap a -> Set a"""  #161 (line in Coconut source)
    return _coconut_tail_call_of(_AM.preSet)(x, g.fromAcyclic)  #162 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(preSet)  #160 (line in Coconut source)


_coconut_typevar_A_17 = _coconut.typing.TypeVar("_coconut_typevar_A_17", infer_variance=True)  #165 (line in Coconut source)

@_coconut_tco  #166 (line in Coconut source)
def postSet(x: _coconut_typevar_A_17, g: AdjacencyMap[_coconut_typevar_A_17]) -> T.FrozenSet[_coconut_typevar_A_17]:  #165 (line in Coconut source)
    """postSet :: Ord a => a -> AdjacencyMap a -> Set a"""  #166 (line in Coconut source)
    return _coconut_tail_call_of(_AM.postSet)(x, g.fromAcyclic)  #167 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(postSet)  #165 (line in Coconut source)


_coconut_typevar_A_18 = _coconut.typing.TypeVar("_coconut_typevar_A_18", infer_variance=True)  #170 (line in Coconut source)

def topSort(g: AdjacencyMap[_coconut_typevar_A_18]) -> T.List[_coconut_typevar_A_18]:  #170 (line in Coconut source)
    """topSort :: Ord a => AdjacencyMap a -> [a] -- each vertex before those that it has edges to"""  #171 (line in Coconut source)
    return _A.topSort(g.fromAcyclic).x  # type: ignore  #172 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(topSort)  #170 (line in Coconut source)


_coconut_typevar_A_19 = _coconut.typing.TypeVar("_coconut_typevar_A_19", infer_variance=True)  #175 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #175 (line in Coconut source)

@_coconut_tco  #176 (line in Coconut source)
def box(x: AdjacencyMap[_coconut_typevar_A_19], y: AdjacencyMap[_coconut_typevar_B_2]) -> AdjacencyMap[(_coconut.typing.Tuple[_coconut_typevar_A_19, _coconut_typevar_B_2])]:  #175 (line in Coconut source)
    """box :: (Ord a, Ord b) => AdjacencyMap a -> AdjacencyMap b -> AdjacencyMap (a, b)"""  #176 (line in Coconut source)
    return _coconut_tail_call_of(AdjacencyMap)(_AM.box(x.fromAcyclic, y.fromAcyclic))  #177 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(box)  #175 (line in Coconut source)


_coconut_typevar_A_20 = _coconut.typing.TypeVar("_coconut_typevar_A_20", infer_variance=True)  #180 (line in Coconut source)

@_coconut_tco  #181 (line in Coconut source)
def removeVertex(x: _coconut_typevar_A_20, g: AdjacencyMap[_coconut_typevar_A_20]) -> AdjacencyMap[_coconut_typevar_A_20]:  #180 (line in Coconut source)
    """removeVertex :: Ord a => a -> AdjacencyMap a -> AdjacencyMap a"""  #181 (line in Coconut source)
    return _coconut_tail_call_of(AdjacencyMap)(_AM.removeVertex(x, g.fromAcyclic))  #182 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(removeVertex)  #180 (line in Coconut source)


_coconut_typevar_A_21 = _coconut.typing.TypeVar("_coconut_typevar_A_21", infer_variance=True)  #185 (line in Coconut source)

@_coconut_tco  #186 (line in Coconut source)
def removeEdge(x: _coconut_typevar_A_21, y: _coconut_typevar_A_21, g: AdjacencyMap[_coconut_typevar_A_21]) -> AdjacencyMap[_coconut_typevar_A_21]:  #185 (line in Coconut source)
    """removeEdge :: Ord a => a -> a -> AdjacencyMap a -> AdjacencyMap a"""  #186 (line in Coconut source)
    return _coconut_tail_call_of(AdjacencyMap)(_AM.removeEdge(x, y, g.fromAcyclic))  #187 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(removeEdge)  #185 (line in Coconut source)


_coconut_typevar_A_22 = _coconut.typing.TypeVar("_coconut_typevar_A_22", infer_variance=True)  #190 (line in Coconut source)

@_coconut_tco  #191 (line in Coconut source)
def transpose(g: AdjacencyMap[_coconut_typevar_A_22]) -> AdjacencyMap[_coconut_typevar_A_22]:  #190 (line in Coconut source)
    """transpose :: Ord a => AdjacencyMap a -> AdjacencyMap a"""  #191 (line in Coconut source)
    return _coconut_tail_call_of(AdjacencyMap)(_AM.transpose(g.fromAcyclic))  #192 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(transpose)  #190 (line in Coconut source)


_coconut_typevar_A_23 = _coconut.typing.TypeVar("_coconut_typevar_A_23", infer_variance=True)  #195 (line in Coconut source)

@_coconut_tco  #196 (line in Coconut source)
def induce(pred: _coconut.typing.Callable[[_coconut_typevar_A_23], bool], g: AdjacencyMap[_coconut_typevar_A_23]) -> AdjacencyMap[_coconut_typevar_A_23]:  #195 (line in Coconut source)
    """induce :: (a -> Bool) -> AdjacencyMap a -> AdjacencyMap a"""  #196 (line in Coconut source)
    return _coconut_tail_call_of(AdjacencyMap)(_AM.induce(pred, g.fromAcyclic))  #197 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(induce)  #195 (line in Coconut source)


_coconut_typevar_A_24 = _coconut.typing.TypeVar("_coconut_typevar_A_24", infer_variance=True)  #200 (line in Coconut source)

@_coconut_tco  #201 (line in Coconut source)
def induceJust(g: AdjacencyMap[Maybe[_coconut_typevar_A_24]]) -> AdjacencyMap[_coconut_typevar_A_24]:  #200 (line in Coconut source)
    """induceJust :: Ord a => AdjacencyMap (Maybe a) -> AdjacencyMap a"""  #201 (line in Coconut source)
    return _coconut_tail_call_of(AdjacencyMap)(_AM.induceJust(g.fromAcyclic))  #202 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(induceJust)  #200 (line in Coconut source)


_coconut_typevar_A_25 = _coconut.typing.TypeVar("_coconut_typevar_A_25", infer_variance=True)  #205 (line in Coconut source)

@_coconut_tco  #206 (line in Coconut source)
def transitiveClosure(g: AdjacencyMap[_coconut_typevar_A_25]) -> AdjacencyMap[_coconut_typevar_A_25]:  #205 (line in Coconut source)
    """transitiveClosure :: Ord a => AdjacencyMap a -> AdjacencyMap a"""  #206 (line in Coconut source)
    return _coconut_tail_call_of(AdjacencyMap)(_AM.transitiveClosure(g.fromAcyclic))  #207 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(transitiveClosure)  #205 (line in Coconut source)


@_coconut_tco  #210 (line in Coconut source)
def consistent(g: AdjacencyMap[T.Any]) -> bool:  #210 (line in Coconut source)
    """consistent :: Ord a => AdjacencyMap a -> Bool"""  #211 (line in Coconut source)
    if TYPE_CHECKING:  #212 (line in Coconut source)
        return _AM.consistent(g.fromAcyclic) and _A.isAcyclic(g.fromAcyclic)  #212 (line in Coconut source)
    else:  #212 (line in Coconut source)
        _coconut_tail_operand_0 = _AM.consistent(g.fromAcyclic)  #212 (line in Coconut source)
        if not _coconut_tail_operand_0:  #212 (line in Coconut source)
            return _coconut_tail_operand_0  #212 (line in Coconut source)
        return _coconut_tail_call_of(_A.isAcyclic)(g.fromAcyclic)  #212 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(consistent)  #210 (line in Coconut source)


__all__ = [  #215 (line in Coconut source)
    "fromAcyclic",  #216 (line in Coconut source)
    "AdjacencyMap",  #217 (line in Coconut source)
    "empty",  #218 (line in Coconut source)
    "toAcyclic",  #219 (line in Coconut source)
    "toAcyclicOrd",  #220 (line in Coconut source)
    "shrink",  #221 (line in Coconut source)
    "scc",  #222 (line in Coconut source)
    "vertex",  #223 (line in Coconut source)
    "vertices",  #224 (line in Coconut source)
    "union",  #225 (line in Coconut source)
    "join",  #226 (line in Coconut source)
    "isSubgraphOf",  #227 (line in Coconut source)
    "isEmpty",  #228 (line in Coconut source)
    "hasVertex",  #229 (line in Coconut source)
    "hasEdge",  #230 (line in Coconut source)
    "vertexCount",  #231 (line in Coconut source)
    "edgeCount",  #232 (line in Coconut source)
    "vertexList",  #233 (line in Coconut source)
    "edgeList",  #234 (line in Coconut source)
    "adjacencyList",  #235 (line in Coconut source)
    "vertexSet",  #236 (line in Coconut source)
    "edgeSet",  #237 (line in Coconut source)
    "preSet",  #238 (line in Coconut source)
    "postSet",  #239 (line in Coconut source)
    "topSort",  #240 (line in Coconut source)
    "box",  #241 (line in Coconut source)
    "removeVertex",  #242 (line in Coconut source)
    "removeEdge",  #243 (line in Coconut source)
    "transpose",  #244 (line in Coconut source)
    "induce",  #245 (line in Coconut source)
    "induceJust",  #246 (line in Coconut source)
    "transitiveClosure",  #247 (line in Coconut source)
    "consistent"]  #248 (line in Coconut source)
