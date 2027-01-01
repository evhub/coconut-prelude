#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xcf8878d0

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../../prelude-source/Graphics/Gloss/Geometry/Line.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Graphics.Gloss.Geometry.Line (the gloss package): where lines, which go on
forever, and segments, which end at their points, cross.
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



from prelude.base.types import Just  #6 (line in Coconut source)
from prelude.base.types import Maybe  #6 (line in Coconut source)
from prelude.base.types import nothing  #6 (line in Coconut source)
from prelude.Graphics.Gloss.Data.Point import Point  #7 (line in Coconut source)
from prelude.Graphics.Gloss.Data.Vector import addV  #8 (line in Coconut source)
from prelude.Graphics.Gloss.Data.Vector import detV  #8 (line in Coconut source)
from prelude.Graphics.Gloss.Data.Vector import dotV  #8 (line in Coconut source)
from prelude.Graphics.Gloss.Data.Vector import mulSV  #8 (line in Coconut source)
from prelude.Graphics.Gloss.Data.Vector import subV  #8 (line in Coconut source)


def segClearsBox(p1: Point, p2: Point, low: Point, high: Point) -> bool:  #11 (line in Coconut source)
    """
    segClearsBox :: Point -> Point -> Point -> Point -> Bool
    -- whether a segment is well outside of a box with its lower left and
    --  upper right points: both of its ends are on the same side of it
    """  #16 (line in Coconut source)
    return any(  #17 (line in Coconut source)
        ((a < least and b < least) or (a > most and b > most)  #18 (line in Coconut source)
        for a, b, least, most in zip(p1, p2, low, high)))  #19 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(segClearsBox)  #11 (line in Coconut source)


def closestPointOnLineParam(p1: Point, p2: Point, p: Point) -> float:  #23 (line in Coconut source)
    """
    closestPointOnLineParam :: Point -> Point -> Point -> Float
    -- where the closest point on a line is: 0 at p1, 1 at p2, and 0.5 half way
    """  #27 (line in Coconut source)
    _coconut_where_along_0 = subV(p2, p1)  #29 (line in Coconut source)


    return dotV(subV(p, p1), _coconut_where_along_0) / dotV(_coconut_where_along_0, _coconut_where_along_0)  #28 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(closestPointOnLineParam)  #23 (line in Coconut source)


@_coconut_tco  #32 (line in Coconut source)
def closestPointOnLine(p1: Point, p2: Point, p: Point) -> Point:  #32 (line in Coconut source)
    """
    closestPointOnLine :: Point -> Point -> Point -> Point
    """  #35 (line in Coconut source)
    return _coconut_tail_call_of(addV)(p1, mulSV(closestPointOnLineParam(p1, p2, p), subV(p2, p1)))  #36 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(closestPointOnLine)  #32 (line in Coconut source)


@_coconut_tco  #39 (line in Coconut source)
def intersectLineLine(p1: Point, p2: Point, p3: Point, p4: Point) -> Maybe[Point]:  #39 (line in Coconut source)
    """
    intersectLineLine :: Point -> Point -> Point -> Point -> Maybe Point
    -- where the line through p1 and p2 crosses the one through p3 and p4
    """  #43 (line in Coconut source)
    _coconut_where_d12_0, _coconut_where_d34_0 = subV(p1, p2), subV(p3, p4)  #50 (line in Coconut source)
    _coconut_where_det12_0, _coconut_where_det34_0 = detV(p1, p2), detV(p3, p4)  #51 (line in Coconut source)
    _coconut_where_den_0 = detV(_coconut_where_d12_0, _coconut_where_d34_0)  #52 (line in Coconut source)


    if _coconut_where_den_0 == 0:  #45 (line in Coconut source)
        return nothing  #45 (line in Coconut source)
    return _coconut_tail_call_of(Just)(((_coconut_where_det12_0 * _coconut_where_d34_0[0] - _coconut_where_d12_0[0] * _coconut_where_det34_0) / _coconut_where_den_0, (_coconut_where_det12_0 * _coconut_where_d34_0[1] - _coconut_where_d12_0[1] * _coconut_where_det34_0) / _coconut_where_den_0))  #45 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(intersectLineLine)  #39 (line in Coconut source)


def _within(p1: Point, p2: Point, p: Point) -> bool:  #55 (line in Coconut source)
    """Whether a point on a line is on the segment between two of its points."""  #56 (line in Coconut source)
    return 0 <= closestPointOnLineParam(p1, p2, p) <= 1  #57 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_within)  #55 (line in Coconut source)


