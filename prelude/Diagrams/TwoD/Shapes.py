#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xba5f6bb

# Compiled with Coconut version 3.4.0-post_dev75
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
from prelude.Diagrams.TrailLike import fromVertices  #21 (line in Coconut source)
from prelude.Diagrams.TrailLike import trailLike  #21 (line in Coconut source)
from prelude.Diagrams.TwoD.Arc import arcT  #22 (line in Coconut source)
from prelude.Diagrams.TwoD.Polygons import PolygonOpts  #23 (line in Coconut source)
from prelude.Diagrams.TwoD.Polygons import PolyRegular  #23 (line in Coconut source)
from prelude.Diagrams.TwoD.Polygons import polygon  #23 (line in Coconut source)
from prelude.Diagrams.TwoD.Types import p2  #24 (line in Coconut source)
from prelude.Linear.V2 import V2  #25 (line in Coconut source)


@_coconut_tco  #28 (line in Coconut source)
def hrule(d: float) -> QDiagram:  #28 (line in Coconut source)
    """
    hrule :: TrailLike t => n -> t
    -- a horizontal line, around the origin
    """  #32 (line in Coconut source)
    return _coconut_tail_call_of(fromVertices)([p2(-d / 2, 0), p2(d / 2, 0)])  #33 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hrule)  #28 (line in Coconut source)


@_coconut_tco  #36 (line in Coconut source)
def vrule(d: float) -> QDiagram:  #36 (line in Coconut source)
    """
    vrule :: TrailLike t => n -> t
    -- a vertical line, around the origin, that goes down
    """  #40 (line in Coconut source)
    return _coconut_tail_call_of(fromVertices)([p2(0, d / 2), p2(0, -d / 2)])  #41 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vrule)  #36 (line in Coconut source)


@_coconut_tco  #44 (line in Coconut source)
def rect(w: float, h: float) -> QDiagram:  #44 (line in Coconut source)
    """
    rect :: TrailLike t => n -> n -> t
    -- a rectangle around the origin, from its width and height
    """  #48 (line in Coconut source)
    return _coconut_tail_call_of(trailLike)(  #49 (line in Coconut source)
        (at)  #51 (line in Coconut source)
        (  #49 (line in Coconut source)
        closeTrail(trailFromOffsets([V2(0, h), V2(-w, 0), V2(0, -h)])),  #50 (line in Coconut source)
        p2(w / 2, -h / 2)))  #51 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rect)  #44 (line in Coconut source)


@_coconut_tco  #55 (line in Coconut source)
def square(d: float) -> QDiagram:  #55 (line in Coconut source)
    """
    square :: TrailLike t => n -> t
    """  #58 (line in Coconut source)
    return _coconut_tail_call_of(rect)(d, d)  #59 (line in Coconut source)


#: unitSquare :: TrailLike t => t
if not TYPE_CHECKING: _coconut_lazy_annotate_def(square)  #55 (line in Coconut source)


unitSquare = square(1)  #63 (line in Coconut source)


@_coconut_tco  #66 (line in Coconut source)
def regPoly(n: int, side: float) -> QDiagram:  #66 (line in Coconut source)
    """
    regPoly :: TrailLike t => Int -> n -> t
    -- a regular polygon with n sides, from how long they are
    """  #70 (line in Coconut source)
    return _coconut_tail_call_of(polygon)(PolygonOpts(PolyRegular(n, side / (2 * _math.sin(_math.pi / n)))))  #71 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(regPoly)  #66 (line in Coconut source)


@_coconut_tco  #74 (line in Coconut source)
def triangle(side: float) -> QDiagram:  #74 (line in Coconut source)
    """
    triangle :: TrailLike t => n -> t
    """  #77 (line in Coconut source)
    return _coconut_tail_call_of(regPoly)(3, side)  #78 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(triangle)  #74 (line in Coconut source)


eqTriangle = triangle  #81 (line in Coconut source)


@_coconut_tco  #84 (line in Coconut source)
def pentagon(side: float) -> QDiagram:  #84 (line in Coconut source)
    """
    pentagon :: TrailLike t => n -> t
    """  #87 (line in Coconut source)
    return _coconut_tail_call_of(regPoly)(5, side)  #88 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pentagon)  #84 (line in Coconut source)


@_coconut_tco  #91 (line in Coconut source)
def hexagon(side: float) -> QDiagram:  #91 (line in Coconut source)
    """
    hexagon :: TrailLike t => n -> t
    """  #94 (line in Coconut source)
    return _coconut_tail_call_of(regPoly)(6, side)  #95 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hexagon)  #91 (line in Coconut source)


@_coconut_tco  #98 (line in Coconut source)
def heptagon(side: float) -> QDiagram:  #98 (line in Coconut source)
    """
    heptagon :: TrailLike t => n -> t
    """  #101 (line in Coconut source)
    return _coconut_tail_call_of(regPoly)(7, side)  #102 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(heptagon)  #98 (line in Coconut source)


