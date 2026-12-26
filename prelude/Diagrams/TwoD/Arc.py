#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x8d0e2db9

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../prelude-source/Diagrams/TwoD/Arc.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Diagrams.TwoD.Arc (the diagrams-lib package): parts of circles, made of Bézier
curves that are very close to them.

    arc(xDir, 1/4 @@ turn)
    wedge(2, xDir, 60 @@ deg)
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__))))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-2])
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



if TYPE_CHECKING:  #9 (line in Coconut source)
    import typing as T  #9 (line in Coconut source)
else:  #9 (line in Coconut source)
    try:  #9 (line in Coconut source)
        T = _coconut.typing  #9 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #9 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #9 (line in Coconut source)

import math as _math  #11 (line in Coconut source)

from prelude.Diagrams.Angle import Angle  #13 (line in Coconut source)
from prelude.Diagrams.Angle import _get_theta  #13 (line in Coconut source)
from prelude.Diagrams.Angle import normalizeAngle  #13 (line in Coconut source)
from prelude.Diagrams.Angle import rotate  #13 (line in Coconut source)
from prelude.Diagrams.Core.Points import origin  #14 (line in Coconut source)
from prelude.Diagrams.Core.Transform import Transformation  #15 (line in Coconut source)
from prelude.Diagrams.Core.Transform import scale  #15 (line in Coconut source)
from prelude.Diagrams.Core.Transform import transform  #15 (line in Coconut source)
from prelude.Diagrams.Core.Transform import translation  #15 (line in Coconut source)
from prelude.Diagrams.Core.Types import QDiagram  #16 (line in Coconut source)
from prelude.Diagrams.Direction import Direction  #17 (line in Coconut source)
from prelude.Diagrams.Direction import fromDirection  #17 (line in Coconut source)
from prelude.Diagrams.Located import at  #18 (line in Coconut source)
from prelude.Diagrams.Segment import Segment  #19 (line in Coconut source)
from prelude.Diagrams.Segment import bezier3  #19 (line in Coconut source)
from prelude.Diagrams.Trail import Trail  #20 (line in Coconut source)
from prelude.Diagrams.Trail import glueTrail  #20 (line in Coconut source)
from prelude.Diagrams.Trail import trailFromOffsets  #20 (line in Coconut source)
from prelude.Diagrams.Trail import trailFromSegments  #20 (line in Coconut source)
from prelude.Diagrams.TrailLike import fromOffsets  #26 (line in Coconut source)
from prelude.Diagrams.TrailLike import trailLike  #26 (line in Coconut source)
from prelude.Linear.Affine import P  #27 (line in Coconut source)
from prelude.Linear.Affine import Point  #27 (line in Coconut source)
from prelude.Linear.V2 import V2  #28 (line in Coconut source)
from prelude.base.operators import _coconut_op_U3c_U3e  #29 (line in Coconut source)


@_coconut_tco  #32 (line in Coconut source)
def _curve(start: float, sweep: float) -> Segment:  #32 (line in Coconut source)
    """An arc from an angle, by up to a quarter of a turn, with control points on its tangents."""  #33 (line in Coconut source)
    k = 4 / 3 * _math.tan(sweep / 4)  #34 (line in Coconut source)
    c0, s0 = _math.cos(start), _math.sin(start)  #35 (line in Coconut source)
    c1, s1 = _math.cos(start + sweep), _math.sin(start + sweep)  #36 (line in Coconut source)
    return _coconut_tail_call_of(bezier3)(  #37 (line in Coconut source)
        V2(-k * s0, k * c0), V2(c1 - c0 + k * s1, s1 - s0 - k * c1), V2(c1 - c0, s1 - s0))  #38 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_curve)  #32 (line in Coconut source)


