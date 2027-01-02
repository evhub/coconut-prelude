#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xb346a750

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../../prelude-source/Algorithms/Geometry/DelaunayTriangulation/DivideAndConquer.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Algorithms.Geometry.DelaunayTriangulation.DivideAndConquer: triangulations of points where no
point is in the circle through the corners of any triangle, which makes them as regular as
can be.

    t = delaunayTriangulation([Point2(0, 0), Point2(4, 0), Point2(4, 4), Point2(1, 2)])
    edgesAsPoints(t)
    # [(Point2(0, 0), Point2(4, 0)), (Point2(0, 0), Point2(1, 2)), (Point2(1, 2), Point2(4, 0)), (Point2(1, 2), Point2(4, 4)), (Point2(4, 0), Point2(4, 4))]

It's Lee and Schachter's algorithm: the triangulations of both halves are sewn together from
the bottom up. If all of the points are on a line, their neighbors are those next to them.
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



if TYPE_CHECKING:  #14 (line in Coconut source)
    import typing as T  #14 (line in Coconut source)
else:  #14 (line in Coconut source)
    try:  #14 (line in Coconut source)
        T = _coconut.typing  #14 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #14 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #14 (line in Coconut source)

from prelude.Algorithms.Geometry.DelaunayTriangulation.Naive import distinct  #16 (line in Coconut source)
from prelude.Algorithms.Geometry.DelaunayTriangulation.Naive import inCircle  #16 (line in Coconut source)
from prelude.Algorithms.Geometry.DelaunayTriangulation.Naive import triangulation  #16 (line in Coconut source)
from prelude.Algorithms.Geometry.DelaunayTriangulation.Types import Triangulation  #21 (line in Coconut source)
from prelude.Algorithms.Geometry.DelaunayTriangulation.Types import edgesAsPoints  #21 (line in Coconut source)
from prelude.base.inttree import Tree  #25 (line in Coconut source)
from prelude.base.inttree import adjust  #25 (line in Coconut source)
from prelude.base.inttree import insert  #25 (line in Coconut source)
from prelude.base.inttree import lookup  #25 (line in Coconut source)
from prelude.Data.Ext import coreOf  #26 (line in Coconut source)
from prelude.Data.Geometry.Point import squaredEuclideanDist  #27 (line in Coconut source)
from prelude.Data.Geometry.Point import turn  #27 (line in Coconut source)


if TYPE_CHECKING:  #30 (line in Coconut source)
    _Points = _coconut.TypeAliasType("_Points", 'T.List[T.Any]')  # type: _coconut.typing.TypeAlias  #30 (line in Coconut source)
else:  #30 (line in Coconut source)
    _Points = _coconut_type_alias('_Points', 'T.List[T.Any]', _coconut.globals())  #30 (line in Coconut source)



@_coconut_tco  #33 (line in Coconut source)
def _near(i: int, tree: Tree) -> frozenset[int]:  #33 (line in Coconut source)
    return _coconut_tail_call_of(lookup)(i, tree)  #33 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_near)  #33 (line in Coconut source)


@_coconut_tco  #36 (line in Coconut source)
def _joined(i: int, j: int, tree: Tree) -> Tree:  #36 (line in Coconut source)
    return _coconut_tail_call_of(adjust)(  #36 (line in Coconut source)
        i, (_coconut_complex_partial(_coconut.operator.or_, {1: {j}}, 2, ())), adjust(j, (_coconut_complex_partial(_coconut.operator.or_, {1: {i}}, 2, ())), tree))  #37 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_joined)  #36 (line in Coconut source)


@_coconut_tco  #41 (line in Coconut source)
def _parted(i: int, j: int, tree: Tree) -> Tree:  #41 (line in Coconut source)
    return _coconut_tail_call_of(adjust)(  #41 (line in Coconut source)
        i, (_coconut_complex_partial(_coconut_minus, {1: {j}}, 2, ())), adjust(j, (_coconut_complex_partial(_coconut_minus, {1: {i}}, 2, ())), tree))  #42 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parted)  #41 (line in Coconut source)