septagon = heptagon  #105 (line in Coconut source)


@_coconut_tco  #108 (line in Coconut source)
def octagon(side: float) -> QDiagram:  #108 (line in Coconut source)
    """
    octagon :: TrailLike t => n -> t
    """  #111 (line in Coconut source)
    return _coconut_tail_call_of(regPoly)(8, side)  #112 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(octagon)  #108 (line in Coconut source)


@_coconut_tco  #115 (line in Coconut source)
def nonagon(side: float) -> QDiagram:  #115 (line in Coconut source)
    """
    nonagon :: TrailLike t => n -> t
    """  #118 (line in Coconut source)
    return _coconut_tail_call_of(regPoly)(9, side)  #119 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nonagon)  #115 (line in Coconut source)


@_coconut_tco  #122 (line in Coconut source)
def decagon(side: float) -> QDiagram:  #122 (line in Coconut source)
    """
    decagon :: TrailLike t => n -> t
    """  #125 (line in Coconut source)
    return _coconut_tail_call_of(regPoly)(10, side)  #126 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decagon)  #122 (line in Coconut source)


@_coconut_tco  #129 (line in Coconut source)
def hendecagon(side: float) -> QDiagram:  #129 (line in Coconut source)
    """
    hendecagon :: TrailLike t => n -> t
    """  #132 (line in Coconut source)
    return _coconut_tail_call_of(regPoly)(11, side)  #133 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hendecagon)  #129 (line in Coconut source)


@_coconut_tco  #136 (line in Coconut source)
def dodecagon(side: float) -> QDiagram:  #136 (line in Coconut source)
    """
    dodecagon :: TrailLike t => n -> t
    """  #139 (line in Coconut source)
    return _coconut_tail_call_of(regPoly)(12, side)  #140 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dodecagon)  #136 (line in Coconut source)


class RoundedRectOpts(_coconut.NamedTuple("RoundedRectOpts", [("radiusTL", 'float'), ("radiusTR", 'float'), ("radiusBL", 'float'), ("radiusBR", 'float')])):  #143 (line in Coconut source)
    """
    data RoundedRectOpts d = RoundedRectOpts {_radiusTL, _radiusTR, _radiusBL, _radiusBR :: d}
    """  #151 (line in Coconut source)


    __slots__ = ()  #143 (line in Coconut source)
    _coconut_is_data = True  #143 (line in Coconut source)
    __match_args__ = ('radiusTL', 'radiusTR', 'radiusBL', 'radiusBR')  #143 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #143 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #143 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #143 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #143 (line in Coconut source)
    def __eq__(self, other):  #143 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #143 (line in Coconut source)
    def __hash__(self):  #143 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #143 (line in Coconut source)
    if not TYPE_CHECKING:  #143 (line in Coconut source)
        radiusTL: float  #143 (line in Coconut source)
        radiusTR: float  #143 (line in Coconut source)
        radiusBL: float  #143 (line in Coconut source)
        radiusBR: float  #143 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #143 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #143 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #143 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #143 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #143 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (radiusTL, radiusTR, radiusBL, radiusBR,) = _coconut.data_field_getters(4)  #143 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #143 (line in Coconut source)
    def __new__(cls,  #143 (line in Coconut source)
        radiusTL: float=0,  #144 (line in Coconut source)
        radiusTR: float=0,  #145 (line in Coconut source)
        radiusBL: float=0,  #146 (line in Coconut source)
        radiusBR: float=0):  #147 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (radiusTL, radiusTR, radiusBL, radiusBR))  #143 (line in Coconut source)
    if not TYPE_CHECKING:  #143 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3]}  #143 (line in Coconut source)
        _field_defaults = {"radiusTL": __new__.__defaults__[0], "radiusTR": __new__.__defaults__[1], "radiusBL": __new__.__defaults__[2], "radiusBR": __new__.__defaults__[3]}  #143 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('radiusTL', 'radiusTR', 'radiusBL', 'radiusBR'))  #143 (line in Coconut source)

@_coconut_tco  #154 (line in Coconut source)
def roundedRect(w: float, h: float, r: float) -> QDiagram:  #154 (line in Coconut source)
    """
    roundedRect :: TrailLike t => n -> n -> n -> t
    -- a rectangle with round corners, which go inwards if the radius is
    --  negative
    """  #159 (line in Coconut source)
    return _coconut_tail_call_of(roundedRect_)(w, h, RoundedRectOpts(r, r, r, r))  #160 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(roundedRect)  #154 (line in Coconut source)


def _sign(x: float) -> int:  #163 (line in Coconut source)
    return -1 if x < 0 else 1  #163 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sign)  #163 (line in Coconut source)