def _curves(start: float, sweep: float) -> T.List[Segment]:  #42 (line in Coconut source)
    if abs(sweep) < 0.0001:  #43 (line in Coconut source)
        return []  #44 (line in Coconut source)
    quarter = _math.copysign(_math.pi / 2, sweep)  #45 (line in Coconut source)
    whole = int(sweep / quarter + 1e-9)  #46 (line in Coconut source)
    rest = sweep - whole * quarter  #47 (line in Coconut source)
    return [  #48 (line in Coconut source)
        *(_curve(start + i * quarter, quarter) for i in range(whole)),  #49 (line in Coconut source)
        *([_curve(start + whole * quarter, rest),] if abs(rest) > 0.0001 else [])]  #50 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_curves)  #42 (line in Coconut source)


@_coconut_tco  #54 (line in Coconut source)
def bezierFromSweep(a: Angle) -> T.List[Segment]:  #54 (line in Coconut source)
    """
    bezierFromSweep :: Angle n -> [Segment Closed V2 n]
    -- the segments of an arc from the x axis
    """  #58 (line in Coconut source)
    return _coconut_tail_call_of(_curves)(0, a.radians)  #59 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bezierFromSweep)  #54 (line in Coconut source)


@_coconut_tco  #62 (line in Coconut source)
def arcT(start: Direction, sweep: Angle) -> Trail:  #62 (line in Coconut source)
    """
    arcT :: Direction V2 n -> Angle n -> Trail V2 n
    """  #65 (line in Coconut source)
    return _coconut_tail_call_of(trailFromSegments)(_curves(_get_theta(start).radians, sweep.radians))  #66 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(arcT)  #62 (line in Coconut source)


@_coconut_tco  #69 (line in Coconut source)
def arc(start: Direction, sweep: Angle) -> QDiagram:  #69 (line in Coconut source)
    """
    arc :: TrailLike t => Direction V2 n -> Angle n -> t
    -- part of the circle around the origin with radius 1, from a direction,
    --  and by an angle, which goes clockwise if it's negative
    """  #74 (line in Coconut source)
    return _coconut_tail_call_of(arc_)(1, start, sweep)  #75 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(arc)  #69 (line in Coconut source)


@_coconut_tco  #78 (line in Coconut source)
def arc_(r: float, start: Direction, sweep: Angle) -> QDiagram:  #78 (line in Coconut source)
    """
    arc' :: TrailLike t => n -> Direction V2 n -> Angle n -> t
    -- with some other radius
    """  #82 (line in Coconut source)
    return _coconut_tail_call_of(trailLike)((at)(scale(abs(r), arcT(start, sweep)), P(fromDirection(start) * abs(r))))  #83 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(arc_)  #78 (line in Coconut source)


@_coconut_tco  #86 (line in Coconut source)
def _between(start: Direction, end: Direction) -> Angle:  #86 (line in Coconut source)
    return _coconut_tail_call_of(normalizeAngle)(  #86 (line in Coconut source)
        _get_theta(end) - _get_theta(start))  #87 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_between)  #86 (line in Coconut source)


@_coconut_tco  #91 (line in Coconut source)
def arcCCW(start: Direction, end: Direction) -> QDiagram:  #91 (line in Coconut source)
    """
    arcCCW :: TrailLike t => Direction V2 n -> Direction V2 n -> t
    -- anticlockwise from one direction to another
    """  #95 (line in Coconut source)
    return _coconut_tail_call_of(arc)(start, _between(start, end))  #96 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(arcCCW)  #91 (line in Coconut source)


@_coconut_tco  #99 (line in Coconut source)
def arcCW(start: Direction, end: Direction) -> QDiagram:  #99 (line in Coconut source)
    """
    arcCW :: TrailLike t => Direction V2 n -> Direction V2 n -> t
    -- clockwise from one direction to another
    """  #103 (line in Coconut source)
    return _coconut_tail_call_of(arc)(start, -_between(end, start))  #104 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(arcCW)  #99 (line in Coconut source)


