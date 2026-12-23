#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xa8b81ad9

# Compiled with Coconut version 3.4.0-post_dev36
# This file was compiled from ../../../prelude-source/Diagrams/TwoD/Shapes.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Diagrams.TwoD.Shapes (the diagrams-lib package): lines, regular polygons, and
rectangles.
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



import math as _math  #6 (line in Coconut source)

from prelude.base.operators import _coconut_op_U3c_U3e  #8 (line in Coconut source)
from prelude.Diagrams.Angle import Angle  #9 (line in Coconut source)
from prelude.Diagrams.Core.Transform import scale  #10 (line in Coconut source)
from prelude.Diagrams.Core.Types import QDiagram  #11 (line in Coconut source)
from prelude.Diagrams.Direction import Direction  #12 (line in Coconut source)
from prelude.Diagrams.Located import at  #13 (line in Coconut source)
from prelude.Diagrams.Trail import Trail  #14 (line in Coconut source)
from prelude.Diagrams.Trail import closeTrail  #14 (line in Coconut source)
from prelude.Diagrams.Trail import emptyTrail  #14 (line in Coconut source)
from prelude.Diagrams.Trail import glueTrail  #14 (line in Coconut source)
from prelude.Diagrams.Trail import trailFromOffsets  #14 (line in Coconut source)
from prelude.Diagrams.TrailLike import fromVertices  #15 (line in Coconut source)
from prelude.Diagrams.TrailLike import trailLike  #15 (line in Coconut source)
from prelude.Diagrams.TwoD.Arc import arcT  #16 (line in Coconut source)
from prelude.Diagrams.TwoD.Polygons import PolygonOpts  #17 (line in Coconut source)
from prelude.Diagrams.TwoD.Polygons import PolyRegular  #17 (line in Coconut source)
from prelude.Diagrams.TwoD.Polygons import polygon  #17 (line in Coconut source)
from prelude.Diagrams.TwoD.Types import p2  #18 (line in Coconut source)
from prelude.Linear.V2 import V2  #19 (line in Coconut source)


@_coconut_tco  #22 (line in Coconut source)
def hrule(d: float) -> QDiagram:  #22 (line in Coconut source)
    """
    hrule :: TrailLike t => n -> t
    -- a horizontal line, around the origin
    """  #26 (line in Coconut source)
    return _coconut_tail_call_of(fromVertices)([p2(-d / 2, 0), p2(d / 2, 0)])  #27 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hrule)  #22 (line in Coconut source)


@_coconut_tco  #30 (line in Coconut source)
def vrule(d: float) -> QDiagram:  #30 (line in Coconut source)
    """
    vrule :: TrailLike t => n -> t
    -- a vertical line, around the origin, that goes down
    """  #34 (line in Coconut source)
    return _coconut_tail_call_of(fromVertices)([p2(0, d / 2), p2(0, -d / 2)])  #35 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vrule)  #30 (line in Coconut source)


@_coconut_tco  #38 (line in Coconut source)
def rect(w: float, h: float) -> QDiagram:  #38 (line in Coconut source)
    """
    rect :: TrailLike t => n -> n -> t
    -- a rectangle around the origin, from its width and height
    """  #42 (line in Coconut source)
    return _coconut_tail_call_of(trailLike)((at)(closeTrail(trailFromOffsets([V2(0, h), V2(-w, 0), V2(0, -h)])), p2(w / 2, -h / 2)))  #43 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rect)  #38 (line in Coconut source)


@_coconut_tco  #46 (line in Coconut source)
def square(d: float) -> QDiagram:  #46 (line in Coconut source)
    """
    square :: TrailLike t => n -> t
    """  #49 (line in Coconut source)
    return _coconut_tail_call_of(rect)(d, d)  #50 (line in Coconut source)


#: unitSquare :: TrailLike t => t
if not TYPE_CHECKING: _coconut_lazy_annotate_def(square)  #46 (line in Coconut source)


unitSquare = square(1)  #54 (line in Coconut source)


@_coconut_tco  #57 (line in Coconut source)
def regPoly(n: int, side: float) -> QDiagram:  #57 (line in Coconut source)
    """
    regPoly :: TrailLike t => Int -> n -> t
    -- a regular polygon with n sides, from how long they are
    """  #61 (line in Coconut source)
    return _coconut_tail_call_of(polygon)(PolygonOpts(PolyRegular(n, side / (2 * _math.sin(_math.pi / n)))))  #62 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(regPoly)  #57 (line in Coconut source)


@_coconut_tco  #65 (line in Coconut source)
def triangle(side: float) -> QDiagram:  #65 (line in Coconut source)
    """
    triangle :: TrailLike t => n -> t
    """  #68 (line in Coconut source)
    return _coconut_tail_call_of(regPoly)(3, side)  #69 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(triangle)  #65 (line in Coconut source)


eqTriangle = triangle  #72 (line in Coconut source)


