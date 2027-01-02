#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x32d688df

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../../prelude-source/Algorithms/Geometry/SSSP/Naive.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Algorithms.Geometry.SSSP.Naive: the shortest paths in a polygon, by looking for all pairs of
its vertices that can see each other, and then for the shortest paths along those.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)
from math import sqrt  #7 (line in Coconut source)

from prelude.Data.Ext import coreOf  #9 (line in Coconut source)
from prelude.Data.Geometry.Boundary import Outside  #10 (line in Coconut source)
from prelude.Data.Geometry.Point import squaredEuclideanDist  #11 (line in Coconut source)
from prelude.Data.Geometry.Point import turn  #11 (line in Coconut source)
from prelude.Data.Geometry.Polygon.Core import inPolygon  #12 (line in Coconut source)
from prelude.Data.Geometry.Polygon.Core import Polygon  #12 (line in Coconut source)
from prelude.Data.Geometry.Polygon.Core import toPoints  #12 (line in Coconut source)
from prelude.Data.Geometry.Vector import quotient  #13 (line in Coconut source)


def _sees(polygon: Polygon[T.Any], p: T.Any, q: T.Any) -> bool:  #16 (line in Coconut source)
    """Whether the line between two vertices is in the polygon, and touches no others."""  #17 (line in Coconut source)
    ring = [coreOf(r) for r in toPoints(polygon)]  #18 (line in Coconut source)
    blocked = any(  #19 (line in Coconut source)
        (turn(p, q, a) * turn(p, q, b) < 0 and turn(a, b, p) * turn(a, b, q) < 0  #20 (line in Coconut source)
        for a, b in zip(ring, [*ring[1:], ring[0]])))  #21 (line in Coconut source)
    touched = any(  #23 (line in Coconut source)
        (turn(p, q, r) == 0 and min(p, q) < r < max(p, q) for r in ring))  #24 (line in Coconut source)
    return not blocked and not touched and inPolygon(  #26 (line in Coconut source)
        p + (q - p) * quotient(1, 2), polygon  #27 (line in Coconut source)
        ) != Outside()  #28 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sees)  #16 (line in Coconut source)


def visibleEdges(polygon: Polygon[T.Any]) -> T.List[(_coconut.typing.Tuple[int, int, float])]:  #31 (line in Coconut source)
    """
    visibleEdges :: (Real r, Fractional r) => SimplePolygon p r -> [(Int, Int, Double)]
    -- the pairs of vertices that see each other, and how far apart they are
    """  #35 (line in Coconut source)
    ring = [coreOf(p) for p in toPoints(polygon)]  #36 (line in Coconut source)
    return [  #37 (line in Coconut source)
        (i, j, sqrt(squaredEuclideanDist(p, q)))  #38 (line in Coconut source)
        for i, p in enumerate(ring)  #39 (line in Coconut source)
        for j, q in enumerate(ring)  #40 (line in Coconut source)
        if i < j and _sees(polygon, p, q)]  #41 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(visibleEdges)  #31 (line in Coconut source)


@_coconut_tco  #45 (line in Coconut source)
def _nearer(  #45 (line in Coconut source)
    near: T.Mapping[int, T.List[(_coconut.typing.Tuple[int, float])]],  #46 (line in Coconut source)
    known: T.Mapping[int, (_coconut.typing.Tuple[float, int])],  #47 (line in Coconut source)
    todo: T.Mapping[int, (_coconut.typing.Tuple[float, int])]  #48 (line in Coconut source)
    ) -> T.Mapping[int, (_coconut.typing.Tuple[float, int])]:  #49 (line in Coconut source)
    """Dijkstra's algorithm."""  #50 (line in Coconut source)
    if not todo:  #51 (line in Coconut source)
        return known  #52 (line in Coconut source)
    i = min(todo, key=(lambda k: todo[k]))  #53 (line in Coconut source)
    dist = todo[i][0]  #54 (line in Coconut source)
    better = {  #55 (line in Coconut source)
        j: (dist + d, i)  #56 (line in Coconut source)
        for j, d in near.get(i, [])  #57 (line in Coconut source)
        if j not in known and j != i and (j not in todo or dist + d < todo[j][0])}  #58 (line in Coconut source)
    return _coconut_tail_call_of(_nearer)(  #60 (line in Coconut source)
        near,  #61 (line in Coconut source)
        {**known, i: todo[i]},  #62 (line in Coconut source)
        {j: x for j, x in {**todo, **better}.items() if j != i})  #63 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_nearer)  #45 (line in Coconut source)


def sssp(polygon: Polygon[T.Any]) -> T.List[int]:  #67 (line in Coconut source)
    """
    sssp :: (Real r, Fractional r) => SimplePolygon p r -> SSSP
    -- for each vertex, the one before it on the shortest path from the first one
    """  #71 (line in Coconut source)
    pairs = visibleEdges(polygon)  #72 (line in Coconut source)
    near = collectby(  #73 (line in Coconut source)
        _coconut.operator.itemgetter((0)),  #74 (line in Coconut source)
        [pair for i, j, d in pairs for pair in ((i, (j, d)), (j, (i, d)))], _coconut.operator.itemgetter((1)))  #75 (line in Coconut source)
    found = _nearer(near, {}, {0: (0.0, 0)})  #78 (line in Coconut source)
    return [found[i][1] for i in range(len(found))]  #79 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sssp)  #67 (line in Coconut source)


__all__ = [  #82 (line in Coconut source)
    "sssp",  #83 (line in Coconut source)
    "visibleEdges"]  #84 (line in Coconut source)