@_coconut_tco  #107 (line in Coconut source)
def wedge(r: float, start: Direction, sweep: Angle) -> QDiagram:  #107 (line in Coconut source)
    """
    wedge :: TrailLike t => n -> Direction V2 n -> Angle n -> t
    -- a slice of a circle
    """  #111 (line in Coconut source)
    out = fromDirection(start) * r  #112 (line in Coconut source)
    return _coconut_tail_call_of(trailLike)(  #113 (line in Coconut source)
        (at)  #117 (line in Coconut source)
        (glueTrail((_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)(  #113 (line in Coconut source)
        trailFromOffsets([out,]),  #114 (line in Coconut source)
        scale(r, arcT(start, sweep))),  #115 (line in Coconut source)
        trailFromOffsets([-rotate(sweep, out),]))),  #116 (line in Coconut source)
        origin))  #117 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(wedge)  #107 (line in Coconut source)


@_coconut_tco  #120 (line in Coconut source)
def arcBetween(p: Point, q: Point, height: float) -> QDiagram:  #120 (line in Coconut source)
    """
    arcBetween :: TrailLike t => Point V2 n -> Point V2 n -> n -> t
    -- an arc from p to q, which is as far as height to the right of the line
    --  between them, or to the left if that's negative
    """  #125 (line in Coconut source)
    v = q.unP - p.unP  #126 (line in Coconut source)
    h, d = abs(height), _math.hypot(v.x, v.y)  #127 (line in Coconut source)
    to_place = translation(p.unP).__mappend__(  #128 (line in Coconut source)
        Transformation(v.x / d, -v.y / d, v.y / d, v.x / d, 0, 0))  #129 (line in Coconut source)
    if h < 0.00001:  #131 (line in Coconut source)
        return _coconut_tail_call_of(transform)(to_place, fromOffsets([V2(d, 0),]))  #132 (line in Coconut source)
    half = _math.acos((d * d - 4 * h * h) / (d * d + 4 * h * h))  #133 (line in Coconut source)
    r = d / (2 * _math.sin(half))  #134 (line in Coconut source)
    up = height < 0  #135 (line in Coconut source)
    middle = V2(d / 2, h - r if up else r - h)  #136 (line in Coconut source)
    start = _math.pi / 2 + half if up else -_math.pi / 2 - half  #137 (line in Coconut source)
    sweep = Angle(-2 * half if up else 2 * half)  #138 (line in Coconut source)
    return _coconut_tail_call_of((transform))(  #139 (line in Coconut source)
        to_place.__mappend__(translation(middle)),  #140 (line in Coconut source)
        arc_(r, Direction(V2(_math.cos(start), _math.sin(start))), sweep))  #139 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(arcBetween)  #120 (line in Coconut source)


@_coconut_tco  #144 (line in Coconut source)
def annularWedge(outer: float, inner: float, start: Direction, sweep: Angle) -> QDiagram:  #144 (line in Coconut source)
    """
    annularWedge :: TrailLike t => n -> n -> Direction V2 n -> Angle n -> t
    -- a slice of a ring, from its outer and inner radius
    """  #148 (line in Coconut source)
    out = fromDirection(start)  #149 (line in Coconut source)
    end = Direction(rotate(sweep, out))  #150 (line in Coconut source)
    return _coconut_tail_call_of(trailLike)(  #151 (line in Coconut source)
        (at)  #156 (line in Coconut source)
        (glueTrail((_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)(  #151 (line in Coconut source)
        trailFromOffsets([out * (outer - inner),]),  #152 (line in Coconut source)
        scale(outer, arcT(start, sweep))),  #153 (line in Coconut source)
        trailFromOffsets([end.vector * (inner - outer),])),  #154 (line in Coconut source)
        scale(inner, arcT(end, -sweep)))),  #155 (line in Coconut source)
        P(out * inner)))  #156 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(annularWedge)  #144 (line in Coconut source)


__all__ = [  #159 (line in Coconut source)
    "arc",  #160 (line in Coconut source)
    "arc_",  #161 (line in Coconut source)
    "arcT",  #162 (line in Coconut source)
    "arcCCW",  #163 (line in Coconut source)
    "arcCW",  #164 (line in Coconut source)
    "bezierFromSweep",  #165 (line in Coconut source)
    "wedge",  #166 (line in Coconut source)
    "arcBetween",  #167 (line in Coconut source)
    "annularWedge"]  #168 (line in Coconut source)
