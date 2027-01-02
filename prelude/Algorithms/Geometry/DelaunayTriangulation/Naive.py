#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x87df36a3

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../../prelude-source/Algorithms/Geometry/DelaunayTriangulation/Naive.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Algorithms.Geometry.DelaunayTriangulation.Naive: Delaunay triangulations by looking at every
triangle. Where more than three points are on a circle with nothing in it, it gives every
triangle of those, so that some of them overlap.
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



if TYPE_CHECKING:  #7 (line in Coconut source)
    import typing as T  #7 (line in Coconut source)
else:  #7 (line in Coconut source)
    try:  #7 (line in Coconut source)
        T = _coconut.typing  #7 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #7 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #7 (line in Coconut source)
from functools import cmp_to_key  #8 (line in Coconut source)
from itertools import combinations  #9 (line in Coconut source)

from prelude.Algorithms.Geometry.DelaunayTriangulation.Types import Triangulation  #11 (line in Coconut source)
from prelude.Data.Ext import coreOf  #12 (line in Coconut source)
from prelude.Data.Geometry.Point import turn  #13 (line in Coconut source)


def inCircle(a: T.Any, b: T.Any, c: T.Any, d: T.Any) -> T.Any:  #16 (line in Coconut source)
    """
    Positive, if d is inside the circle through a, b, and c, which are in counterclockwise
    order, and 0, if it's on that circle.
    """  #20 (line in Coconut source)
    ax, ay, bx, by, cx, cy = (  #21 (line in Coconut source)
        along for p in (a, b, c) for along in (p.x - d.x, p.y - d.y))  #22 (line in Coconut source)
    return (  #24 (line in Coconut source)
        (ax * ax + ay * ay) * (bx * cy - cx * by)  #25 (line in Coconut source)
        - (bx * bx + by * by) * (ax * cy - cx * ay)  #26 (line in Coconut source)
        + (cx * cx + cy * cy) * (ax * by - bx * ay))  #27 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(inCircle)  #16 (line in Coconut source)


@_coconut_tco  #31 (line in Coconut source)
def triangulation(points: T.Tuple[T.Any, ...], near: _coconut.typing.Sequence[_coconut.typing.Iterable[T.Any]]) -> Triangulation[T.Any]:  #31 (line in Coconut source)
    """
    A triangulation, from points in order, and each one's neighbors in any.
    """  #34 (line in Coconut source)
    cores = [coreOf(p) for p in points]  #35 (line in Coconut source)
    return _coconut_tail_call_of(Triangulation)(  #36 (line in Coconut source)
        frozendict({p: i for i, p in enumerate(cores)}),  #37 (line in Coconut source)
        points,  #38 (line in Coconut source)
        tuple((_sorted(cores, i, js) for i, js in enumerate(near))))  #39 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(triangulation)  #31 (line in Coconut source)


def _sorted(ps: T.List[T.Any], i: int, js: _coconut.typing.Iterable[T.Any]) -> T.Tuple[int, ...]:  #43 (line in Coconut source)
    below = lambda j: ps[j] < ps[i]  #44 (line in Coconut source)
    return tuple(  #45 (line in Coconut source)
        sorted(  #46 (line in Coconut source)
            js,  #47 (line in Coconut source)
            key=cmp_to_key(  #48 (line in Coconut source)
                lambda j, k: below(k) - below(j)  #49 (line in Coconut source)
                if below(j) != below(k)  #50 (line in Coconut source)
                else -turn(ps[i], ps[j], ps[k]))))  #51 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sorted)  #43 (line in Coconut source)


_coconut_typevar_P_0 = _coconut.typing.TypeVar("_coconut_typevar_P_0", infer_variance=True)  #57 (line in Coconut source)

def distinct(points: _coconut.typing.Iterable[_coconut_typevar_P_0]) -> T.Tuple[_coconut_typevar_P_0, ...]:  #57 (line in Coconut source)
    """
    Points from left to right, with only the first of those in the same place.
    """  #60 (line in Coconut source)
    _coconut_where_given_0 = {coreOf(p): p for p in reversed(tuple(points))}  #62 (line in Coconut source)


    return tuple((_coconut_where_given_0[p] for p in sorted(_coconut_where_given_0)))  #61 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(distinct)  #57 (line in Coconut source)


_coconut_typevar_P_1 = _coconut.typing.TypeVar("_coconut_typevar_P_1", infer_variance=True)  #65 (line in Coconut source)

@_coconut_tco  #68 (line in Coconut source)
def delaunayTriangulation(points: _coconut.typing.Iterable[_coconut_typevar_P_1]) -> Triangulation[_coconut_typevar_P_1]:  #65 (line in Coconut source)
    """
    delaunayTriangulation :: (Ord r, Fractional r) => NonEmpty (Point 2 r :+ p) -> Triangulation p r
    """  #68 (line in Coconut source)
    given = distinct(points)  #69 (line in Coconut source)
    ps = [coreOf(p) for p in given]  #70 (line in Coconut source)
    edges = {  #71 (line in Coconut source)
        edge  #72 (line in Coconut source)
        for i, j, k in combinations(range(len(ps)), 3)  #73 (line in Coconut source)
        if _isDelaunay(ps, i, j, k)  #74 (line in Coconut source)
        for edge in ((i, j), (j, k), (i, k))}  #75 (line in Coconut source)
    return _coconut_tail_call_of(triangulation)(  #77 (line in Coconut source)
        given, [[*{a + b - i for a, b in edges if i in (a, b)},] for i in range(len(ps))])  #78 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(delaunayTriangulation)  #65 (line in Coconut source)


def _isDelaunay(ps: T.List[T.Any], i: int, j: int, k: int) -> bool:  #82 (line in Coconut source)
    side = turn(ps[i], ps[j], ps[k])  #83 (line in Coconut source)
    return side != 0 and not any(  #84 (line in Coconut source)
        (side * inCircle(ps[i], ps[j], ps[k], p) > 0 for p in ps))  #85 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_isDelaunay)  #82 (line in Coconut source)


__all__ = [  #89 (line in Coconut source)
    "delaunayTriangulation",  #90 (line in Coconut source)
    "inCircle",  #91 (line in Coconut source)
    "triangulation",  #92 (line in Coconut source)
    "distinct"]  #93 (line in Coconut source)