def _first(ps: _Points, side: int, i: int, js: _coconut.typing.Iterable[int]) -> _coconut.typing.Optional[int]:  #46 (line in Coconut source)
    """
    The neighbor that's first when going around a point, clockwise if the side is 1, among
    those that are all on one side of a line through it, and the nearest of those in the same
    direction.
    """  #51 (line in Coconut source)
    first = lambda j, k: (  #52 (line in Coconut source)
        k  #53 (line in Coconut source)
        if side * (turned := turn(ps[i], ps[j], ps[k])) > 0  #54 (line in Coconut source)
        or (  #55 (line in Coconut source)
            turned == 0  #56 (line in Coconut source)
            and squaredEuclideanDist(ps[i], ps[k]) < squaredEuclideanDist(ps[i], ps[j]))  #57 (line in Coconut source)
        else j)  #59 (line in Coconut source)
    return reduce(first, found) if (found := [*js,]) else None  #61 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_first)  #46 (line in Coconut source)


@_coconut_tco  #64 (line in Coconut source)
def _lowest(ps: _Points, tree: Tree, l: int, r: int) -> (_coconut.typing.Tuple[int, int]):  #64 (line in Coconut source)
    """The line segment between two halves that has everything above it."""  #65 (line in Coconut source)
    left = _first(ps, 1, l, (j for j in _near(l, tree) if turn(ps[l], ps[r], ps[j]) < 0))  #66 (line in Coconut source)
    if left is not None:  #67 (line in Coconut source)
        return _coconut_tail_call_of(_lowest)(ps, tree, left, r)  #68 (line in Coconut source)
    right = _first(  #69 (line in Coconut source)
        ps, -1, r, (j for j in _near(r, tree) if turn(ps[l], ps[r], ps[j]) < 0))  #70 (line in Coconut source)
    if right is None:  #72 (line in Coconut source)
        return (l, r)  #72 (line in Coconut source)
    return _coconut_tail_call_of(_lowest)(ps, tree, l, right)  #72 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_lowest)  #64 (line in Coconut source)


@_coconut_tco  #75 (line in Coconut source)
def _candidate(  #75 (line in Coconut source)
    ps: _Points,  #76 (line in Coconut source)
    tree: Tree,  #77 (line in Coconut source)
    l: int,  #78 (line in Coconut source)
    r: int,  #79 (line in Coconut source)
    side: int) -> (  #80 (line in Coconut source)
    _coconut.typing.Tuple[Tree, _coconut.typing.Optional[int]]):  #81 (line in Coconut source)
    """
    The point above an edge that could make a triangle with it, from the neighbors of its
    right end, or if the side is -1, its left one, after removing the edges to those that
    can't.
    """  #86 (line in Coconut source)
    at = r if side == 1 else l  #87 (line in Coconut source)
    above = [j for j in _near(at, tree) if turn(ps[l], ps[r], ps[j]) > 0]  #88 (line in Coconut source)
    first = _first(ps, side, at, above)  #89 (line in Coconut source)
    second = _first(ps, side, at, (j for j in above if j != first))  #90 (line in Coconut source)
    if first is not None and second is not None and inCircle(ps[l], ps[r], ps[first], ps[second]) > 0:  #93 (line in Coconut source)
        return _coconut_tail_call_of(_candidate)(ps, _parted(at, first, tree), l, r, side)  #92 (line in Coconut source)
    return (tree, first)  #96 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_candidate)  #75 (line in Coconut source)


