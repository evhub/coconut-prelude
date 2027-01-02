#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x696ab62b

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../../prelude-source/Data/Geometry/Polygon/Monotone.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Geometry.Polygon.Monotone: polygons that every line perpendicular to some direction
only goes into once.

    monotoneFrom(Vector2(1, 0), [Point2(0, 0), Point2(1, 3), Point2(3, 0), Point2(2, -1)])
    # SimplePolygon((Point2(0, 0), Point2(2, -1), Point2(3, 0), Point2(1, 3)))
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



if TYPE_CHECKING:  #9 (line in Coconut source)
    import typing as T  #9 (line in Coconut source)
else:  #9 (line in Coconut source)
    try:  #9 (line in Coconut source)
        T = _coconut.typing  #9 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #9 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #9 (line in Coconut source)

from prelude.base.classes import pure  #11 (line in Coconut source)
from prelude.base.do_notation import do  #12 (line in Coconut source)
from prelude.Control.Monad import replicateM  #13 (line in Coconut source)
from prelude.Control.Monad.Random import Rand  #14 (line in Coconut source)
from prelude.Control.Monad.Random import getRandom  #14 (line in Coconut source)
from prelude.Data.Ext import coreOf  #15 (line in Coconut source)
from prelude.Data.Geometry.Internal import dotted  #16 (line in Coconut source)
from prelude.Data.Geometry.Point import Point2  #17 (line in Coconut source)
from prelude.Data.Geometry.Point import turn  #17 (line in Coconut source)
from prelude.Data.Geometry.Polygon.Core import Polygon  #18 (line in Coconut source)
from prelude.Data.Geometry.Polygon.Core import fromPoints  #18 (line in Coconut source)
from prelude.Data.Geometry.Vector import V2  #19 (line in Coconut source)


def isMonotone(direction: T.Any, polygon: Polygon[T.Any]) -> bool:  #22 (line in Coconut source)
    """
    isMonotone :: (Fractional r, Ord r) => Vector 2 r -> SimplePolygon p r -> Bool
    -- whether the points only go up and then only down again in a direction
    """  #26 (line in Coconut source)
    heights = [  #27 (line in Coconut source)
        height  #28 (line in Coconut source)
        for before, height in _withPrevious(  #29 (line in Coconut source)
            [dotted(direction, coreOf(p).vector) for p in polygon._rings()[0]])  #30 (line in Coconut source)
        if before != height]  #32 (line in Coconut source)
    ups = [height > before for before, height in _withPrevious(heights)]  #34 (line in Coconut source)
    return sum((a != b for a, b in _withPrevious(ups))) <= 2  #35 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isMonotone)  #22 (line in Coconut source)


_coconut_typevar_X_0 = _coconut.typing.TypeVar("_coconut_typevar_X_0", infer_variance=True)  #38 (line in Coconut source)

def _withPrevious(xs: T.List[_coconut_typevar_X_0]) -> T.List[(_coconut.typing.Tuple[_coconut_typevar_X_0, _coconut_typevar_X_0])]:  #38 (line in Coconut source)
    return [(xs[i - 1], x) for i, x in enumerate(xs)]  #39 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_withPrevious)  #38 (line in Coconut source)


@_coconut_tco  #43 (line in Coconut source)
def monotoneFrom(direction: T.Any, points: _coconut.typing.Iterable[T.Any]) -> Polygon[T.Any]:  #43 (line in Coconut source)
    """
    monotoneFrom :: (Ord r, Num r) => Vector 2 r -> [Point 2 r] -> SimplePolygon () r
    -- a polygon through points, those on each side of the line from the lowest to the
    -- highest in order
    """  #48 (line in Coconut source)
    along = lambda p: dotted(direction, coreOf(p).vector)  #49 (line in Coconut source)
    given = sorted(points, key=along)  #50 (line in Coconut source)
    low, high = given[0], given[-1]  #51 (line in Coconut source)
    left = [p for p in given[1:-1] if turn(low, high, p) > 0]  #52 (line in Coconut source)
    right = [p for p in given[1:-1] if turn(low, high, p) <= 0]  #53 (line in Coconut source)
    return _coconut_tail_call_of(fromPoints)([low, *right, high, *reversed(left)])  #54 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(monotoneFrom)  #43 (line in Coconut source)


@do  #57 (line in Coconut source)
@_coconut_lazy_annotated  #58 (line in Coconut source)
async def randomMonotone(  #58 (line in Coconut source)
    vertices: int,  #59 (line in Coconut source)
    tp: T.Any=float  #60 (line in Coconut source)
    ) -> Rand[T.Any, Polygon[T.Any]]:  #61 (line in Coconut source)
    """
    randomMonotone :: (RandomGen g, Random r, Ord r, Num r) => Int -> Rand g (SimplePolygon () r)
    -- with coordinates of a type
    """  #65 (line in Coconut source)
    direction = await randomNonZeroVector(tp)  #66 (line in Coconut source)
    return randomMonotoneDirected(vertices, direction, tp)  #67 (line in Coconut source)



@do  #70 (line in Coconut source)
@_coconut_lazy_annotated  #71 (line in Coconut source)
async def randomMonotoneDirected(  #71 (line in Coconut source)
    vertices: int,  #72 (line in Coconut source)
    direction: T.Any,  #73 (line in Coconut source)
    tp: T.Any=float  #74 (line in Coconut source)
    ) -> Rand[T.Any, Polygon[T.Any]]:  #75 (line in Coconut source)
    """
    randomMonotoneDirected :: (RandomGen g, Random r, Ord r, Num r) => Int -> Vector 2 r -> Rand g (SimplePolygon () r)
    """  #78 (line in Coconut source)
    xs = await replicateM(vertices, getRandom(tp))  #79 (line in Coconut source)
    ys = await replicateM(vertices, getRandom(tp))  #80 (line in Coconut source)
    return pure(monotoneFrom(direction, map(Point2, xs, ys)))  #81 (line in Coconut source)



@do  #84 (line in Coconut source)
@_coconut_lazy_annotated  #85 (line in Coconut source)
async def randomNonZeroVector(tp: T.Any=float) -> Rand[T.Any, T.Any]:  #85 (line in Coconut source)
    """
    randomNonZeroVector :: (RandomGen g, Random r, Eq r, Num r) => Rand g (Vector 2 r)
    """  #88 (line in Coconut source)
    x = await getRandom(tp)  #89 (line in Coconut source)
    y = await getRandom(tp)  #90 (line in Coconut source)
    return pure(V2(x, y)) if x != 0 or y != 0 else randomNonZeroVector(tp)  #91 (line in Coconut source)



__all__ = [  #94 (line in Coconut source)
    "isMonotone",  #95 (line in Coconut source)
    "monotoneFrom",  #96 (line in Coconut source)
    "randomMonotone",  #97 (line in Coconut source)
    "randomMonotoneDirected",  #98 (line in Coconut source)
    "randomNonZeroVector"]  #99 (line in Coconut source)
