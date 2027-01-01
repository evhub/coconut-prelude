#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x5180dd0d

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../../prelude-source/Algebra/Graph/NonEmpty/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Algebra.Graph.NonEmpty (from the algebraic-graphs package): graph expressions
without empty, which always have a vertex.

    toNonEmpty(vertex(1) + G.empty)  # Just(Vertex(1))
    path1(NonEmpty(1, [2, 3])) == edge(1, 2) + edge(2, 3)

They're Algebra.Graph's own expressions, so its functions take them. What's
here is what's different: a function that ends in a 1 takes or gives a
NonEmpty, so it can't make an empty graph, or gives a Maybe if it could.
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



from prelude.base.types import Just  #13 (line in Coconut source)
from prelude.base.types import Maybe  #13 (line in Coconut source)
from prelude.base.types import nothing  #13 (line in Coconut source)
from prelude.Algebra.Graph import Connect  #14 (line in Coconut source)
from prelude.Algebra.Graph import Graph  #14 (line in Coconut source)
from prelude.Algebra.Graph import Overlay  #14 (line in Coconut source)
from prelude.Algebra.Graph import Vertex  #14 (line in Coconut source)
from prelude.Algebra.Graph import Empty as _Empty  #15 (line in Coconut source)
from prelude.Data.List.NonEmpty import NonEmpty  #16 (line in Coconut source)
from prelude.Data.List.NonEmpty import fromList as _nonempty  #17 (line in Coconut source)
from prelude.Data.List.NonEmpty import toList as _all  #17 (line in Coconut source)
from prelude.Algebra.Graph import vertex  #18 (line in Coconut source)
from prelude.Algebra.Graph import edge  #18 (line in Coconut source)
from prelude.Algebra.Graph import overlay  #18 (line in Coconut source)
from prelude.Algebra.Graph import connect  #18 (line in Coconut source)
from prelude.Algebra.Graph import isSubgraphOf  #18 (line in Coconut source)
from prelude.Algebra.Graph import isSameAs  #18 (line in Coconut source)
from prelude.Algebra.Graph import size  #18 (line in Coconut source)
from prelude.Algebra.Graph import hasVertex  #18 (line in Coconut source)
from prelude.Algebra.Graph import hasEdge  #18 (line in Coconut source)
from prelude.Algebra.Graph import vertexCount  #18 (line in Coconut source)
from prelude.Algebra.Graph import edgeCount  #18 (line in Coconut source)
from prelude.Algebra.Graph import edgeList  #18 (line in Coconut source)
from prelude.Algebra.Graph import vertexSet  #18 (line in Coconut source)
from prelude.Algebra.Graph import edgeSet  #18 (line in Coconut source)
from prelude.Algebra.Graph import star  #18 (line in Coconut source)
from prelude.Algebra.Graph import tree  #18 (line in Coconut source)
from prelude.Algebra.Graph import removeEdge  #18 (line in Coconut source)
from prelude.Algebra.Graph import replaceVertex  #18 (line in Coconut source)
from prelude.Algebra.Graph import mergeVertices  #18 (line in Coconut source)
from prelude.Algebra.Graph import transpose  #18 (line in Coconut source)
from prelude.Algebra.Graph import box  #18 (line in Coconut source)
from prelude.Algebra.Graph import simplify  #18 (line in Coconut source)
from prelude.Algebra.Graph import sparsify  #18 (line in Coconut source)
from prelude.Algebra.Graph import sparsifyKL  #18 (line in Coconut source)
import prelude.Algebra.Graph as _G  #42 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #45 (line in Coconut source)

@_coconut_tco  #46 (line in Coconut source)
def toNonEmpty(g: Graph[_coconut_typevar_A_0]) -> Maybe[Graph[_coconut_typevar_A_0]]:  #45 (line in Coconut source)
    """toNonEmpty :: G.Graph a -> Maybe (Graph a)"""  #46 (line in Coconut source)
    without = _G.induce(const(True), g)  #47 (line in Coconut source)
    if (isinstance)(without, _Empty):  #48 (line in Coconut source)
        return nothing  #48 (line in Coconut source)
    return _coconut_tail_call_of(Just)(without)  #48 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toNonEmpty)  #45 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #51 (line in Coconut source)

