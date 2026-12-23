#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xe5003845

# Compiled with Coconut version 3.4.0-post_dev36
# This file was compiled from ../../../prelude-source/Diagrams/TwoD/Arrowheads.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Diagrams.TwoD.Arrowheads (the diagrams-lib package): what's at the ends of
arrows. An ArrowHT is a function from how long it should be and how wide the
arrow's shaft is to its path, and another one that joins it to the shaft, in
the shaft's colour.

For a head with some other angle, there's arrowheadTriangle and the rest, and
tri_ (Haskell's tri') and the others with a _ are the same for a tail.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev36', '39', True)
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




import math as _math  #12 (line in Coconut source)

from prelude.base.operators import _coconut_op_U3c_U3e  #14 (line in Coconut source)
from prelude.Diagrams.Angle import Angle  #15 (line in Coconut source)
from prelude.Diagrams.Angle import _get_theta  #15 (line in Coconut source)
from prelude.Diagrams.Angle import fullTurn  #15 (line in Coconut source)
from prelude.Diagrams.Core.Points import origin  #16 (line in Coconut source)
from prelude.Diagrams.Core.Transform import scale  #17 (line in Coconut source)
from prelude.Diagrams.Direction import Direction  #18 (line in Coconut source)
from prelude.Diagrams.Located import at  #19 (line in Coconut source)
from prelude.Diagrams.Path import Path  #20 (line in Coconut source)
from prelude.Diagrams.Path import toPath  #20 (line in Coconut source)
from prelude.Diagrams.Segment import bezier3  #21 (line in Coconut source)
from prelude.Diagrams.Segment import straight  #21 (line in Coconut source)
from prelude.Diagrams.Trail import Trail  #22 (line in Coconut source)
from prelude.Diagrams.Trail import closeTrail  #22 (line in Coconut source)
from prelude.Diagrams.Trail import glueTrail  #22 (line in Coconut source)
from prelude.Diagrams.Trail import trailFromOffsets  #22 (line in Coconut source)
from prelude.Diagrams.Trail import trailFromSegments  #22 (line in Coconut source)
from prelude.Diagrams.Trail import trailFromVertices  #22 (line in Coconut source)
from prelude.Diagrams.TwoD.Align import alignL  #30 (line in Coconut source)
from prelude.Diagrams.TwoD.Align import alignR  #30 (line in Coconut source)
from prelude.Diagrams.TwoD.Align import centerY  #30 (line in Coconut source)
from prelude.Diagrams.TwoD.Align import snugL  #30 (line in Coconut source)
from prelude.Diagrams.TwoD.Align import snugR  #30 (line in Coconut source)
from prelude.Diagrams.TwoD.Arc import arcT  #31 (line in Coconut source)
from prelude.Diagrams.TwoD.Polygons import NoOrient  #32 (line in Coconut source)
from prelude.Diagrams.TwoD.Polygons import PolygonOpts  #32 (line in Coconut source)
from prelude.Diagrams.TwoD.Polygons import PolyPolar  #32 (line in Coconut source)
from prelude.Diagrams.TwoD.Polygons import polyTrail  #32 (line in Coconut source)
from prelude.Diagrams.TwoD.Shapes import rect  #33 (line in Coconut source)
from prelude.Diagrams.TwoD.Transform import reflectX  #34 (line in Coconut source)
from prelude.Diagrams.TwoD.Transform import reflectY  #34 (line in Coconut source)
from prelude.Diagrams.TwoD.Transform import translateX  #34 (line in Coconut source)
from prelude.Diagrams.TwoD.Transform import translateY  #34 (line in Coconut source)
from prelude.Diagrams.TwoD.Vector import angleV  #35 (line in Coconut source)
from prelude.Diagrams.TwoD.Vector import unit_X  #35 (line in Coconut source)
from prelude.Linear.Affine import P  #36 (line in Coconut source)
from prelude.Linear.V2 import V2  #37 (line in Coconut source)


