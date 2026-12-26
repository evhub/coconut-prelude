#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x5bbad406

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../../prelude-source/Algebra/Graph/NonEmpty/AdjacencyMap.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Algebra.Graph.NonEmpty.AdjacencyMap (from the algebraic-graphs package):
graphs that have at least one vertex.

One is also an Algebra.Graph.AdjacencyMap, so all of the functions of those
take it too. What's here is what's different: functions that end in a 1 take
or give a NonEmpty, and the rest, whose graphs are of the type that they're
given, are the same.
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



if TYPE_CHECKING:  #11 (line in Coconut source)
    import typing as T  #11 (line in Coconut source)
else:  #11 (line in Coconut source)
    try:  #11 (line in Coconut source)
        T = _coconut.typing  #11 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #11 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #11 (line in Coconut source)

from prelude.base.types import Just  #13 (line in Coconut source)
from prelude.base.types import Maybe  #13 (line in Coconut source)
from prelude.base.types import nothing  #13 (line in Coconut source)
from prelude.Data.List.NonEmpty import NonEmpty  #14 (line in Coconut source)
from prelude.Data.List.NonEmpty import fromList as _nonempty  #15 (line in Coconut source)
from prelude.Data.List.NonEmpty import toList as _all  #15 (line in Coconut source)
from prelude.Data.Tree import Node  #16 (line in Coconut source)
from prelude.Algebra.Graph.Internal import showGraph  #17 (line in Coconut source)
from prelude.Algebra.Graph.AdjacencyMap import overlay  # NOQA (re-exported)  #18 (line in Coconut source)
from prelude.Algebra.Graph.AdjacencyMap import connect  # NOQA (re-exported)  #18 (line in Coconut source)
from prelude.Algebra.Graph.AdjacencyMap import isSubgraphOf  # NOQA (re-exported)  #18 (line in Coconut source)
from prelude.Algebra.Graph.AdjacencyMap import hasVertex  # NOQA (re-exported)  #18 (line in Coconut source)
from prelude.Algebra.Graph.AdjacencyMap import hasEdge  # NOQA (re-exported)  #18 (line in Coconut source)
from prelude.Algebra.Graph.AdjacencyMap import vertexCount  # NOQA (re-exported)  #18 (line in Coconut source)
from prelude.Algebra.Graph.AdjacencyMap import edgeCount  # NOQA (re-exported)  #18 (line in Coconut source)
from prelude.Algebra.Graph.AdjacencyMap import edgeList  # NOQA (re-exported)  #18 (line in Coconut source)
from prelude.Algebra.Graph.AdjacencyMap import vertexSet  # NOQA (re-exported)  #18 (line in Coconut source)
from prelude.Algebra.Graph.AdjacencyMap import edgeSet  # NOQA (re-exported)  #18 (line in Coconut source)
from prelude.Algebra.Graph.AdjacencyMap import preSet  # NOQA (re-exported)  #18 (line in Coconut source)
from prelude.Algebra.Graph.AdjacencyMap import postSet  # NOQA (re-exported)  #18 (line in Coconut source)
from prelude.Algebra.Graph.AdjacencyMap import removeEdge  # NOQA (re-exported)  #18 (line in Coconut source)
from prelude.Algebra.Graph.AdjacencyMap import replaceVertex  # NOQA (re-exported)  #18 (line in Coconut source)
from prelude.Algebra.Graph.AdjacencyMap import mergeVertices  # NOQA (re-exported)  #18 (line in Coconut source)
from prelude.Algebra.Graph.AdjacencyMap import transpose  # NOQA (re-exported)  #18 (line in Coconut source)
from prelude.Algebra.Graph.AdjacencyMap import closure  # NOQA (re-exported)  #18 (line in Coconut source)
from prelude.Algebra.Graph.AdjacencyMap import reflexiveClosure  # NOQA (re-exported)  #18 (line in Coconut source)
from prelude.Algebra.Graph.AdjacencyMap import symmetricClosure  # NOQA (re-exported)  #18 (line in Coconut source)
from prelude.Algebra.Graph.AdjacencyMap import transitiveClosure  # NOQA (re-exported)  #18 (line in Coconut source)
from prelude.Algebra.Graph.AdjacencyMap import consistent  # NOQA (re-exported)  #18 (line in Coconut source)
import prelude.Algebra.Graph.AdjacencyMap as _AM  #23 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #26 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #40 (line in Coconut source)
class AdjacencyMap(_AM.AdjacencyMap[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #26 (line in Coconut source)
    """
    newtype AdjacencyMap a = NAM {am :: AM.AdjacencyMap a}
    """  #29 (line in Coconut source)
    __slots__ = ()  #30 (line in Coconut source)

    @_coconut_tco  #32 (line in Coconut source)
    def __showsPrec__(  #32 (line in Coconut source)
        self,  #33 (line in Coconut source)
        d: int) -> (  #34 (line in Coconut source)
        _coconut.typing.Callable[[str], str]):  #35 (line in Coconut source)
        return _coconut_tail_call_of(showGraph)(d, ("vertex", "vertices1", "edge", "edges1"), (  #35 (line in Coconut source)
            _AM.vertexList(self), _AM.edgeList(self), _AM._in_edges(self)))  #36 (line in Coconut source)


    @staticmethod  #39 (line in Coconut source)
    @_coconut_tco  #40 (line in Coconut source)
    def __vertex__(x: _coconut_typevar_B_0) -> AdjacencyMap[_coconut_typevar_B_0]:  #40 (line in Coconut source)
        return _coconut_tail_call_of(vertex)(x)  #40 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #40 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #40 (line in Coconut source)

def _checked(g: _AM.AdjacencyMap[T.Any]) -> AdjacencyMap[T.Any]:  #43 (line in Coconut source)
    if _AM.isEmpty(g):  #44 (line in Coconut source)
        raise ValueError("Algebra.Graph.NonEmpty.AdjacencyMap: empty graph")  #45 (line in Coconut source)
    return AdjacencyMap(g.adjacencyMap)  #46 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_checked)  #43 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #49 (line in Coconut source)

@_coconut_tco  #50 (line in Coconut source)
def toNonEmpty(g: _AM.AdjacencyMap[_coconut_typevar_A_1]) -> Maybe[AdjacencyMap[_coconut_typevar_A_1]]:  #49 (line in Coconut source)
    """toNonEmpty :: AM.AdjacencyMap a -> Maybe (AdjacencyMap a)"""  #50 (line in Coconut source)
    if _AM.isEmpty(g):  #51 (line in Coconut source)
        return nothing  #51 (line in Coconut source)
    return _coconut_tail_call_of(Just)(AdjacencyMap(g.adjacencyMap))  #51 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toNonEmpty)  #49 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #54 (line in Coconut source)

@_coconut_tco  #55 (line in Coconut source)
def fromNonEmpty(g: AdjacencyMap[_coconut_typevar_A_2]) -> _AM.AdjacencyMap[_coconut_typevar_A_2]:  #54 (line in Coconut source)
    """fromNonEmpty :: AdjacencyMap a -> AM.AdjacencyMap a"""  #55 (line in Coconut source)
    return _coconut_tail_call_of(_AM.AdjacencyMap)(g.adjacencyMap)  #56 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromNonEmpty)  #54 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #59 (line in Coconut source)

@_coconut_tco  #60 (line in Coconut source)
def vertex(x: _coconut_typevar_A_3) -> AdjacencyMap[_coconut_typevar_A_3]:  #59 (line in Coconut source)
    """vertex :: a -> AdjacencyMap a"""  #60 (line in Coconut source)
    return _coconut_tail_call_of(_checked)(_AM.vertex(x))  #61 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vertex)  #59 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #64 (line in Coconut source)

@_coconut_tco  #65 (line in Coconut source)
def edge(x: _coconut_typevar_A_4, y: _coconut_typevar_A_4) -> AdjacencyMap[_coconut_typevar_A_4]:  #64 (line in Coconut source)
    """edge :: Ord a => a -> a -> AdjacencyMap a"""  #65 (line in Coconut source)
    return _coconut_tail_call_of(_checked)(_AM.edge(x, y))  #66 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(edge)  #64 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #69 (line in Coconut source)

@_coconut_tco  #70 (line in Coconut source)
def vertices1(xs: NonEmpty[_coconut_typevar_A_5]) -> AdjacencyMap[_coconut_typevar_A_5]:  #69 (line in Coconut source)
    """vertices1 :: Ord a => NonEmpty a -> AdjacencyMap a"""  #70 (line in Coconut source)
    return _coconut_tail_call_of(_checked)(_AM.vertices(_all(xs)))  #71 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vertices1)  #69 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #74 (line in Coconut source)

@_coconut_tco  #75 (line in Coconut source)
def edges1(xs: NonEmpty[(_coconut.typing.Tuple[_coconut_typevar_A_6, _coconut_typevar_A_6])]) -> AdjacencyMap[_coconut_typevar_A_6]:  #74 (line in Coconut source)
    """edges1 :: Ord a => NonEmpty (a, a) -> AdjacencyMap a"""  #75 (line in Coconut source)
    return _coconut_tail_call_of(_checked)(_AM.edges(_all(xs)))  #76 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(edges1)  #74 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #79 (line in Coconut source)

@_coconut_tco  #80 (line in Coconut source)
def overlays1(graphs: NonEmpty[AdjacencyMap[_coconut_typevar_A_7]]) -> AdjacencyMap[_coconut_typevar_A_7]:  #79 (line in Coconut source)
    """overlays1 :: Ord a => NonEmpty (AdjacencyMap a) -> AdjacencyMap a"""  #80 (line in Coconut source)
    return _coconut_tail_call_of(_checked)(_AM.overlays(_all(graphs)))  #81 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(overlays1)  #79 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #84 (line in Coconut source)

@_coconut_tco  #85 (line in Coconut source)
def connects1(graphs: NonEmpty[AdjacencyMap[_coconut_typevar_A_8]]) -> AdjacencyMap[_coconut_typevar_A_8]:  #84 (line in Coconut source)
    """connects1 :: Ord a => NonEmpty (AdjacencyMap a) -> AdjacencyMap a"""  #85 (line in Coconut source)
    return _coconut_tail_call_of(_checked)(_AM.connects(_all(graphs)))  #86 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(connects1)  #84 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #89 (line in Coconut source)

@_coconut_tco  #90 (line in Coconut source)
def vertexList1(g: AdjacencyMap[_coconut_typevar_A_9]) -> NonEmpty[_coconut_typevar_A_9]:  #89 (line in Coconut source)
    """vertexList1 :: AdjacencyMap a -> NonEmpty a"""  #90 (line in Coconut source)
    return _coconut_tail_call_of(_nonempty)(_AM.vertexList(g))  #91 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vertexList1)  #89 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #94 (line in Coconut source)

@_coconut_tco  #95 (line in Coconut source)
def path1(xs: NonEmpty[_coconut_typevar_A_10]) -> AdjacencyMap[_coconut_typevar_A_10]:  #94 (line in Coconut source)
    """path1 :: Ord a => NonEmpty a -> AdjacencyMap a"""  #95 (line in Coconut source)
    return _coconut_tail_call_of(_checked)(_AM.path(_all(xs)))  #96 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(path1)  #94 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #99 (line in Coconut source)

@_coconut_tco  #100 (line in Coconut source)
def circuit1(xs: NonEmpty[_coconut_typevar_A_11]) -> AdjacencyMap[_coconut_typevar_A_11]:  #99 (line in Coconut source)
    """circuit1 :: Ord a => NonEmpty a -> AdjacencyMap a"""  #100 (line in Coconut source)
    return _coconut_tail_call_of(_checked)(_AM.circuit(_all(xs)))  #101 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(circuit1)  #99 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #104 (line in Coconut source)

@_coconut_tco  #105 (line in Coconut source)
def clique1(xs: NonEmpty[_coconut_typevar_A_12]) -> AdjacencyMap[_coconut_typevar_A_12]:  #104 (line in Coconut source)
    """clique1 :: Ord a => NonEmpty a -> AdjacencyMap a"""  #105 (line in Coconut source)
    return _coconut_tail_call_of(_checked)(_AM.clique(_all(xs)))  #106 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(clique1)  #104 (line in Coconut source)


_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #109 (line in Coconut source)

@_coconut_tco  #110 (line in Coconut source)
def biclique1(xs: NonEmpty[_coconut_typevar_A_13], ys: NonEmpty[_coconut_typevar_A_13]) -> AdjacencyMap[_coconut_typevar_A_13]:  #109 (line in Coconut source)
    """biclique1 :: Ord a => NonEmpty a -> NonEmpty a -> AdjacencyMap a"""  #110 (line in Coconut source)
    return _coconut_tail_call_of(_checked)(_AM.biclique(_all(xs), _all(ys)))  #111 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(biclique1)  #109 (line in Coconut source)


_coconut_typevar_A_14 = _coconut.typing.TypeVar("_coconut_typevar_A_14", infer_variance=True)  #114 (line in Coconut source)

@_coconut_tco  #115 (line in Coconut source)
def star(x: _coconut_typevar_A_14, ys: _coconut.typing.Iterable[_coconut_typevar_A_14]) -> AdjacencyMap[_coconut_typevar_A_14]:  #114 (line in Coconut source)
    """star :: Ord a => a -> [a] -> AdjacencyMap a"""  #115 (line in Coconut source)
    return _coconut_tail_call_of(_checked)(_AM.star(x, ys))  #116 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(star)  #114 (line in Coconut source)


_coconut_typevar_A_15 = _coconut.typing.TypeVar("_coconut_typevar_A_15", infer_variance=True)  #119 (line in Coconut source)

@_coconut_tco  #120 (line in Coconut source)
def stars1(xs: NonEmpty[(_coconut.typing.Tuple[_coconut_typevar_A_15, _coconut.typing.Iterable[_coconut_typevar_A_15]])]) -> AdjacencyMap[_coconut_typevar_A_15]:  #119 (line in Coconut source)
    """stars1 :: Ord a => NonEmpty (a, [a]) -> AdjacencyMap a"""  #120 (line in Coconut source)
    return _coconut_tail_call_of(_checked)(_AM.stars(_all(xs)))  #121 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(stars1)  #119 (line in Coconut source)


_coconut_typevar_A_16 = _coconut.typing.TypeVar("_coconut_typevar_A_16", infer_variance=True)  #124 (line in Coconut source)

@_coconut_tco  #125 (line in Coconut source)
def tree(t: Node[_coconut_typevar_A_16]) -> AdjacencyMap[_coconut_typevar_A_16]:  #124 (line in Coconut source)
    """tree :: Ord a => Tree a -> AdjacencyMap a"""  #125 (line in Coconut source)
    return _coconut_tail_call_of(_checked)(_AM.tree(t))  #126 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tree)  #124 (line in Coconut source)


_coconut_typevar_A_17 = _coconut.typing.TypeVar("_coconut_typevar_A_17", infer_variance=True)  #129 (line in Coconut source)

@_coconut_tco  #130 (line in Coconut source)
def removeVertex1(x: _coconut_typevar_A_17, g: AdjacencyMap[_coconut_typevar_A_17]) -> Maybe[AdjacencyMap[_coconut_typevar_A_17]]:  #129 (line in Coconut source)
    """removeVertex1 :: Ord a => a -> AdjacencyMap a -> Maybe (AdjacencyMap a)"""  #130 (line in Coconut source)
    return _coconut_tail_call_of(toNonEmpty)(_AM.removeVertex(x, g))  #131 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(removeVertex1)  #129 (line in Coconut source)


_coconut_typevar_A_18 = _coconut.typing.TypeVar("_coconut_typevar_A_18", infer_variance=True)  #134 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #134 (line in Coconut source)

@_coconut_tco  #135 (line in Coconut source)
def gmap(func: _coconut.typing.Callable[[_coconut_typevar_A_18], _coconut_typevar_B_1], g: AdjacencyMap[_coconut_typevar_A_18]) -> AdjacencyMap[_coconut_typevar_B_1]:  #134 (line in Coconut source)
    """gmap :: (Ord a, Ord b) => (a -> b) -> AdjacencyMap a -> AdjacencyMap b"""  #135 (line in Coconut source)
    return _coconut_tail_call_of(_checked)(_AM.gmap(func, g))  #136 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(gmap)  #134 (line in Coconut source)


_coconut_typevar_A_19 = _coconut.typing.TypeVar("_coconut_typevar_A_19", infer_variance=True)  #139 (line in Coconut source)

@_coconut_tco  #140 (line in Coconut source)
def induce1(pred: _coconut.typing.Callable[[_coconut_typevar_A_19], bool], g: AdjacencyMap[_coconut_typevar_A_19]) -> Maybe[AdjacencyMap[_coconut_typevar_A_19]]:  #139 (line in Coconut source)
    """induce1 :: (a -> Bool) -> AdjacencyMap a -> Maybe (AdjacencyMap a)"""  #140 (line in Coconut source)
    return _coconut_tail_call_of(toNonEmpty)(_AM.induce(pred, g))  #141 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(induce1)  #139 (line in Coconut source)


_coconut_typevar_A_20 = _coconut.typing.TypeVar("_coconut_typevar_A_20", infer_variance=True)  #144 (line in Coconut source)

@_coconut_tco  #145 (line in Coconut source)
def induceJust1(g: AdjacencyMap[Maybe[_coconut_typevar_A_20]]) -> Maybe[AdjacencyMap[_coconut_typevar_A_20]]:  #144 (line in Coconut source)
    """induceJust1 :: Ord a => AdjacencyMap (Maybe a) -> Maybe (AdjacencyMap a)"""  #145 (line in Coconut source)
    return _coconut_tail_call_of(toNonEmpty)(_AM.induceJust(g))  #146 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(induceJust1)  #144 (line in Coconut source)


__all__ = [  #149 (line in Coconut source)
    "AdjacencyMap",  #150 (line in Coconut source)
    "toNonEmpty",  #151 (line in Coconut source)
    "fromNonEmpty",  #152 (line in Coconut source)
    "vertex",  #153 (line in Coconut source)
    "edge",  #154 (line in Coconut source)
    "vertices1",  #155 (line in Coconut source)
    "edges1",  #156 (line in Coconut source)
    "overlays1",  #157 (line in Coconut source)
    "connects1",  #158 (line in Coconut source)
    "vertexList1",  #159 (line in Coconut source)
    "path1",  #160 (line in Coconut source)
    "circuit1",  #161 (line in Coconut source)
    "clique1",  #162 (line in Coconut source)
    "biclique1",  #163 (line in Coconut source)
    "star",  #164 (line in Coconut source)
    "stars1",  #165 (line in Coconut source)
    "tree",  #166 (line in Coconut source)
    "removeVertex1",  #167 (line in Coconut source)
    "gmap",  #168 (line in Coconut source)
    "induce1",  #169 (line in Coconut source)
    "induceJust1",  #170 (line in Coconut source)
    "overlay",  #171 (line in Coconut source)
    "connect",  #172 (line in Coconut source)
    "isSubgraphOf",  #173 (line in Coconut source)
    "hasVertex",  #174 (line in Coconut source)
    "hasEdge",  #175 (line in Coconut source)
    "vertexCount",  #176 (line in Coconut source)
    "edgeCount",  #177 (line in Coconut source)
    "edgeList",  #178 (line in Coconut source)
    "vertexSet",  #179 (line in Coconut source)
    "edgeSet",  #180 (line in Coconut source)
    "preSet",  #181 (line in Coconut source)
    "postSet",  #182 (line in Coconut source)
    "removeEdge",  #183 (line in Coconut source)
    "replaceVertex",  #184 (line in Coconut source)
    "mergeVertices",  #185 (line in Coconut source)
    "transpose",  #186 (line in Coconut source)
    "closure",  #187 (line in Coconut source)
    "reflexiveClosure",  #188 (line in Coconut source)
    "symmetricClosure",  #189 (line in Coconut source)
    "transitiveClosure",  #190 (line in Coconut source)
    "consistent"]  #191 (line in Coconut source)