@_coconut_tco  #52 (line in Coconut source)
def overlay1(x: Graph[_coconut_typevar_A_1], y: Graph[_coconut_typevar_A_1]) -> Graph[_coconut_typevar_A_1]:  #51 (line in Coconut source)
    """overlay1 :: G.Graph a -> Graph a -> Graph a -- where only the second is sure to be nonempty"""  #52 (line in Coconut source)
    _coconut_case_match_to_0 = toNonEmpty(x)  #53 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #54 (line in Coconut source)
    if TYPE_CHECKING:  #54 (line in Coconut source)
        _coconut_match_set_name_first = _coconut.unmatched  #54 (line in Coconut source)
        first = _coconut.unmatched  #54 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #54 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #54 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #54 (line in Coconut source)
            _coconut_match_set_name_first = _coconut_match_temp_0[0]  #54 (line in Coconut source)
            _coconut_case_match_check_0 = True  #54 (line in Coconut source)
    if _coconut_case_match_check_0:  #54 (line in Coconut source)
        first = _coconut_match_set_name_first  #54 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #54 (line in Coconut source)
        return _coconut_tail_call_of(Overlay)(first, y)  #54 (line in Coconut source)
    return y  #55 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(overlay1)  #51 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #58 (line in Coconut source)

@_coconut_tco  #59 (line in Coconut source)
def vertices1(xs: NonEmpty[_coconut_typevar_A_2]) -> Graph[_coconut_typevar_A_2]:  #58 (line in Coconut source)
    """vertices1 :: NonEmpty a -> Graph a"""  #59 (line in Coconut source)
    return _coconut_tail_call_of(_G.vertices)(_all(xs))  #60 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vertices1)  #58 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #63 (line in Coconut source)

@_coconut_tco  #64 (line in Coconut source)
def edges1(xs: NonEmpty[(_coconut.typing.Tuple[_coconut_typevar_A_3, _coconut_typevar_A_3])]) -> Graph[_coconut_typevar_A_3]:  #63 (line in Coconut source)
    """edges1 :: NonEmpty (a, a) -> Graph a"""  #64 (line in Coconut source)
    return _coconut_tail_call_of(_G.edges)(_all(xs))  #65 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(edges1)  #63 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #68 (line in Coconut source)

@_coconut_tco  #69 (line in Coconut source)
def overlays1(graphs: NonEmpty[Graph[_coconut_typevar_A_4]]) -> Graph[_coconut_typevar_A_4]:  #68 (line in Coconut source)
    """overlays1 :: NonEmpty (Graph a) -> Graph a"""  #69 (line in Coconut source)
    return _coconut_tail_call_of(_G.overlays)(_all(graphs))  #70 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(overlays1)  #68 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #73 (line in Coconut source)

@_coconut_tco  #74 (line in Coconut source)
def connects1(graphs: NonEmpty[Graph[_coconut_typevar_A_5]]) -> Graph[_coconut_typevar_A_5]:  #73 (line in Coconut source)
    """connects1 :: NonEmpty (Graph a) -> Graph a"""  #74 (line in Coconut source)
    return _coconut_tail_call_of(_G.connects)(_all(graphs))  #75 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(connects1)  #73 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #78 (line in Coconut source)
_coconut_typevar_R_0 = _coconut.typing.TypeVar("_coconut_typevar_R_0", infer_variance=True)  #78 (line in Coconut source)

@_coconut_tco  #79 (line in Coconut source)
def foldg1(v: _coconut.typing.Callable[[_coconut_typevar_A_6], _coconut_typevar_R_0], o: _coconut.typing.Callable[[_coconut_typevar_R_0, _coconut_typevar_R_0], _coconut_typevar_R_0], c: _coconut.typing.Callable[[_coconut_typevar_R_0, _coconut_typevar_R_0], _coconut_typevar_R_0], g: Graph[_coconut_typevar_A_6]) -> _coconut_typevar_R_0:  #78 (line in Coconut source)
    """foldg1 :: (a -> b) -> (b -> b -> b) -> (b -> b -> b) -> Graph a -> b"""  #79 (line in Coconut source)
    return _coconut_tail_call_of(_G.foldg)(None, v, o, c, g)  # type: ignore  #80 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldg1)  #78 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #83 (line in Coconut source)

@_coconut_tco  #84 (line in Coconut source)
def vertexList1(g: Graph[_coconut_typevar_A_7]) -> NonEmpty[_coconut_typevar_A_7]:  #83 (line in Coconut source)
    """vertexList1 :: Ord a => Graph a -> NonEmpty a"""  #84 (line in Coconut source)
    return _coconut_tail_call_of(_nonempty)(_G.vertexList(g))  #85 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vertexList1)  #83 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #88 (line in Coconut source)