if TYPE_CHECKING:  #40 (line in Coconut source)
    ArrowHT = _coconut.TypeAliasType("ArrowHT", '_coconut.typing.Callable[[float, float], (_coconut.typing.Tuple[Path, Path])]')  # type: _coconut.typing.TypeAlias  #40 (line in Coconut source)
else:  #40 (line in Coconut source)
    ArrowHT = _coconut_type_alias('ArrowHT', '_coconut.typing.Callable[[float, float], (_coconut.typing.Tuple[Path, Path])]', _coconut.globals())  #40 (line in Coconut source)



_nothing = Path(())  #43 (line in Coconut source)


@_coconut_tco  #46 (line in Coconut source)
def _closed(trail: Trail) -> Path:  #46 (line in Coconut source)
    return _coconut_tail_call_of(toPath)(at(closeTrail(trail), origin))  #46 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_closed)  #46 (line in Coconut source)


@_coconut_tco  #49 (line in Coconut source)
def _symmetric(trail: Trail) -> Path:  #49 (line in Coconut source)
    """A trail and its mirror image, one after the other."""  #50 (line in Coconut source)
    return _coconut_tail_call_of(toPath)(at(glueTrail((_coconut_op_U3c_U3e)(trail, reflectY(trail))), origin))  #51 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_symmetric)  #49 (line in Coconut source)


@_coconut_tco  #54 (line in Coconut source)
def _joint(length: float, shaftWidth: float) -> Path:  #54 (line in Coconut source)
    """A triangle that fills what's between the shaft and a head that starts in front of its end."""  #55 (line in Coconut source)
    return _coconut_tail_call_of(_symmetric)(closeTrail(trailFromOffsets([V2(-length, 0), V2(0, shaftWidth / 2)])))  #56 (line in Coconut source)


# heads:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_joint)  #54 (line in Coconut source)


def arrowheadTriangle(theta: Angle) -> ArrowHT:  #62 (line in Coconut source)
    """
    arrowheadTriangle :: Angle n -> ArrowHT n
    -- an isosceles triangle
    """  #66 (line in Coconut source)

    def head(length: float, shaftWidth: float) -> (_coconut.typing.Tuple[Path, Path]):  #68 (line in Coconut source)
        r = length / (1 + _math.cos(_math.pi - theta.radians))  #69 (line in Coconut source)
        return (alignL(toPath(polyTrail(PolygonOpts(PolyPolar([theta, theta * -2], [r,] * 3), NoOrient())))), _nothing)  #70 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(head, None, lambda: {"float": lambda: float, "_coconut": lambda: _coconut, "Path": lambda: Path})  #68 (line in Coconut source)


    return head  #72 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(arrowheadTriangle)  #62 (line in Coconut source)


def arrowheadDart(theta: Angle) -> ArrowHT:  #75 (line in Coconut source)
    """
    arrowheadDart :: Angle n -> ArrowHT n
    -- a triangle whose back is bent inwards
    """  #79 (line in Coconut source)
    v = angleV(theta)  #80 (line in Coconut source)
    t1, t2 = unit_X + v, V2(-0.5, 0) - v  #81 (line in Coconut source)
    psi = _math.pi - _get_theta(-t2).radians  #82 (line in Coconut source)

    def head(length: float, shaftWidth: float) -> (_coconut.typing.Tuple[Path, Path]):  #84 (line in Coconut source)
        joint = shaftWidth / (2 * _math.tan(psi))  #85 (line in Coconut source)
        dart_path = snugL(toPath(at(glueTrail(  #86 (line in Coconut source)
            trailFromOffsets([t1, t2, reflectY(-t2), reflectY(-t1)]))  #87 (line in Coconut source)
            , origin)))  #88 (line in Coconut source)
        return (scale(max(1, (length - joint) / 1.5), dart_path), _joint(joint, shaftWidth))  #89 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(head, None, lambda: {"float": lambda: float, "_coconut": lambda: _coconut, "Path": lambda: Path})  #84 (line in Coconut source)


    return head  #91 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(arrowheadDart)  #75 (line in Coconut source)