@_coconut_tco  #166 (line in Coconut source)
def roundedRect_(w: float, h: float, opts: RoundedRectOpts) -> QDiagram:  #166 (line in Coconut source)
    """
    roundedRect' :: TrailLike t => n -> n -> RoundedRectOpts n -> t
    -- with a radius for each corner, which can't be larger than there's room for
    """  #170 (line in Coconut source)
    diagonal = _math.hypot(w, h)  #171 (line in Coconut source)
    top_left, top_right, bottom_left, bottom_right = opts  #172 (line in Coconut source)

    def beside(length: float, other: float, r: float) -> float:  #174 (line in Coconut source)
        return (  #175 (line in Coconut source)
            _sign(r) * max(length / 2, min(length - abs(other), abs(r)))  #176 (line in Coconut source)
            if abs(r) > length / 2  #177 (line in Coconut source)
            else r)  #178 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(beside, None, lambda: {"float": lambda: float})  #174 (line in Coconut source)


    def opposite(other: float, r: float) -> float:  #181 (line in Coconut source)
        return (  #182 (line in Coconut source)
            _sign(r) * max(diagonal / 2, min(abs(r), diagonal + other))  #183 (line in Coconut source)
            if r < 0 > other and abs(r) > diagonal / 2  #184 (line in Coconut source)
            else r)  #185 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(opposite, None, lambda: {"float": lambda: float})  #181 (line in Coconut source)


    @_coconut_tco  #188 (line in Coconut source)
    def clamped(horizontal: float, vertical: float, across: float, r: float) -> float:  #188 (line in Coconut source)
        return _coconut_tail_call_of(opposite)(across, beside(h, vertical, beside(w, horizontal, r)))  #189 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(clamped, None, lambda: {"float": lambda: float})  #188 (line in Coconut source)


    tl = clamped(top_right, bottom_left, bottom_right, top_left)  #191 (line in Coconut source)
    bl = clamped(bottom_right, top_left, top_right, bottom_left)  #192 (line in Coconut source)
    tr = clamped(top_left, bottom_right, bottom_left, top_right)  #193 (line in Coconut source)
    br = clamped(bottom_left, top_right, top_left, bottom_right)  #194 (line in Coconut source)

    @_coconut_tco  #196 (line in Coconut source)
    def corner(k: int, r: float) -> Trail:  #196 (line in Coconut source)
        if r == 0:  #197 (line in Coconut source)
            return emptyTrail  #198 (line in Coconut source)
        start = (k + (3 if r < 0 else 0)) * _math.pi / 2  #199 (line in Coconut source)
        sweep = Angle(_sign(r) * _math.pi / 2)  #200 (line in Coconut source)
        return _coconut_tail_call_of(scale)(  #201 (line in Coconut source)
            abs(r), arcT(Direction(V2(_math.cos(start), _math.sin(start))), sweep))  #202 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(corner, None, lambda: {"int": lambda: int, "float": lambda: float, "Trail": lambda: Trail})  #196 (line in Coconut source)


    side = lambda x, y: trailFromOffsets([V2(x, y),])  #205 (line in Coconut source)
    return _coconut_tail_call_of(trailLike)(  #206 (line in Coconut source)
        (at)  #211 (line in Coconut source)
        (glueTrail((_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)(  #206 (line in Coconut source)
        side(0, h - abs(tr) - abs(br)), corner(0, tr)),  #207 (line in Coconut source)
        side(abs(tr) + abs(tl) - w, 0)), corner(1, tl)),  #208 (line in Coconut source)
        side(0, abs(tl) + abs(bl) - h)), corner(2, bl)),  #209 (line in Coconut source)
        side(w - abs(bl) - abs(br), 0)), corner(3, br))),  #210 (line in Coconut source)
        p2(w / 2, abs(br) - h / 2)))  #211 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(roundedRect_)  #166 (line in Coconut source)


__all__ = [  #214 (line in Coconut source)
    "hrule",  #215 (line in Coconut source)
    "vrule",  #216 (line in Coconut source)
    "rect",  #217 (line in Coconut source)
    "square",  #218 (line in Coconut source)
    "unitSquare",  #219 (line in Coconut source)
    "regPoly",  #220 (line in Coconut source)
    "triangle",  #221 (line in Coconut source)
    "eqTriangle",  #222 (line in Coconut source)
    "pentagon",  #223 (line in Coconut source)
    "hexagon",  #224 (line in Coconut source)
    "heptagon",  #225 (line in Coconut source)
    "septagon",  #226 (line in Coconut source)
    "octagon",  #227 (line in Coconut source)
    "nonagon",  #228 (line in Coconut source)
    "decagon",  #229 (line in Coconut source)
    "hendecagon",  #230 (line in Coconut source)
    "dodecagon",  #231 (line in Coconut source)
    "RoundedRectOpts",  #232 (line in Coconut source)
    "roundedRect",  #233 (line in Coconut source)
    "roundedRect_"]  #234 (line in Coconut source)