@_coconut_tco  #75 (line in Coconut source)
def pentagon(side: float) -> QDiagram:  #75 (line in Coconut source)
    """
    pentagon :: TrailLike t => n -> t
    """  #78 (line in Coconut source)
    return _coconut_tail_call_of(regPoly)(5, side)  #79 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pentagon)  #75 (line in Coconut source)


@_coconut_tco  #82 (line in Coconut source)
def hexagon(side: float) -> QDiagram:  #82 (line in Coconut source)
    """
    hexagon :: TrailLike t => n -> t
    """  #85 (line in Coconut source)
    return _coconut_tail_call_of(regPoly)(6, side)  #86 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hexagon)  #82 (line in Coconut source)


@_coconut_tco  #89 (line in Coconut source)
def heptagon(side: float) -> QDiagram:  #89 (line in Coconut source)
    """
    heptagon :: TrailLike t => n -> t
    """  #92 (line in Coconut source)
    return _coconut_tail_call_of(regPoly)(7, side)  #93 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(heptagon)  #89 (line in Coconut source)


septagon = heptagon  #96 (line in Coconut source)


@_coconut_tco  #99 (line in Coconut source)
def octagon(side: float) -> QDiagram:  #99 (line in Coconut source)
    """
    octagon :: TrailLike t => n -> t
    """  #102 (line in Coconut source)
    return _coconut_tail_call_of(regPoly)(8, side)  #103 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(octagon)  #99 (line in Coconut source)


@_coconut_tco  #106 (line in Coconut source)
def nonagon(side: float) -> QDiagram:  #106 (line in Coconut source)
    """
    nonagon :: TrailLike t => n -> t
    """  #109 (line in Coconut source)
    return _coconut_tail_call_of(regPoly)(9, side)  #110 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nonagon)  #106 (line in Coconut source)


@_coconut_tco  #113 (line in Coconut source)
def decagon(side: float) -> QDiagram:  #113 (line in Coconut source)
    """
    decagon :: TrailLike t => n -> t
    """  #116 (line in Coconut source)
    return _coconut_tail_call_of(regPoly)(10, side)  #117 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decagon)  #113 (line in Coconut source)


@_coconut_tco  #120 (line in Coconut source)
def hendecagon(side: float) -> QDiagram:  #120 (line in Coconut source)
    """
    hendecagon :: TrailLike t => n -> t
    """  #123 (line in Coconut source)
    return _coconut_tail_call_of(regPoly)(11, side)  #124 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hendecagon)  #120 (line in Coconut source)


@_coconut_tco  #127 (line in Coconut source)
def dodecagon(side: float) -> QDiagram:  #127 (line in Coconut source)
    """
    dodecagon :: TrailLike t => n -> t
    """  #130 (line in Coconut source)
    return _coconut_tail_call_of(regPoly)(12, side)  #131 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dodecagon)  #127 (line in Coconut source)


class RoundedRectOpts(_coconut.typing.NamedTuple("RoundedRectOpts", [("radiusTL", 'float'), ("radiusTR", 'float'), ("radiusBL", 'float'), ("radiusBR", 'float')])):  #134 (line in Coconut source)
    """
    data RoundedRectOpts d = RoundedRectOpts {_radiusTL, _radiusTR, _radiusBL, _radiusBR :: d}
    """  #137 (line in Coconut source)


    __slots__ = ()  #134 (line in Coconut source)
    _coconut_is_data = True  #134 (line in Coconut source)
    __match_args__ = ('radiusTL', 'radiusTR', 'radiusBL', 'radiusBR')  #134 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #134 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #134 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #134 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #134 (line in Coconut source)
    def __eq__(self, other):  #134 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #134 (line in Coconut source)
    def __hash__(self):  #134 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #134 (line in Coconut source)
    if not TYPE_CHECKING:  #134 (line in Coconut source)
        radiusTL: float  #134 (line in Coconut source)
        radiusTR: float  #134 (line in Coconut source)
        radiusBL: float  #134 (line in Coconut source)
        radiusBR: float  #134 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #134 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #134 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #134 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #134 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #134 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (radiusTL, radiusTR, radiusBL, radiusBR,) = _coconut.data_field_getters(4)  #134 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #134 (line in Coconut source)
    def __new__(cls, radiusTL: float=0, radiusTR: float=0, radiusBL: float=0, radiusBR: float=0):  #134 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (radiusTL, radiusTR, radiusBL, radiusBR))  #134 (line in Coconut source)
    if not TYPE_CHECKING:  #134 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3]}  #134 (line in Coconut source)
        _field_defaults = {"radiusTL": __new__.__defaults__[0], "radiusTR": __new__.__defaults__[1], "radiusBL": __new__.__defaults__[2], "radiusBR": __new__.__defaults__[3]}  #134 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('radiusTL', 'radiusTR', 'radiusBL', 'radiusBR'))  #134 (line in Coconut source)

@_coconut_tco  #140 (line in Coconut source)
def roundedRect(w: float, h: float, r: float) -> QDiagram:  #140 (line in Coconut source)
    """
    roundedRect :: TrailLike t => n -> n -> n -> t
    -- a rectangle with round corners, which go inwards if the radius is
    --  negative
    """  #145 (line in Coconut source)
    return _coconut_tail_call_of(roundedRect_)(w, h, RoundedRectOpts(r, r, r, r))  #146 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(roundedRect)  #140 (line in Coconut source)