if TYPE_CHECKING:  #60 (line in Coconut source)
    @_coconut_tco  #60 (line in Coconut source)
    def _if_just(pred: _coconut.typing.Callable[[Point], bool], found: Maybe[Point]) -> Maybe[Point]:  #60 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #62 (line in Coconut source)
        if _coconut.isinstance(found, Just):  #62 (line in Coconut source)
            p = _coconut.data_fields_tuple(_coconut.fields_of(Just)(found))[0]  #62 (line in Coconut source)
            if pred(p):  #62 (line in Coconut source)
                return Just(p)  #62 (line in Coconut source)
        return nothing  #63 (line in Coconut source)


else:  #60 (line in Coconut source)
    @_coconut_tco  #60 (line in Coconut source)
    @_coconut_match_params('2 pred, found', {"pred": '_coconut.typing.Callable[[Point], bool]', "found": 'Maybe[Point]', "return": 'Maybe[Point]'})  #60 (line in Coconut source)
    def _if_just(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #60 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #60 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #60 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #60 (line in Coconut source)
        if not _coconut_match_check_0:  #62 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("pred" not in _coconut_match_kwargs):  #62 (line in Coconut source)
                _coconut_match_set_name_pred = _coconut_match_args[0]  #62 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[1]  #62 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #62 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #62 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #62 (line in Coconut source)
                        _coconut_match_set_name_p = _coconut_match_temp_1[0]  #62 (line in Coconut source)
                        if not _coconut_match_kwargs:  #62 (line in Coconut source)
                            _coconut_match_check_0 = True  #62 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_1 is None:  #62 (line in Coconut source)
                        _coconut_match_check_0 = None  #62 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_0, Just, 'Just', 1, ())  #62 (line in Coconut source)
            if _coconut_match_check_0:  #62 (line in Coconut source)
                pred = _coconut_match_set_name_pred  #62 (line in Coconut source)
                p = _coconut_match_set_name_p  #62 (line in Coconut source)
                if pred(p):  #62 (line in Coconut source)

                    return _coconut_tail_call_of(Just)(p)  #62 (line in Coconut source)
                else:  #62 (line in Coconut source)
                    _coconut_match_check_0 = False  #62 (line in Coconut source)

        if not _coconut_match_check_0:  #63 (line in Coconut source)
            if _coconut_match_args_len == 2:  #63 (line in Coconut source)
                if not _coconut_match_kwargs:  #63 (line in Coconut source)
                    _coconut_match_check_0 = True  #63 (line in Coconut source)
            if _coconut_match_check_0:  #63 (line in Coconut source)

                return nothing  #63 (line in Coconut source)



        if not _coconut_match_check_0:  #60 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _if_just', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #60 (line in Coconut source)




@_coconut_tco  #66 (line in Coconut source)
def intersectSegLine(p1: Point, p2: Point, p3: Point, p4: Point) -> Maybe[Point]:  #66 (line in Coconut source)
    """
    intersectSegLine :: Point -> Point -> Point -> Point -> Maybe Point
    -- where the segment from p1 to p2 crosses the line through p3 and p4
    """  #70 (line in Coconut source)
    return _coconut_tail_call_of(_if_just)(_coconut_partial(_within, p1, p2), intersectLineLine(p1, p2, p3, p4))  #71 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(intersectSegLine)  #66 (line in Coconut source)


@_coconut_tco  #74 (line in Coconut source)
def intersectSegSeg(p1: Point, p2: Point, p3: Point, p4: Point) -> Maybe[Point]:  #74 (line in Coconut source)
    """
    intersectSegSeg :: Point -> Point -> Point -> Point -> Maybe Point
    """  #77 (line in Coconut source)
    return _coconut_tail_call_of(_if_just)(  #78 (line in Coconut source)
        lambda p: _within(p1, p2, p) and _within(p3, p4, p),  #79 (line in Coconut source)
        intersectLineLine(p1, p2, p3, p4))  #80 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(intersectSegSeg)  #74 (line in Coconut source)


@_coconut_tco  #84 (line in Coconut source)
def intersectSegHorzLine(p1: Point, p2: Point, y: float) -> Maybe[Point]:  #84 (line in Coconut source)
    """
    intersectSegHorzLine :: Point -> Point -> Float -> Maybe Point
    -- where a segment crosses the horizontal line at y, if it isn't on it
    """  #88 (line in Coconut source)
    (_coconut_where_x1_0, _coconut_where_y1_0), (_coconut_where_x2_0, _coconut_where_y2_0) = p1, p2  #93 (line in Coconut source)


    if _coconut_where_y1_0 == _coconut_where_y2_0 or not min(_coconut_where_y1_0, _coconut_where_y2_0) <= y <= max(_coconut_where_y1_0, _coconut_where_y2_0):  #90 (line in Coconut source)
        return nothing  #90 (line in Coconut source)
    return _coconut_tail_call_of(Just)(((y - _coconut_where_y1_0) * (_coconut_where_x2_0 - _coconut_where_x1_0) / (_coconut_where_y2_0 - _coconut_where_y1_0) + _coconut_where_x1_0, y))  #91 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(intersectSegHorzLine)  #84 (line in Coconut source)


def _flipped(p: Point) -> Point:  #96 (line in Coconut source)
    return (p[1], p[0])  #96 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_flipped)  #96 (line in Coconut source)


@_coconut_tco  #99 (line in Coconut source)
def intersectSegVertLine(p1: Point, p2: Point, x: float) -> Maybe[Point]:  #99 (line in Coconut source)
    """
    intersectSegVertLine :: Point -> Point -> Float -> Maybe Point
    """  #102 (line in Coconut source)
    return _coconut_tail_call_of(intersectSegHorzLine(_flipped(p1), _flipped(p2), x).__fmap__)(_flipped)  #103 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(intersectSegVertLine)  #99 (line in Coconut source)


@_coconut_tco  #106 (line in Coconut source)
def intersectSegHorzSeg(  #106 (line in Coconut source)
    p1: Point,  #107 (line in Coconut source)
    p2: Point,  #108 (line in Coconut source)
    y: float,  #109 (line in Coconut source)
    left: float,  #110 (line in Coconut source)
    right: float  #111 (line in Coconut source)
    ) -> Maybe[Point]:  #112 (line in Coconut source)
    """
    intersectSegHorzSeg :: Point -> Point -> Float -> Float -> Float -> Maybe Point
    -- where a segment crosses the horizontal one at y, from left to right. One
    --  that's on it crosses it at its first point, if that's there
    """  #117 (line in Coconut source)
    (_coconut_where_x1_1, _coconut_where_y1_1), (_coconut_where_x2_1, _coconut_where_y2_1) = p1, p2  #122 (line in Coconut source)
    _coconut_where_x_0 = _coconut_where_x1_1 if _coconut_where_y1_1 == _coconut_where_y2_1 else (y - _coconut_where_y1_1) * (_coconut_where_x2_1 - _coconut_where_x1_1) / (_coconut_where_y2_1 - _coconut_where_y1_1) + _coconut_where_x1_1  #123 (line in Coconut source)


    if segClearsBox(p1, p2, (left, y), (right, y)) or not left <= _coconut_where_x_0 <= right:  #119 (line in Coconut source)
        return nothing  #119 (line in Coconut source)
    return _coconut_tail_call_of(Just)((_coconut_where_x_0, y))  #120 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(intersectSegHorzSeg)  #106 (line in Coconut source)


@_coconut_tco  #126 (line in Coconut source)
def intersectSegVertSeg(  #126 (line in Coconut source)
    p1: Point,  #127 (line in Coconut source)
    p2: Point,  #128 (line in Coconut source)
    x: float,  #129 (line in Coconut source)
    low: float,  #130 (line in Coconut source)
    high: float  #131 (line in Coconut source)
    ) -> Maybe[Point]:  #132 (line in Coconut source)
    """
    intersectSegVertSeg :: Point -> Point -> Float -> Float -> Float -> Maybe Point
    """  #135 (line in Coconut source)
    return _coconut_tail_call_of(intersectSegHorzSeg(_flipped(p1), _flipped(p2), x, low, high).__fmap__)(_flipped)  #136 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(intersectSegVertSeg)  #126 (line in Coconut source)


__all__ = [  #139 (line in Coconut source)
    "segClearsBox",  #140 (line in Coconut source)
    "closestPointOnLine",  #141 (line in Coconut source)
    "closestPointOnLineParam",  #142 (line in Coconut source)
    "intersectLineLine",  #143 (line in Coconut source)
    "intersectSegLine",  #144 (line in Coconut source)
    "intersectSegHorzLine",  #145 (line in Coconut source)
    "intersectSegVertLine",  #146 (line in Coconut source)
    "intersectSegSeg",  #147 (line in Coconut source)
    "intersectSegHorzSeg",  #148 (line in Coconut source)
    "intersectSegVertSeg"]  #149 (line in Coconut source)