@_coconut_tco  #89 (line in Coconut source)
def path1(xs: NonEmpty[_coconut_typevar_A_8]) -> Graph[_coconut_typevar_A_8]:  #88 (line in Coconut source)
    """path1 :: NonEmpty a -> Graph a"""  #89 (line in Coconut source)
    return _coconut_tail_call_of(_G.path)(_all(xs))  #90 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(path1)  #88 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #93 (line in Coconut source)

@_coconut_tco  #94 (line in Coconut source)
def circuit1(xs: NonEmpty[_coconut_typevar_A_9]) -> Graph[_coconut_typevar_A_9]:  #93 (line in Coconut source)
    """circuit1 :: NonEmpty a -> Graph a"""  #94 (line in Coconut source)
    return _coconut_tail_call_of(_G.circuit)(_all(xs))  #95 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(circuit1)  #93 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #98 (line in Coconut source)

@_coconut_tco  #99 (line in Coconut source)
def clique1(xs: NonEmpty[_coconut_typevar_A_10]) -> Graph[_coconut_typevar_A_10]:  #98 (line in Coconut source)
    """clique1 :: NonEmpty a -> Graph a"""  #99 (line in Coconut source)
    return _coconut_tail_call_of(_G.clique)(_all(xs))  #100 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(clique1)  #98 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #103 (line in Coconut source)

@_coconut_tco  #104 (line in Coconut source)
def biclique1(xs: NonEmpty[_coconut_typevar_A_11], ys: NonEmpty[_coconut_typevar_A_11]) -> Graph[_coconut_typevar_A_11]:  #103 (line in Coconut source)
    """biclique1 :: NonEmpty a -> NonEmpty a -> Graph a"""  #104 (line in Coconut source)
    return _coconut_tail_call_of(_G.biclique)(_all(xs), _all(ys))  #105 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(biclique1)  #103 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #108 (line in Coconut source)

@_coconut_tco  #109 (line in Coconut source)
def stars1(xs: NonEmpty[(_coconut.typing.Tuple[_coconut_typevar_A_12, _coconut.typing.Iterable[_coconut_typevar_A_12]])]) -> Graph[_coconut_typevar_A_12]:  #108 (line in Coconut source)
    """stars1 :: NonEmpty (a, [a]) -> Graph a"""  #109 (line in Coconut source)
    return _coconut_tail_call_of(_G.stars)(_all(xs))  #110 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(stars1)  #108 (line in Coconut source)


_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #113 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #113 (line in Coconut source)

@_coconut_tco  #114 (line in Coconut source)
def mesh1(xs: NonEmpty[_coconut_typevar_A_13], ys: NonEmpty[_coconut_typevar_B_0]) -> Graph[(_coconut.typing.Tuple[_coconut_typevar_A_13, _coconut_typevar_B_0])]:  #113 (line in Coconut source)
    """mesh1 :: NonEmpty a -> NonEmpty b -> Graph (a, b)"""  #114 (line in Coconut source)
    return _coconut_tail_call_of(_G.mesh)(_all(xs), _all(ys))  #115 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mesh1)  #113 (line in Coconut source)


_coconut_typevar_A_14 = _coconut.typing.TypeVar("_coconut_typevar_A_14", infer_variance=True)  #118 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #118 (line in Coconut source)

@_coconut_tco  #119 (line in Coconut source)
def torus1(xs: NonEmpty[_coconut_typevar_A_14], ys: NonEmpty[_coconut_typevar_B_1]) -> Graph[(_coconut.typing.Tuple[_coconut_typevar_A_14, _coconut_typevar_B_1])]:  #118 (line in Coconut source)
    """torus1 :: NonEmpty a -> NonEmpty b -> Graph (a, b)"""  #119 (line in Coconut source)
    return _coconut_tail_call_of(_G.torus)(_all(xs), _all(ys))  #120 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(torus1)  #118 (line in Coconut source)


_coconut_typevar_A_15 = _coconut.typing.TypeVar("_coconut_typevar_A_15", infer_variance=True)  #123 (line in Coconut source)

@_coconut_tco  #124 (line in Coconut source)
def removeVertex1(x: _coconut_typevar_A_15, g: Graph[_coconut_typevar_A_15]) -> Maybe[Graph[_coconut_typevar_A_15]]:  #123 (line in Coconut source)
    """removeVertex1 :: Eq a => a -> Graph a -> Maybe (Graph a)"""  #124 (line in Coconut source)
    return _coconut_tail_call_of(induce1)((_coconut_complex_partial(_coconut.operator.ne, {1: x}, 2, ())), g)  #125 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(removeVertex1)  #123 (line in Coconut source)