def _sign(x: float) -> int:  #149 (line in Coconut source)
    return -1 if x < 0 else 1  #149 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sign)  #149 (line in Coconut source)


@_coconut_tco  #152 (line in Coconut source)
def roundedRect_(w: float, h: float, opts: RoundedRectOpts) -> QDiagram:  #152 (line in Coconut source)
    """
    roundedRect' :: TrailLike t => n -> n -> RoundedRectOpts n -> t
    -- with a radius for each corner, which can't be larger than there's room for
    """  #156 (line in Coconut source)
    diagonal = _math.hypot(w, h)  #157 (line in Coconut source)
    top_left, top_right, bottom_left, bottom_right = opts  #158 (line in Coconut source)

    def beside(length: float, other: float, r: float) -> float:  #160 (line in Coconut source)
        return _sign(r) * max(length / 2, min(length - abs(other), abs(r))) if abs(r) > length / 2 else r  #161 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(beside, None, lambda: {"float": lambda: float})  #160 (line in Coconut source)


    def opposite(other: float, r: float) -> float:  #163 (line in Coconut source)
        return _sign(r) * max(diagonal / 2, min(abs(r), diagonal + other)) if r < 0 > other and abs(r) > diagonal / 2 else r  #164 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(opposite, None, lambda: {"float": lambda: float})  #163 (line in Coconut source)


    @_coconut_tco  #166 (line in Coconut source)
    def clamped(horizontal: float, vertical: float, across: float, r: float) -> float:  #166 (line in Coconut source)
        return _coconut_tail_call_of(opposite)(across, beside(h, vertical, beside(w, horizontal, r)))  #167 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(clamped, None, lambda: {"float": lambda: float})  #166 (line in Coconut source)


    tl = clamped(top_right, bottom_left, bottom_right, top_left)  #169 (line in Coconut source)
    bl = clamped(bottom_right, top_left, top_right, bottom_left)  #170 (line in Coconut source)
    tr = clamped(top_left, bottom_right, bottom_left, top_right)  #171 (line in Coconut source)
    br = clamped(bottom_left, top_right, top_left, bottom_right)  #172 (line in Coconut source)

    @_coconut_tco  #174 (line in Coconut source)
    def corner(k: int, r: float) -> Trail:  #174 (line in Coconut source)
        if r == 0:  #175 (line in Coconut source)
            return emptyTrail  #176 (line in Coconut source)
        start = (k + (3 if r < 0 else 0)) * _math.pi / 2  #177 (line in Coconut source)
        sweep = Angle(_sign(r) * _math.pi / 2)  #178 (line in Coconut source)
        return _coconut_tail_call_of(scale)(abs(r), arcT(Direction(V2(_math.cos(start), _math.sin(start))), sweep))  #179 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(corner, None, lambda: {"int": lambda: int, "float": lambda: float, "Trail": lambda: Trail})  #174 (line in Coconut source)


    side = lambda x, y: trailFromOffsets([V2(x, y),])  #181 (line in Coconut source)
    return _coconut_tail_call_of(trailLike)(  #182 (line in Coconut source)
        (at)  #187 (line in Coconut source)
        (glueTrail((_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)(  #182 (line in Coconut source)
        side(0, h - abs(tr) - abs(br)), corner(0, tr)),  #183 (line in Coconut source)
        side(abs(tr) + abs(tl) - w, 0)), corner(1, tl)),  #184 (line in Coconut source)
        side(0, abs(tl) + abs(bl) - h)), corner(2, bl)),  #185 (line in Coconut source)
        side(w - abs(bl) - abs(br), 0)), corner(3, br))),  #186 (line in Coconut source)
        p2(w / 2, abs(br) - h / 2)))  #187 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(roundedRect_)  #152 (line in Coconut source)


__all__ = [  #190 (line in Coconut source)
    "hrule",  #191 (line in Coconut source)
    "vrule",  #192 (line in Coconut source)
    "rect",  #193 (line in Coconut source)
    "square",  #194 (line in Coconut source)
    "unitSquare",  #195 (line in Coconut source)
    "regPoly",  #196 (line in Coconut source)
    "triangle",  #197 (line in Coconut source)
    "eqTriangle",  #198 (line in Coconut source)
    "pentagon",  #199 (line in Coconut source)
    "hexagon",  #200 (line in Coconut source)
    "heptagon",  #201 (line in Coconut source)
    "septagon",  #202 (line in Coconut source)
    "octagon",  #203 (line in Coconut source)
    "nonagon",  #204 (line in Coconut source)
    "decagon",  #205 (line in Coconut source)
    "hendecagon",  #206 (line in Coconut source)
    "dodecagon",  #207 (line in Coconut source)
    "RoundedRectOpts",  #208 (line in Coconut source)
    "roundedRect",  #209 (line in Coconut source)
    "roundedRect_"]  #210 (line in Coconut source)