@_coconut_tco  #100 (line in Coconut source)
def _sewn(ps: _Points, tree: Tree, l: int, r: T.Any) -> Tree:  #100 (line in Coconut source)
    """Joins the triangulations of both halves, from an edge between them upwards."""  #101 (line in Coconut source)
    while True:  #100 (line in Coconut source)
        right_, right = _candidate(ps, tree, l, r, 1)  #102 (line in Coconut source)
        left_, left = _candidate(ps, right_, l, r, -1)  #103 (line in Coconut source)
        joined = _joined(l, r, left_)  #104 (line in Coconut source)
        if left is None and right is None:  #107 (line in Coconut source)
            return joined  #107 (line in Coconut source)
        if left is None or (  #109 (line in Coconut source)
            right is not None and inCircle(ps[l], ps[r], ps[left], ps[right]) > 0):  #110 (line in Coconut source)
            try:  #108 (line in Coconut source)
                _coconut_tre_check_0 = _sewn is _coconut_recursive_func_0  #108 (line in Coconut source)
            except _coconut.NameError:  #108 (line in Coconut source)
                _coconut_tre_check_0 = False  #108 (line in Coconut source)
            if not TYPE_CHECKING and _coconut_tre_check_0:  #108 (line in Coconut source)
                (ps, tree, l, r,) = (ps, joined, l, right,)  #108 (line in Coconut source)
                continue  #108 (line in Coconut source)
            else:  #108 (line in Coconut source)
                return _coconut_tail_call_of(_sewn)(ps, joined, l, right)  #108 (line in Coconut source)
        try:  #111 (line in Coconut source)
            _coconut_tre_check_0 = _sewn is _coconut_recursive_func_0  #111 (line in Coconut source)
        except _coconut.NameError:  #111 (line in Coconut source)
            _coconut_tre_check_0 = False  #111 (line in Coconut source)
        if not TYPE_CHECKING and _coconut_tre_check_0:  #111 (line in Coconut source)
            (ps, tree, l, r,) = (ps, joined, left, r,)  #111 (line in Coconut source)
            continue  #111 (line in Coconut source)
        else:  #111 (line in Coconut source)
            return _coconut_tail_call_of(_sewn)(ps, joined, left, r)  #111 (line in Coconut source)
        return None  #100 (line in Coconut source)


_coconut_recursive_func_0 = _sewn  #100 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sewn)  #100 (line in Coconut source)


@_coconut_tco  #115 (line in Coconut source)
def _triangulated(ps: _Points, tree: Tree, low: int, high: int) -> Tree:  #115 (line in Coconut source)
    """The edges among the points from one up to another."""  #116 (line in Coconut source)
    if high - low <= 1:  #117 (line in Coconut source)
        return tree  #118 (line in Coconut source)
    middle = (low + high) // 2  #119 (line in Coconut source)
    halves = _triangulated(ps, _triangulated(ps, tree, low, middle), middle, high)  #120 (line in Coconut source)
    return _coconut_tail_call_of(_sewn)(ps, halves, *_lowest(ps, halves, middle - 1, middle))  #121 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_triangulated)  #115 (line in Coconut source)


_coconut_typevar_P_0 = _coconut.typing.TypeVar("_coconut_typevar_P_0", infer_variance=True)  #124 (line in Coconut source)

@_coconut_tco  #127 (line in Coconut source)
def delaunayTriangulation(points: _coconut.typing.Iterable[_coconut_typevar_P_0]) -> Triangulation[_coconut_typevar_P_0]:  #124 (line in Coconut source)
    """
    delaunayTriangulation :: (Ord r, Fractional r) => NonEmpty (Point 2 r :+ p) -> Triangulation p r
    """  #127 (line in Coconut source)
    given = distinct(points)  #128 (line in Coconut source)
    ps = [coreOf(p) for p in given]  #129 (line in Coconut source)
    alone: Tree = reduce(lambda tree, i: insert(i, _coconut.frozenset(), tree), range(len(ps)), None)  #130 (line in Coconut source)
    tree = _triangulated(ps, alone, 0, len(ps))  #131 (line in Coconut source)
    return _coconut_tail_call_of(triangulation)(given, [_near(i, tree) for i in range(len(ps))])  #132 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(delaunayTriangulation)  #124 (line in Coconut source)


__all__ = [  #135 (line in Coconut source)
    "delaunayTriangulation",  #136 (line in Coconut source)
    "edgesAsPoints"]  #137 (line in Coconut source)