def arrowheadHalfDart(theta: Angle) -> ArrowHT:  #94 (line in Coconut source)
    """
    arrowheadHalfDart :: Angle n -> ArrowHT n
    -- only the upper half of a dart
    """  #98 (line in Coconut source)
    v = angleV(theta)  #99 (line in Coconut source)
    t1, t2 = unit_X + v, unit_X * 0.5 - v  #100 (line in Coconut source)
    psi = _math.pi - _get_theta(-t2).radians  #101 (line in Coconut source)

    def head(length: float, shaftWidth: float) -> (_coconut.typing.Tuple[Path, Path]):  #103 (line in Coconut source)
        joint = shaftWidth / _math.tan(psi)  #104 (line in Coconut source)
        return (  #105 (line in Coconut source)
            (snugL)(  #110 (line in Coconut source)
            (translateY)(-shaftWidth / 2,  #109 (line in Coconut source)
            (scale)(max(1, (length - joint) / 1.5),  #108 (line in Coconut source)
            (translateX)(1.5,  #107 (line in Coconut source)
            _closed(trailFromOffsets([t1, t2])))))),  #106 (line in Coconut source)
            (snugR)((translateY)(-shaftWidth / 2, _closed(trailFromOffsets([V2(-joint, 0), V2(0, shaftWidth)])))))  #111 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(head, None, lambda: {"float": lambda: float, "_coconut": lambda: _coconut, "Path": lambda: Path})  #103 (line in Coconut source)


    return head  #114 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(arrowheadHalfDart)  #94 (line in Coconut source)


def arrowheadSpike(theta: Angle) -> ArrowHT:  #117 (line in Coconut source)
    """
    arrowheadSpike :: Angle n -> ArrowHT n
    -- with straight sides, and an arc at its back
    """  #121 (line in Coconut source)
    v = angleV(theta)  #122 (line in Coconut source)
    alpha = fullTurn / 2 - theta  #123 (line in Coconut source)
    a = 1 - 2 * _math.cos(theta.radians)  #124 (line in Coconut source)
    spike_path = snugL(_closed((_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)(  #125 (line in Coconut source)
        trailFromSegments([straight(unit_X + v),]),  #126 (line in Coconut source)
        arcT(Direction(angleV(alpha)), alpha * -2)),  #127 (line in Coconut source)
        trailFromOffsets([-(unit_X + reflectY(v)),]))))  #128 (line in Coconut source)

    def head(length: float, shaftWidth: float) -> (_coconut.typing.Tuple[Path, Path]):  #131 (line in Coconut source)
        y = shaftWidth / 2  #132 (line in Coconut source)
        r = (a * length + _math.sqrt(max(1, length * length + (1 - a * a) * y * y))) / (a * a - 1)  #133 (line in Coconut source)
        phi = Angle(_math.asin(max(-1, min(1, y / r))))  #134 (line in Coconut source)
        joint = (  #135 (line in Coconut source)
            (alignR)(  #138 (line in Coconut source)
            (centerY)(  #137 (line in Coconut source)
            _closed(arcT(Direction(angleV(-phi)), phi * 2)))))  #136 (line in Coconut source)
        return (scale(r, spike_path), scale(r, joint))  #140 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(head, None, lambda: {"float": lambda: float, "_coconut": lambda: _coconut, "Path": lambda: Path})  #131 (line in Coconut source)


    return head  #142 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(arrowheadSpike)  #117 (line in Coconut source)