_coconut_typevar_A_16 = _coconut.typing.TypeVar("_coconut_typevar_A_16", infer_variance=True)  #128 (line in Coconut source)

@_coconut_tco  #129 (line in Coconut source)
def induce1(pred: _coconut.typing.Callable[[_coconut_typevar_A_16], bool], g: Graph[_coconut_typevar_A_16]) -> Maybe[Graph[_coconut_typevar_A_16]]:  #128 (line in Coconut source)
    """induce1 :: (a -> Bool) -> Graph a -> Maybe (Graph a)"""  #129 (line in Coconut source)
    return _coconut_tail_call_of(toNonEmpty)(_G.induce(pred, g))  #130 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(induce1)  #128 (line in Coconut source)


_coconut_typevar_A_17 = _coconut.typing.TypeVar("_coconut_typevar_A_17", infer_variance=True)  #133 (line in Coconut source)

@_coconut_tco  #134 (line in Coconut source)
def induceJust1(g: Graph[Maybe[_coconut_typevar_A_17]]) -> Maybe[Graph[_coconut_typevar_A_17]]:  #133 (line in Coconut source)
    """induceJust1 :: Graph (Maybe a) -> Maybe (Graph a)"""  #134 (line in Coconut source)
    return _coconut_tail_call_of(toNonEmpty)(_G.induceJust(g))  #135 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(induceJust1)  #133 (line in Coconut source)


_coconut_typevar_A_18 = _coconut.typing.TypeVar("_coconut_typevar_A_18", infer_variance=True)  #138 (line in Coconut source)

@_coconut_tco  #139 (line in Coconut source)
def splitVertex1(x: _coconut_typevar_A_18, ys: NonEmpty[_coconut_typevar_A_18], g: Graph[_coconut_typevar_A_18]) -> Graph[_coconut_typevar_A_18]:  #138 (line in Coconut source)
    """splitVertex1 :: Eq a => a -> NonEmpty a -> Graph a -> Graph a"""  #139 (line in Coconut source)
    return _coconut_tail_call_of(_G.splitVertex)(x, _all(ys), g)  #140 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(splitVertex1)  #138 (line in Coconut source)


__all__ = [  #143 (line in Coconut source)
    "toNonEmpty",  #144 (line in Coconut source)
    "overlay1",  #145 (line in Coconut source)
    "vertices1",  #146 (line in Coconut source)
    "edges1",  #147 (line in Coconut source)
    "overlays1",  #148 (line in Coconut source)
    "connects1",  #149 (line in Coconut source)
    "foldg1",  #150 (line in Coconut source)
    "vertexList1",  #151 (line in Coconut source)
    "path1",  #152 (line in Coconut source)
    "circuit1",  #153 (line in Coconut source)
    "clique1",  #154 (line in Coconut source)
    "biclique1",  #155 (line in Coconut source)
    "stars1",  #156 (line in Coconut source)
    "mesh1",  #157 (line in Coconut source)
    "torus1",  #158 (line in Coconut source)
    "removeVertex1",  #159 (line in Coconut source)
    "induce1",  #160 (line in Coconut source)
    "induceJust1",  #161 (line in Coconut source)
    "splitVertex1",  #162 (line in Coconut source)
    "vertex",  #163 (line in Coconut source)
    "edge",  #164 (line in Coconut source)
    "overlay",  #165 (line in Coconut source)
    "connect",  #166 (line in Coconut source)
    "isSubgraphOf",  #167 (line in Coconut source)
    "isSameAs",  #168 (line in Coconut source)
    "size",  #169 (line in Coconut source)
    "hasVertex",  #170 (line in Coconut source)
    "hasEdge",  #171 (line in Coconut source)
    "vertexCount",  #172 (line in Coconut source)
    "edgeCount",  #173 (line in Coconut source)
    "edgeList",  #174 (line in Coconut source)
    "vertexSet",  #175 (line in Coconut source)
    "edgeSet",  #176 (line in Coconut source)
    "star",  #177 (line in Coconut source)
    "tree",  #178 (line in Coconut source)
    "removeEdge",  #179 (line in Coconut source)
    "replaceVertex",  #180 (line in Coconut source)
    "mergeVertices",  #181 (line in Coconut source)
    "transpose",  #182 (line in Coconut source)
    "box",  #183 (line in Coconut source)
    "simplify",  #184 (line in Coconut source)
    "sparsify",  #185 (line in Coconut source)
    "sparsifyKL",  #186 (line in Coconut source)
    "Connect",  #187 (line in Coconut source)
    "Vertex"]  #188 (line in Coconut source)