def arrowheadThorn(theta: Angle) -> ArrowHT:  #145 (line in Coconut source)
    """
    arrowheadThorn :: Angle n -> ArrowHT n
    -- with curved sides
    """  #149 (line in Coconut source)
    v = angleV(theta)  #150 (line in Coconut source)
    t = v - V2(-0.5, 0)  #151 (line in Coconut source)
    psi = _math.pi - _get_theta(-t).radians  #152 (line in Coconut source)
    top = closeTrail(trailFromSegments([bezier3(unit_X, unit_X + v, unit_X + v), straight(-t)]))  #153 (line in Coconut source)
    thorn_path = snugL(_symmetric(top))  #154 (line in Coconut source)

    def head(length: float, shaftWidth: float) -> (_coconut.typing.Tuple[Path, Path]):  #156 (line in Coconut source)
        joint = shaftWidth / (2 * _math.tan(psi))  #157 (line in Coconut source)
        return (scale(max(1, (length - joint) / 1.5), thorn_path), _joint(joint, shaftWidth))  #158 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(head, None, lambda: {"float": lambda: float, "_coconut": lambda: _coconut, "Path": lambda: Path})  #156 (line in Coconut source)


    return head  #160 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(arrowheadThorn)  #145 (line in Coconut source)


def lineHead(length: float, shaftWidth: float) -> (_coconut.typing.Tuple[Path, Path]):  #163 (line in Coconut source)
    """
    lineHead :: ArrowHT n
    -- as if the shaft went on
    """  #167 (line in Coconut source)
    return (alignL(toPath(rect(length, shaftWidth))), _nothing)  #168 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lineHead)  #163 (line in Coconut source)


def noHead(length: float, shaftWidth: float) -> (_coconut.typing.Tuple[Path, Path]):  #171 (line in Coconut source)
    """
    noHead :: ArrowHT n
    """  #174 (line in Coconut source)
    return (_nothing, _nothing)  #175 (line in Coconut source)


#: tri, spike, thorn, dart, halfDart :: ArrowHT n
if not TYPE_CHECKING: _coconut_lazy_annotate_def(noHead)  #171 (line in Coconut source)


tri = arrowheadTriangle(fullTurn / 3)  #179 (line in Coconut source)
spike = arrowheadSpike(fullTurn * (3 / 8))  #180 (line in Coconut source)
thorn = arrowheadThorn(fullTurn * (3 / 8))  #181 (line in Coconut source)
dart = arrowheadDart(fullTurn * (2 / 5))  #182 (line in Coconut source)
halfDart = arrowheadHalfDart(fullTurn * (2 / 5))  #183 (line in Coconut source)


# tails:


def headToTail(head: ArrowHT) -> ArrowHT:  #189 (line in Coconut source)
    """
    headToTail :: ArrowHT n -> ArrowHT n
    -- the same, but the other way around
    """  #193 (line in Coconut source)

    def tail(length: float, shaftWidth: float) -> (_coconut.typing.Tuple[Path, Path]):  #195 (line in Coconut source)
        path, joint = head(length, shaftWidth)  #196 (line in Coconut source)
        return (reflectX(path), reflectX(joint))  #197 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(tail, None, lambda: {"float": lambda: float, "_coconut": lambda: _coconut, "Path": lambda: Path})  #195 (line in Coconut source)


    return tail  #199 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(headToTail)  #189 (line in Coconut source)


def arrowtailBlock(theta: Angle) -> ArrowHT:  #202 (line in Coconut source)
    """
    arrowtailBlock :: Angle n -> ArrowHT n
    -- a rectangle
    """  #206 (line in Coconut source)
    height = 2 * abs(_math.sin(theta.radians))  #207 (line in Coconut source)
    return lambda length, shaftWidth: (alignR(toPath(rect(length, length * height))), _nothing)  #208 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(arrowtailBlock)  #202 (line in Coconut source)


def arrowtailQuill(theta: Angle) -> ArrowHT:  #211 (line in Coconut source)
    """
    arrowtailQuill :: Angle n -> ArrowHT n
    -- like the feathers of a dart
    """  #215 (line in Coconut source)
    upper = angleV(theta) * 0.5  #216 (line in Coconut source)
    start = V2(0.5, 0)  #217 (line in Coconut source)
    corners = [start, upper + V2(5 / 8, 0), upper, V2(-0.1, 0), reflectY(upper), reflectY(upper) + V2(5 / 8, 0), start]  #218 (line in Coconut source)
    _, v1, _, _, _, v5, _ = corners  #219 (line in Coconut source)

    def tail(length: float, shaftWidth: float) -> (_coconut.typing.Tuple[Path, Path]):  #221 (line in Coconut source)
        path = (  #222 (line in Coconut source)
            (alignR)(  #225 (line in Coconut source)
            (scale)(length / 0.6,  #224 (line in Coconut source)
            _closed(trailFromVertices(map(P, corners))))))  #223 (line in Coconut source)
        s = 1 - shaftWidth / (v1.y - v5.y)  #227 (line in Coconut source)
        above, below = start + V2(0, shaftWidth / 2), start - V2(0, shaftWidth / 2)  #228 (line in Coconut source)
        joint = [start, above, v1 - (v1 - start) * s, start, v5 - (v5 - start) * s, below, start]  #229 (line in Coconut source)
        return (path, _closed(trailFromVertices(map(P, joint))))  #230 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(tail, None, lambda: {"float": lambda: float, "_coconut": lambda: _coconut, "Path": lambda: Path})  #221 (line in Coconut source)


    return tail  #232 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(arrowtailQuill)  #211 (line in Coconut source)


def lineTail(length: float, shaftWidth: float) -> (_coconut.typing.Tuple[Path, Path]):  #235 (line in Coconut source)
    """
    lineTail :: ArrowHT n
    """  #238 (line in Coconut source)
    return (alignR(toPath(rect(length, shaftWidth))), _nothing)  #239 (line in Coconut source)


#: noTail :: ArrowHT n
if not TYPE_CHECKING: _coconut_lazy_annotate_def(lineTail)  #235 (line in Coconut source)


noTail = noHead  #243 (line in Coconut source)

#: tri', spike', thorn', dart', halfDart', quill, block :: ArrowHT n
tri_ = headToTail(tri)  #246 (line in Coconut source)
spike_ = headToTail(spike)  #247 (line in Coconut source)
thorn_ = headToTail(thorn)  #248 (line in Coconut source)
dart_ = headToTail(dart)  #249 (line in Coconut source)
halfDart_ = headToTail(halfDart)  #250 (line in Coconut source)
quill = arrowtailQuill(fullTurn * (2 / 5))  #251 (line in Coconut source)
block = arrowtailBlock(fullTurn * (7 / 16))  #252 (line in Coconut source)


__all__ = [  #255 (line in Coconut source)
    "ArrowHT",  #256 (line in Coconut source)
    "tri",  #257 (line in Coconut source)
    "dart",  #258 (line in Coconut source)
    "halfDart",  #259 (line in Coconut source)
    "spike",  #260 (line in Coconut source)
    "thorn",  #261 (line in Coconut source)
    "lineHead",  #262 (line in Coconut source)
    "noHead",  #263 (line in Coconut source)
    "arrowheadTriangle",  #264 (line in Coconut source)
    "arrowheadDart",  #265 (line in Coconut source)
    "arrowheadHalfDart",  #266 (line in Coconut source)
    "arrowheadSpike",  #267 (line in Coconut source)
    "arrowheadThorn",  #268 (line in Coconut source)
    "headToTail",  #269 (line in Coconut source)
    "tri_",  #270 (line in Coconut source)
    "dart_",  #271 (line in Coconut source)
    "halfDart_",  #272 (line in Coconut source)
    "spike_",  #273 (line in Coconut source)
    "thorn_",  #274 (line in Coconut source)
    "lineTail",  #275 (line in Coconut source)
    "noTail",  #276 (line in Coconut source)
    "quill",  #277 (line in Coconut source)
    "block",  #278 (line in Coconut source)
    "arrowtailQuill",  #279 (line in Coconut source)
    "arrowtailBlock"]  #280 (line in Coconut source)
