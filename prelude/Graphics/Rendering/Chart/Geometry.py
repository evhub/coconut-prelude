#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x97c20bc1

# Compiled with Coconut version 3.4.0-post_dev35
# This file was compiled from ../../../../prelude-source/Graphics/Rendering/Chart/Geometry.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Graphics.Rendering.Chart.Geometry (the Chart package): points, paths, and
transformations of the plane that charts are drawn on, where y goes down.

    moveTo(Point(0, 0)) <> lineTo(Point(10, 0)) <> lineTo_(10, 5) <> close

Functions whose names end with a prime in Haskell end with an underscore here.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev35', '39', True)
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
if _coconut_pop_path:
    _coconut_sys.path.pop(0)
    _coconut_loaded_header = _coconut_sys.modules.get('__coconut__')
    if _coconut_loaded_header is not None:
        _coconut_headers = _coconut_sys.__dict__.setdefault("_coconut_headers", {})
        _coconut_headers.setdefault(getattr(_coconut_loaded_header, "_coconut_header_info", None), _coconut_loaded_header)
        _coconut_headers.setdefault(_coconut_os.path.dirname(getattr(_coconut_loaded_header, "__file__", None) or ""), _coconut_loaded_header)
if _coconut_other_header is not None:
    _coconut_sys.modules['__coconut__'] = _coconut_other_header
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



import math  #10 (line in Coconut source)
if TYPE_CHECKING:  #11 (line in Coconut source)
    import typing as T  #11 (line in Coconut source)
else:  #11 (line in Coconut source)
    try:  #11 (line in Coconut source)
        T = _coconut.typing  #11 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #11 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #11 (line in Coconut source)

from prelude.base.classes import mconcat  #13 (line in Coconut source)


class Point(_coconut.typing.NamedTuple("Point", [("x", 'float'), ("y", 'float')])):  #16 (line in Coconut source)
    """
    data Point = Point {p_x :: Double, p_y :: Double}
    """  #19 (line in Coconut source)


    __slots__ = ()  #16 (line in Coconut source)
    _coconut_is_data = True  #16 (line in Coconut source)
    __match_args__ = ('x', 'y')  #16 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #16 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #16 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #16 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #16 (line in Coconut source)
    def __eq__(self, other):  #16 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #16 (line in Coconut source)
    def __hash__(self):  #16 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #16 (line in Coconut source)
    if not TYPE_CHECKING:  #16 (line in Coconut source)
        x: float  #16 (line in Coconut source)
        y: float  #16 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #16 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #16 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #16 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #16 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #16 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x, y,) = _coconut.data_field_getters(2)  #16 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #16 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x', 'y'))  #16 (line in Coconut source)

class Vector(_coconut.typing.NamedTuple("Vector", [("x", 'float'), ("y", 'float')])):  #22 (line in Coconut source)
    """
    data Vector = Vector {v_x :: Double, v_y :: Double}
    """  #25 (line in Coconut source)


    __slots__ = ()  #22 (line in Coconut source)
    _coconut_is_data = True  #22 (line in Coconut source)
    __match_args__ = ('x', 'y')  #22 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #22 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #22 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #22 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #22 (line in Coconut source)
    def __eq__(self, other):  #22 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #22 (line in Coconut source)
    def __hash__(self):  #22 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #22 (line in Coconut source)
    if not TYPE_CHECKING:  #22 (line in Coconut source)
        x: float  #22 (line in Coconut source)
        y: float  #22 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #22 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #22 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #22 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #22 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #22 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x, y,) = _coconut.data_field_getters(2)  #22 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #22 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x', 'y'))  #22 (line in Coconut source)

if TYPE_CHECKING:  #28 (line in Coconut source)
    Range = _coconut.TypeAliasType("Range", '(_coconut.typing.Tuple[float, float])')  # type: _coconut.typing.TypeAlias  #28 (line in Coconut source)
else:  #28 (line in Coconut source)
    Range = _coconut_type_alias('Range', '(_coconut.typing.Tuple[float, float])', _coconut.globals())  #28 (line in Coconut source)

if TYPE_CHECKING:  #29 (line in Coconut source)
    RectSize = _coconut.TypeAliasType("RectSize", '(_coconut.typing.Tuple[float, float])')  # type: _coconut.typing.TypeAlias  #29 (line in Coconut source)
else:  #29 (line in Coconut source)
    RectSize = _coconut_type_alias('RectSize', '(_coconut.typing.Tuple[float, float])', _coconut.globals())  #29 (line in Coconut source)



def pointToVec(p: Point) -> Vector:  #32 (line in Coconut source)
    """
    pointToVec :: Point -> Vector
    """  #35 (line in Coconut source)
    return Vector(p.x, p.y)  #36 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pointToVec)  #32 (line in Coconut source)


def vangle(v: Vector) -> float:  #39 (line in Coconut source)
    """
    vangle :: Vector -> Double
    -- between -pi/2 and 3*pi/2
    """  #43 (line in Coconut source)
    return math.atan2(v.y, v.x) + (2 * math.pi if v.x < 0 and v.y < 0 else 0)  #44 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vangle)  #39 (line in Coconut source)


@_coconut_tco  #47 (line in Coconut source)
def vlen(v: Vector) -> float:  #47 (line in Coconut source)
    """
    vlen :: Vector -> Double
    """  #50 (line in Coconut source)
    return _coconut_tail_call_of(math.hypot)(v.x, v.y)  #51 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vlen)  #47 (line in Coconut source)


def vscale(c: float, v: Vector) -> Vector:  #54 (line in Coconut source)
    """
    vscale :: Double -> Vector -> Vector
    """  #57 (line in Coconut source)
    return Vector(v.x * c, v.y * c)  #58 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vscale)  #54 (line in Coconut source)


def pvadd(p: Point, v: Vector) -> Point:  #61 (line in Coconut source)
    """
    pvadd :: Point -> Vector -> Point
    """  #64 (line in Coconut source)
    return Point(p.x + v.x, p.y + v.y)  #65 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pvadd)  #61 (line in Coconut source)


def pvsub(p: Point, v: Vector) -> Point:  #68 (line in Coconut source)
    """
    pvsub :: Point -> Vector -> Point
    """  #71 (line in Coconut source)
    return Point(p.x - v.x, p.y - v.y)  #72 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pvsub)  #68 (line in Coconut source)


def psub(p: Point, q: Point) -> Vector:  #75 (line in Coconut source)
    """
    psub :: Point -> Point -> Vector
    -- the way from q to p
    """  #79 (line in Coconut source)
    return Vector(p.x - q.x, p.y - q.y)  #80 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(psub)  #75 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #83 (line in Coconut source)
class _coconut_union_Limit(_coconut.union_base, _coconut.typing.Generic[_coconut_typevar_A_0]):  #83 (line in Coconut source)
    """
    data Limit a = LMin | LValue a | LMax
    -- a value, or one of the ends of the axis that it's on
    """  #87 (line in Coconut source)
    __slots__ = ()  #83 (line in Coconut source)
    if TYPE_CHECKING:  #83 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_Limit[_coconut.typing.Any]], ...]]'  #83 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Limit[_coconut.typing.Any]]]'  #83 (line in Coconut source)
    else:  #83 (line in Coconut source)
        _coconut_union_variants = ('LMin', 'LValue', 'LMax')  #83 (line in Coconut source)
_coconut.class_named(_coconut_py_str('Limit'))(_coconut_union_Limit)  #83 (line in Coconut source)
class LMin(_coconut_union_Limit[_coconut_typevar_A_0], _coconut.collections.namedtuple("LMin", ()), _coconut.union_variant):  #88 (line in Coconut source)
    __slots__ = ()  #88 (line in Coconut source)
    _coconut_is_data = True  #88 (line in Coconut source)
    __match_args__ = ()  #88 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #88 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #88 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #88 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #88 (line in Coconut source)
    def __eq__(self, other):  #88 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #88 (line in Coconut source)
    def __hash__(self):  #88 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #88 (line in Coconut source)
    if not TYPE_CHECKING:  #88 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #88 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #88 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #88 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #88 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #88 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #88 (line in Coconut source)

if TYPE_CHECKING:  #89 (line in Coconut source)
    class _coconut_data_fields_LValue(_coconut.typing.Tuple['_coconut_typevar_A_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #89 (line in Coconut source)
        __match_args__ = ('value',)  #89 (line in Coconut source)
        def __new__(cls, value: '_coconut_typevar_A_0'):  #89 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #89 (line in Coconut source)
        @_coconut.property  #89 (line in Coconut source)
        def value(self) -> '_coconut_typevar_A_0':  #89 (line in Coconut source)
            raise _coconut.NotImplementedError()  #89 (line in Coconut source)
else:  #89 (line in Coconut source)
    class _coconut_data_fields_LValue(_coconut.typing.NamedTuple("LValue", [("value", '_coconut_typevar_A_0')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #89 (line in Coconut source)
        __slots__ = ()  #89 (line in Coconut source)
class LValue(_coconut_union_Limit[_coconut_typevar_A_0], _coconut_data_fields_LValue[_coconut_typevar_A_0], _coconut.union_variant):  #89 (line in Coconut source)
    __slots__ = ()  #89 (line in Coconut source)
    _coconut_is_data = True  #89 (line in Coconut source)
    __match_args__ = ('value',)  #89 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #89 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #89 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #89 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #89 (line in Coconut source)
    def __eq__(self, other):  #89 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #89 (line in Coconut source)
    def __hash__(self):  #89 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #89 (line in Coconut source)
    if not TYPE_CHECKING:  #89 (line in Coconut source)
        value: _coconut_typevar_A_0  #89 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #89 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #89 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #89 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #89 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #89 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (value,) = _coconut.data_field_getters(1)  #89 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #89 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('value',))  #89 (line in Coconut source)
class LMax(_coconut_union_Limit[_coconut_typevar_A_0], _coconut.collections.namedtuple("LMax", ()), _coconut.union_variant):  #90 (line in Coconut source)
    __slots__ = ()  #90 (line in Coconut source)
    _coconut_is_data = True  #90 (line in Coconut source)
    __match_args__ = ()  #90 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #90 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #90 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #90 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #90 (line in Coconut source)
    def __eq__(self, other):  #90 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #90 (line in Coconut source)
    def __hash__(self):  #90 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #90 (line in Coconut source)
    if not TYPE_CHECKING:  #90 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #90 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #90 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #90 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #90 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #90 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #90 (line in Coconut source)



if TYPE_CHECKING:  #83 (line in Coconut source)
    Limit = _coconut.typing.Union[LMin[_coconut_typevar_A_0], LValue[_coconut_typevar_A_0], LMax[_coconut_typevar_A_0]]  #83 (line in Coconut source)
else:  #83 (line in Coconut source)
    _coconut_union_Limit.__union_variants__ = (LMin, LValue, LMax)  #83 (line in Coconut source)
    _coconut_union_Limit.__union__ = _coconut_union_Limit  #83 (line in Coconut source)
    Limit = _coconut_union_Limit  #83 (line in Coconut source)

_coconut_typevar_X_0 = _coconut.typing.TypeVar("_coconut_typevar_X_0", infer_variance=True)  #93 (line in Coconut source)
_coconut_typevar_Y_0 = _coconut.typing.TypeVar("_coconut_typevar_Y_0", infer_variance=True)  #93 (line in Coconut source)
if TYPE_CHECKING:  #93 (line in Coconut source)
    PointMapFn = _coconut.TypeAliasType("PointMapFn", '_coconut.typing.Callable[[Limit[_coconut_typevar_X_0], Limit[_coconut_typevar_Y_0]], Point]', type_params=(_coconut_typevar_X_0, _coconut_typevar_Y_0,))  # type: _coconut.typing.TypeAlias  #93 (line in Coconut source)
else:  #93 (line in Coconut source)
    PointMapFn = _coconut_type_alias('PointMapFn', '_coconut.typing.Callable[[Limit[_coconut_typevar_X_0], Limit[_coconut_typevar_Y_0]], Point]', _coconut.globals(), None, None, (_coconut_typevar_X_0, _coconut_typevar_Y_0,))  #93 (line in Coconut source)



class Rect(_coconut.typing.NamedTuple("Rect", [("start", 'Point'), ("end", 'Point')])):  #96 (line in Coconut source)
    """
    data Rect = Rect Point Point
    -- from its top left corner to its bottom right one
    """  #100 (line in Coconut source)


    __slots__ = ()  #96 (line in Coconut source)
    _coconut_is_data = True  #96 (line in Coconut source)
    __match_args__ = ('start', 'end')  #96 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #96 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #96 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #96 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #96 (line in Coconut source)
    def __eq__(self, other):  #96 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #96 (line in Coconut source)
    def __hash__(self):  #96 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #96 (line in Coconut source)
    if not TYPE_CHECKING:  #96 (line in Coconut source)
        start: Point  #96 (line in Coconut source)
        end: Point  #96 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #96 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #96 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #96 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #96 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #96 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (start, end,) = _coconut.data_field_getters(2)  #96 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #96 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('start', 'end'))  #96 (line in Coconut source)

class _coconut_union_RectEdge(_coconut.union_base):  #103 (line in Coconut source)
    """
    data RectEdge = E_Top | E_Bottom | E_Left | E_Right
    """  #106 (line in Coconut source)
    __slots__ = ()  #103 (line in Coconut source)
    if TYPE_CHECKING:  #103 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[E_Top], _coconut.typing.Type[E_Bottom], _coconut.typing.Type[E_Left], _coconut.typing.Type[E_Right]], ...]]'  #103 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_RectEdge]]'  #103 (line in Coconut source)
    else:  #103 (line in Coconut source)
        _coconut_union_variants = ('E_Top', 'E_Bottom', 'E_Left', 'E_Right')  #103 (line in Coconut source)
_coconut.class_named(_coconut_py_str('RectEdge'))(_coconut_union_RectEdge)  #103 (line in Coconut source)
class E_Top(_coconut_union_RectEdge, _coconut.collections.namedtuple("E_Top", ()), _coconut.union_variant):  #107 (line in Coconut source)
    __slots__ = ()  #107 (line in Coconut source)
    _coconut_is_data = True  #107 (line in Coconut source)
    __match_args__ = ()  #107 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #107 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #107 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #107 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #107 (line in Coconut source)
    def __eq__(self, other):  #107 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #107 (line in Coconut source)
    def __hash__(self):  #107 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #107 (line in Coconut source)
    if not TYPE_CHECKING:  #107 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #107 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #107 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #107 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #107 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #107 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #107 (line in Coconut source)

class E_Bottom(_coconut_union_RectEdge, _coconut.collections.namedtuple("E_Bottom", ()), _coconut.union_variant):  #108 (line in Coconut source)
    __slots__ = ()  #108 (line in Coconut source)
    _coconut_is_data = True  #108 (line in Coconut source)
    __match_args__ = ()  #108 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #108 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #108 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #108 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #108 (line in Coconut source)
    def __eq__(self, other):  #108 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #108 (line in Coconut source)
    def __hash__(self):  #108 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #108 (line in Coconut source)
    if not TYPE_CHECKING:  #108 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #108 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #108 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #108 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #108 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #108 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #108 (line in Coconut source)

class E_Left(_coconut_union_RectEdge, _coconut.collections.namedtuple("E_Left", ()), _coconut.union_variant):  #109 (line in Coconut source)
    __slots__ = ()  #109 (line in Coconut source)
    _coconut_is_data = True  #109 (line in Coconut source)
    __match_args__ = ()  #109 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #109 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #109 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #109 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #109 (line in Coconut source)
    def __eq__(self, other):  #109 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #109 (line in Coconut source)
    def __hash__(self):  #109 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #109 (line in Coconut source)
    if not TYPE_CHECKING:  #109 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #109 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #109 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #109 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #109 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #109 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #109 (line in Coconut source)

class E_Right(_coconut_union_RectEdge, _coconut.collections.namedtuple("E_Right", ()), _coconut.union_variant):  #110 (line in Coconut source)
    __slots__ = ()  #110 (line in Coconut source)
    _coconut_is_data = True  #110 (line in Coconut source)
    __match_args__ = ()  #110 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #110 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #110 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #110 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #110 (line in Coconut source)
    def __eq__(self, other):  #110 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #110 (line in Coconut source)
    def __hash__(self):  #110 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #110 (line in Coconut source)
    if not TYPE_CHECKING:  #110 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #110 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #110 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #110 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #110 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #110 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #110 (line in Coconut source)



if TYPE_CHECKING:  #103 (line in Coconut source)
    RectEdge = E_Top | E_Bottom | E_Left | E_Right  #103 (line in Coconut source)
else:  #103 (line in Coconut source)
    _coconut_union_RectEdge.__union_variants__ = (E_Top, E_Bottom, E_Left, E_Right)  #103 (line in Coconut source)
    _coconut_union_RectEdge.__union__ = _coconut_union_RectEdge  #103 (line in Coconut source)
    RectEdge = _coconut_union_RectEdge  #103 (line in Coconut source)

def mkrect(left: Point, top: Point, right: Point, bottom: Point) -> Rect:  #113 (line in Coconut source)
    """
    mkrect :: Point -> Point -> Point -> Point -> Rect
    -- with a point on each of its sides
    """  #117 (line in Coconut source)
    return Rect(Point(left.x, top.y), Point(right.x, bottom.y))  #118 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkrect)  #113 (line in Coconut source)


def within(p: Point, r: Rect) -> bool:  #121 (line in Coconut source)
    """
    within :: Point -> Rect -> Bool
    """  #124 (line in Coconut source)
    return r.start.x <= p.x <= r.end.x and r.start.y <= p.y <= r.end.y  #125 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(within)  #121 (line in Coconut source)


if TYPE_CHECKING:  #128 (line in Coconut source)
    def intersectRect(a: Limit[Rect], b: Limit[Rect]) -> Limit[Rect]:  #128 (line in Coconut source)
        """
    intersectRect :: Limit Rect -> Limit Rect -> Limit Rect
    -- LMax is everything, and LMin is nothing
    """  #128 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #128 (line in Coconut source)
else:  #128 (line in Coconut source)
    @_coconut_match_params('0 a, b', {"a": 'Limit[Rect]', "b": 'Limit[Rect]', "return": 'Limit[Rect]'})  #128 (line in Coconut source)
    def intersectRect(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #128 (line in Coconut source)
        """
    intersectRect :: Limit Rect -> Limit Rect -> Limit Rect
    -- LMax is everything, and LMin is nothing
    """  #128 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #128 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #128 (line in Coconut source)

        if TYPE_CHECKING:  #128 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #128 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #128 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #128 (line in Coconut source)
        if not _coconut_match_check_0:  #134 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #134 (line in Coconut source)
            if TYPE_CHECKING:  #134 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_sentinel  #134 (line in Coconut source)
                b = _coconut_sentinel  #134 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("b" in _coconut_match_kwargs)):  #134 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #134 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("b")  #134 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, LMax):  #134 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is LMax and _coconut.len(_coconut_match_temp_0) == 0 else _coconut_match_data_fields(_coconut_match_temp_0, LMax, 'LMax', 0)  #134 (line in Coconut source)
                    _coconut_match_set_name_b = _coconut_match_temp_1  #134 (line in Coconut source)
                    if _coconut_match_temp_2 is not None:  #134 (line in Coconut source)
                        if not _coconut_match_kwargs:  #134 (line in Coconut source)
                            _coconut_match_check_0 = True  #134 (line in Coconut source)
            if _coconut_match_check_0:  #134 (line in Coconut source)
                b = _coconut_match_set_name_b  #134 (line in Coconut source)

                return b  #134 (line in Coconut source)

        if not _coconut_match_check_0:  #135 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #135 (line in Coconut source)
            if TYPE_CHECKING:  #135 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #135 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_sentinel  #135 (line in Coconut source)
                a = _coconut_sentinel  #135 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("a" not in _coconut_match_kwargs):  #135 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_match_args[0]  #135 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[1]  #135 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_3, LMax):  #135 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_temp_3 if _coconut_type(_coconut_match_temp_3) is LMax and _coconut.len(_coconut_match_temp_3) == 0 else _coconut_match_data_fields(_coconut_match_temp_3, LMax, 'LMax', 0)  #135 (line in Coconut source)
                    if _coconut_match_temp_4 is not None:  #135 (line in Coconut source)
                        if not _coconut_match_kwargs:  #135 (line in Coconut source)
                            _coconut_match_check_0 = True  #135 (line in Coconut source)
            if _coconut_match_check_0:  #135 (line in Coconut source)
                a = _coconut_match_set_name_a  #135 (line in Coconut source)

                return a  #135 (line in Coconut source)

        if not _coconut_match_check_0:  #136 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #136 (line in Coconut source)
            if TYPE_CHECKING:  #136 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #136 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_sentinel  #136 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_sentinel  #136 (line in Coconut source)
                a = _coconut_sentinel  #136 (line in Coconut source)
                b = _coconut_sentinel  #136 (line in Coconut source)
            if _coconut_match_args_len == 2:  #136 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0]  #136 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[1]  #136 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_5, LValue)) and (_coconut.isinstance(_coconut_match_temp_6, LValue)):  #136 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_temp_5 if _coconut_type(_coconut_match_temp_5) is LValue and _coconut.len(_coconut_match_temp_5) == 1 else _coconut_match_data_fields(_coconut_match_temp_5, LValue, 'LValue', 1)  #136 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_temp_6 if _coconut_type(_coconut_match_temp_6) is LValue and _coconut.len(_coconut_match_temp_6) == 1 else _coconut_match_data_fields(_coconut_match_temp_6, LValue, 'LValue', 1)  #136 (line in Coconut source)
                    if (_coconut_match_temp_7 is not None) and (_coconut_match_temp_8 is not None):  #136 (line in Coconut source)
                        _coconut_match_set_name_a = _coconut_match_temp_7[0]  #136 (line in Coconut source)
                        _coconut_match_set_name_b = _coconut_match_temp_8[0]  #136 (line in Coconut source)
                        if not _coconut_match_kwargs:  #136 (line in Coconut source)
                            _coconut_match_check_0 = True  #136 (line in Coconut source)
            if _coconut_match_check_0:  #136 (line in Coconut source)
                a = _coconut_match_set_name_a  #136 (line in Coconut source)
                b = _coconut_match_set_name_b  #136 (line in Coconut source)

                start = Point(max(a.start.x, b.start.x), max(a.start.y, b.start.y))  #137 (line in Coconut source)
                end = Point(min(a.end.x, b.end.x), min(a.end.y, b.end.y))  #138 (line in Coconut source)
                return LMin() if end.x < start.x or end.y < start.y else LValue(Rect(start, end))  #139 (line in Coconut source)

        if not _coconut_match_check_0:  #140 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #140 (line in Coconut source)
            if TYPE_CHECKING:  #140 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #140 (line in Coconut source)
            if _coconut_match_args_len == 2:  #140 (line in Coconut source)
                if not _coconut_match_kwargs:  #140 (line in Coconut source)
                    _coconut_match_check_0 = True  #140 (line in Coconut source)
            if _coconut_match_check_0:  #140 (line in Coconut source)

                return LMin()  #140 (line in Coconut source)


# Paths:



        if _coconut_match_check_0 is False:  #128 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def intersectRect:', _coconut_match_args, _coconut_match_kwargs)  #128 (line in Coconut source)




class _coconut_union_PathStep(_coconut.union_base):  #146 (line in Coconut source)
    """
    -- Haskell's constructors of Path, without the rest of the path
    """  #149 (line in Coconut source)
    __slots__ = ()  #146 (line in Coconut source)
    if TYPE_CHECKING:  #146 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[MoveTo], _coconut.typing.Type[LineTo], _coconut.typing.Type[Arc], _coconut.typing.Type[ArcNeg], _coconut.typing.Type[Close]], ...]]'  #146 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_PathStep]]'  #146 (line in Coconut source)
    else:  #146 (line in Coconut source)
        _coconut_union_variants = ('MoveTo', 'LineTo', 'Arc', 'ArcNeg', 'Close')  #146 (line in Coconut source)
_coconut.class_named(_coconut_py_str('PathStep'))(_coconut_union_PathStep)  #146 (line in Coconut source)
class MoveTo(_coconut_union_PathStep, _coconut.typing.NamedTuple("MoveTo", [("point", 'Point')]), _coconut.union_variant):  #150 (line in Coconut source)
    __slots__ = ()  #150 (line in Coconut source)
    _coconut_is_data = True  #150 (line in Coconut source)
    __match_args__ = ('point',)  #150 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #150 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #150 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #150 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #150 (line in Coconut source)
    def __eq__(self, other):  #150 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #150 (line in Coconut source)
    def __hash__(self):  #150 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #150 (line in Coconut source)
    if not TYPE_CHECKING:  #150 (line in Coconut source)
        point: Point  #150 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #150 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #150 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #150 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #150 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #150 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (point,) = _coconut.data_field_getters(1)  #150 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #150 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('point',))  #150 (line in Coconut source)
class LineTo(_coconut_union_PathStep, _coconut.typing.NamedTuple("LineTo", [("point", 'Point')]), _coconut.union_variant):  #151 (line in Coconut source)
    __slots__ = ()  #151 (line in Coconut source)
    _coconut_is_data = True  #151 (line in Coconut source)
    __match_args__ = ('point',)  #151 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #151 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #151 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #151 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #151 (line in Coconut source)
    def __eq__(self, other):  #151 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #151 (line in Coconut source)
    def __hash__(self):  #151 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #151 (line in Coconut source)
    if not TYPE_CHECKING:  #151 (line in Coconut source)
        point: Point  #151 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #151 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #151 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #151 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #151 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #151 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (point,) = _coconut.data_field_getters(1)  #151 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #151 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('point',))  #151 (line in Coconut source)
class Arc(_coconut_union_PathStep, _coconut.typing.NamedTuple("Arc", [("centre", 'Point'), ("radius", 'float'), ("start", 'float'), ("end", 'float')]), _coconut.union_variant):  #152 (line in Coconut source)
    __slots__ = ()  #152 (line in Coconut source)
    _coconut_is_data = True  #152 (line in Coconut source)
    __match_args__ = ('centre', 'radius', 'start', 'end')  #152 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #152 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #152 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #152 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #152 (line in Coconut source)
    def __eq__(self, other):  #152 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #152 (line in Coconut source)
    def __hash__(self):  #152 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #152 (line in Coconut source)
    if not TYPE_CHECKING:  #152 (line in Coconut source)
        centre: Point  #152 (line in Coconut source)
        radius: float  #152 (line in Coconut source)
        start: float  #152 (line in Coconut source)
        end: float  #152 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #152 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #152 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #152 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #152 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #152 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (centre, radius, start, end,) = _coconut.data_field_getters(4)  #152 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #152 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('centre', 'radius', 'start', 'end'))  #152 (line in Coconut source)
class ArcNeg(_coconut_union_PathStep, _coconut.typing.NamedTuple("ArcNeg", [("centre", 'Point'), ("radius", 'float'), ("start", 'float'), ("end", 'float')]), _coconut.union_variant):  #153 (line in Coconut source)
    __slots__ = ()  #153 (line in Coconut source)
    _coconut_is_data = True  #153 (line in Coconut source)
    __match_args__ = ('centre', 'radius', 'start', 'end')  #153 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #153 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #153 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #153 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #153 (line in Coconut source)
    def __eq__(self, other):  #153 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #153 (line in Coconut source)
    def __hash__(self):  #153 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #153 (line in Coconut source)
    if not TYPE_CHECKING:  #153 (line in Coconut source)
        centre: Point  #153 (line in Coconut source)
        radius: float  #153 (line in Coconut source)
        start: float  #153 (line in Coconut source)
        end: float  #153 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #153 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #153 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #153 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #153 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #153 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (centre, radius, start, end,) = _coconut.data_field_getters(4)  #153 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #153 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('centre', 'radius', 'start', 'end'))  #153 (line in Coconut source)
class Close(_coconut_union_PathStep, _coconut.collections.namedtuple("Close", ()), _coconut.union_variant):  #154 (line in Coconut source)
    __slots__ = ()  #154 (line in Coconut source)
    _coconut_is_data = True  #154 (line in Coconut source)
    __match_args__ = ()  #154 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #154 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #154 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #154 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #154 (line in Coconut source)
    def __eq__(self, other):  #154 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #154 (line in Coconut source)
    def __hash__(self):  #154 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #154 (line in Coconut source)
    if not TYPE_CHECKING:  #154 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #154 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #154 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #154 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #154 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #154 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #154 (line in Coconut source)



if TYPE_CHECKING:  #146 (line in Coconut source)
    PathStep = MoveTo | LineTo | Arc | ArcNeg | Close  #146 (line in Coconut source)
else:  #146 (line in Coconut source)
    _coconut_union_PathStep.__union_variants__ = (MoveTo, LineTo, Arc, ArcNeg, Close)  #146 (line in Coconut source)
    _coconut_union_PathStep.__union__ = _coconut_union_PathStep  #146 (line in Coconut source)
    PathStep = _coconut_union_PathStep  #146 (line in Coconut source)

class Path(_coconut.typing.NamedTuple("Path", [("steps", 'T.Tuple[PathStep, ...]')])):  #157 (line in Coconut source)
    """
    data Path = MoveTo Point Path | LineTo Point Path | Arc … | ArcNeg … | End | Close
    -- the steps of drawing something. Unlike in Haskell, there can be more
    --  after it's closed
    """  #162 (line in Coconut source)
    __slots__ = ()  #157 (line in Coconut source)
    _coconut_is_data = True  #157 (line in Coconut source)
    __match_args__ = ('steps',)  #157 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #157 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #157 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #157 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #157 (line in Coconut source)
    def __eq__(self, other):  #157 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #157 (line in Coconut source)
    def __hash__(self):  #157 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #157 (line in Coconut source)
    if not TYPE_CHECKING:  #157 (line in Coconut source)
        steps: T.Tuple[PathStep, ...]  #157 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #157 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #157 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #157 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #157 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #157 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (steps,) = _coconut.data_field_getters(1)  #157 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #157 (line in Coconut source)

    def __mappend__(self, other: Path) -> Path:  #163 (line in Coconut source)
        return Path(self.steps + other.steps)  #163 (line in Coconut source)


    def __mconcat__(self, others: _coconut.typing.Iterable[Path]) -> Path:  #165 (line in Coconut source)
        return Path(tuple(flatten((p.steps for p in (self, *others)))))  #165 (line in Coconut source)


    @staticmethod  #167 (line in Coconut source)
    def __mempty__() -> Path:  #168 (line in Coconut source)
        return Path(())  #168 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('steps',))  #168 (line in Coconut source)

def moveTo(p: Point) -> Path:  #171 (line in Coconut source)
    """
    moveTo :: Point -> Path
    """  #174 (line in Coconut source)
    return Path((MoveTo(p),))  #175 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(moveTo)  #171 (line in Coconut source)


@_coconut_tco  #178 (line in Coconut source)
def moveTo_(x: float, y: float) -> Path:  #178 (line in Coconut source)
    """
    moveTo' :: Double -> Double -> Path
    """  #181 (line in Coconut source)
    return _coconut_tail_call_of(moveTo)(Point(x, y))  #182 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(moveTo_)  #178 (line in Coconut source)


def lineTo(p: Point) -> Path:  #185 (line in Coconut source)
    """
    lineTo :: Point -> Path
    """  #188 (line in Coconut source)
    return Path((LineTo(p),))  #189 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lineTo)  #185 (line in Coconut source)


@_coconut_tco  #192 (line in Coconut source)
def lineTo_(x: float, y: float) -> Path:  #192 (line in Coconut source)
    """
    lineTo' :: Double -> Double -> Path
    """  #195 (line in Coconut source)
    return _coconut_tail_call_of(lineTo)(Point(x, y))  #196 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lineTo_)  #192 (line in Coconut source)


def arc(centre: Point, radius: float, start: float, end: float) -> Path:  #199 (line in Coconut source)
    """
    arc :: Point -> Double -> Double -> Double -> Path
    -- from one angle to another, in radians and clockwise (as y goes down),
    --  after a line to its start if the path has already begun
    """  #204 (line in Coconut source)
    return Path((Arc(centre, radius, start, end),))  #205 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(arc)  #199 (line in Coconut source)


@_coconut_tco  #208 (line in Coconut source)
def arc_(x: float, y: float, radius: float, start: float, end: float) -> Path:  #208 (line in Coconut source)
    """
    arc' :: Double -> Double -> Double -> Double -> Double -> Path
    """  #211 (line in Coconut source)
    return _coconut_tail_call_of(arc)(Point(x, y), radius, start, end)  #212 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(arc_)  #208 (line in Coconut source)


def arcNeg(centre: Point, radius: float, start: float, end: float) -> Path:  #215 (line in Coconut source)
    """
    arcNeg :: Point -> Double -> Double -> Double -> Path
    -- an arc that goes the other way
    """  #219 (line in Coconut source)
    return Path((ArcNeg(centre, radius, start, end),))  #220 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(arcNeg)  #215 (line in Coconut source)


@_coconut_tco  #223 (line in Coconut source)
def arcNeg_(x: float, y: float, radius: float, start: float, end: float) -> Path:  #223 (line in Coconut source)
    """
    arcNeg' :: Double -> Double -> Double -> Double -> Double -> Path
    """  #226 (line in Coconut source)
    return _coconut_tail_call_of(arcNeg)(Point(x, y), radius, start, end)  #227 (line in Coconut source)


#: close :: Path
#: -- a line back to where the path started
if not TYPE_CHECKING: _coconut_lazy_annotate_def(arcNeg_)  #223 (line in Coconut source)


close: Path = Path((Close(),))  #232 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #232 (line in Coconut source)


def polyline(points: _coconut.typing.Iterable[Point]) -> Path:  #235 (line in Coconut source)
    """
    -- lines from each point to the next
    """  #238 (line in Coconut source)
    return Path(tuple((MoveTo(p) if i == 0 else LineTo(p) for i, p in enumerate(points))))  #239 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(polyline)  #235 (line in Coconut source)


@_coconut_tco  #242 (line in Coconut source)
def rectPath(r: Rect) -> Path:  #242 (line in Coconut source)
    """
    rectPath :: Rect -> Path
    """  #245 (line in Coconut source)
    return _coconut_tail_call_of(polyline([r.start, Point(r.start.x, r.end.y), r.end, Point(r.end.x, r.start.y)]).__mappend__)(close)  #246 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rectPath)  #242 (line in Coconut source)


@_coconut_tco  #249 (line in Coconut source)
def foldPath(  #249 (line in Coconut source)
    move_to: _coconut.typing.Callable[[Point], T.Any],  #250 (line in Coconut source)
    line_to: _coconut.typing.Callable[[Point], T.Any],  #251 (line in Coconut source)
    arc_to: _coconut.typing.Callable[[Point, float, float, float], T.Any],  #252 (line in Coconut source)
    arc_neg_to: _coconut.typing.Callable[[Point, float, float, float], T.Any],  #253 (line in Coconut source)
    closed: T.Any,  #254 (line in Coconut source)
    path: Path,  #255 (line in Coconut source)
    ) -> T.Any:  #256 (line in Coconut source)
    """
    foldPath :: Monoid m => (Point -> m) -> (Point -> m) -> (Point -> Double -> Double -> Double -> m) -> (Point -> Double -> Double -> Double -> m) -> m -> Path -> m
    """  #259 (line in Coconut source)

    if TYPE_CHECKING:  #261 (line in Coconut source)
        @_coconut_tco  #261 (line in Coconut source)
        def folded(step: PathStep) -> T.Any:  #261 (line in Coconut source)

            return _coconut.typing.cast(_coconut.typing.Any, ...)  #261 (line in Coconut source)
        def _coconut_case_def_exhaustiveness_check_0_0(step: PathStep) -> None:  #261 (line in Coconut source)
            if _coconut.isinstance(step, MoveTo) or _coconut.isinstance(step, LineTo) or _coconut.isinstance(step, Arc) or _coconut.isinstance(step, ArcNeg) or _coconut.isinstance(step, Close):  #261 (line in Coconut source)
                pass  #261 (line in Coconut source)
            else:  #261 (line in Coconut source)
                _coconut.match_must_be_total(step)  #261 (line in Coconut source)

    else:  #261 (line in Coconut source)
        @_coconut_tco  #261 (line in Coconut source)
        @_coconut_match_params('1 step', {"step": 'PathStep', "return": 'T.Any'}, closure={"PathStep": lambda: PathStep, "T": lambda: T})  #262 (line in Coconut source)
        def folded(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #261 (line in Coconut source)

            _coconut_match_check_1 = False  # type: _coconut.bool  #261 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #261 (line in Coconut source)

            if TYPE_CHECKING:  #261 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #261 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #261 (line in Coconut source)
            if not _coconut_match_check_1:  #263 (line in Coconut source)
                if TYPE_CHECKING:  #263 (line in Coconut source)
                    _coconut_match_set_name_p = _coconut_sentinel  #263 (line in Coconut source)
                    p = _coconut_sentinel  #263 (line in Coconut source)
                if _coconut_match_args_len == 1:  #263 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_args[0]  #263 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_9, MoveTo):  #263 (line in Coconut source)
                        _coconut_match_temp_10 = _coconut_match_temp_9 if _coconut_type(_coconut_match_temp_9) is MoveTo and _coconut.len(_coconut_match_temp_9) == 1 else _coconut_match_data_fields(_coconut_match_temp_9, MoveTo, 'MoveTo', 1)  #263 (line in Coconut source)
                        if _coconut_match_temp_10 is not None:  #263 (line in Coconut source)
                            _coconut_match_set_name_p = _coconut_match_temp_10[0]  #263 (line in Coconut source)
                            if not _coconut_match_kwargs:  #263 (line in Coconut source)
                                _coconut_match_check_1 = True  #263 (line in Coconut source)
                if _coconut_match_check_1:  #263 (line in Coconut source)
                    p = _coconut_match_set_name_p  #263 (line in Coconut source)

                    return _coconut_tail_call_of(move_to)(p)  #263 (line in Coconut source)

            if not _coconut_match_check_1:  #264 (line in Coconut source)
                if TYPE_CHECKING:  #264 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #264 (line in Coconut source)
                    _coconut_match_set_name_p = _coconut_sentinel  #264 (line in Coconut source)
                    p = _coconut_sentinel  #264 (line in Coconut source)
                if _coconut_match_args_len == 1:  #264 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_args[0]  #264 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_11, LineTo):  #264 (line in Coconut source)
                        _coconut_match_temp_12 = _coconut_match_temp_11 if _coconut_type(_coconut_match_temp_11) is LineTo and _coconut.len(_coconut_match_temp_11) == 1 else _coconut_match_data_fields(_coconut_match_temp_11, LineTo, 'LineTo', 1)  #264 (line in Coconut source)
                        if _coconut_match_temp_12 is not None:  #264 (line in Coconut source)
                            _coconut_match_set_name_p = _coconut_match_temp_12[0]  #264 (line in Coconut source)
                            if not _coconut_match_kwargs:  #264 (line in Coconut source)
                                _coconut_match_check_1 = True  #264 (line in Coconut source)
                if _coconut_match_check_1:  #264 (line in Coconut source)
                    p = _coconut_match_set_name_p  #264 (line in Coconut source)

                    return _coconut_tail_call_of(line_to)(p)  #264 (line in Coconut source)

            if not _coconut_match_check_1:  #265 (line in Coconut source)
                if TYPE_CHECKING:  #265 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #265 (line in Coconut source)
                    _coconut_match_set_name_c = _coconut_sentinel  #265 (line in Coconut source)
                    _coconut_match_set_name_r = _coconut_sentinel  #265 (line in Coconut source)
                    _coconut_match_set_name_start = _coconut_sentinel  #265 (line in Coconut source)
                    _coconut_match_set_name_end = _coconut_sentinel  #265 (line in Coconut source)
                    c = _coconut_sentinel  #265 (line in Coconut source)
                    r = _coconut_sentinel  #265 (line in Coconut source)
                    start = _coconut_sentinel  #265 (line in Coconut source)
                    end = _coconut_sentinel  #265 (line in Coconut source)
                if _coconut_match_args_len == 1:  #265 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_args[0]  #265 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_13, Arc):  #265 (line in Coconut source)
                        _coconut_match_temp_14 = _coconut_match_temp_13 if _coconut_type(_coconut_match_temp_13) is Arc and _coconut.len(_coconut_match_temp_13) == 4 else _coconut_match_data_fields(_coconut_match_temp_13, Arc, 'Arc', 4)  #265 (line in Coconut source)
                        if _coconut_match_temp_14 is not None:  #265 (line in Coconut source)
                            _coconut_match_set_name_c = _coconut_match_temp_14[0]  #265 (line in Coconut source)
                            _coconut_match_set_name_r = _coconut_match_temp_14[1]  #265 (line in Coconut source)
                            _coconut_match_set_name_start = _coconut_match_temp_14[2]  #265 (line in Coconut source)
                            _coconut_match_set_name_end = _coconut_match_temp_14[3]  #265 (line in Coconut source)
                            if not _coconut_match_kwargs:  #265 (line in Coconut source)
                                _coconut_match_check_1 = True  #265 (line in Coconut source)
                if _coconut_match_check_1:  #265 (line in Coconut source)
                    c = _coconut_match_set_name_c  #265 (line in Coconut source)
                    r = _coconut_match_set_name_r  #265 (line in Coconut source)
                    start = _coconut_match_set_name_start  #265 (line in Coconut source)
                    end = _coconut_match_set_name_end  #265 (line in Coconut source)

                    return _coconut_tail_call_of(arc_to)(c, r, start, end)  #265 (line in Coconut source)

            if not _coconut_match_check_1:  #266 (line in Coconut source)
                if TYPE_CHECKING:  #266 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #266 (line in Coconut source)
                    _coconut_match_set_name_c = _coconut_sentinel  #266 (line in Coconut source)
                    _coconut_match_set_name_r = _coconut_sentinel  #266 (line in Coconut source)
                    _coconut_match_set_name_start = _coconut_sentinel  #266 (line in Coconut source)
                    _coconut_match_set_name_end = _coconut_sentinel  #266 (line in Coconut source)
                    c = _coconut_sentinel  #266 (line in Coconut source)
                    r = _coconut_sentinel  #266 (line in Coconut source)
                    start = _coconut_sentinel  #266 (line in Coconut source)
                    end = _coconut_sentinel  #266 (line in Coconut source)
                if _coconut_match_args_len == 1:  #266 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_args[0]  #266 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_15, ArcNeg):  #266 (line in Coconut source)
                        _coconut_match_temp_16 = _coconut_match_temp_15 if _coconut_type(_coconut_match_temp_15) is ArcNeg and _coconut.len(_coconut_match_temp_15) == 4 else _coconut_match_data_fields(_coconut_match_temp_15, ArcNeg, 'ArcNeg', 4)  #266 (line in Coconut source)
                        if _coconut_match_temp_16 is not None:  #266 (line in Coconut source)
                            _coconut_match_set_name_c = _coconut_match_temp_16[0]  #266 (line in Coconut source)
                            _coconut_match_set_name_r = _coconut_match_temp_16[1]  #266 (line in Coconut source)
                            _coconut_match_set_name_start = _coconut_match_temp_16[2]  #266 (line in Coconut source)
                            _coconut_match_set_name_end = _coconut_match_temp_16[3]  #266 (line in Coconut source)
                            if not _coconut_match_kwargs:  #266 (line in Coconut source)
                                _coconut_match_check_1 = True  #266 (line in Coconut source)
                if _coconut_match_check_1:  #266 (line in Coconut source)
                    c = _coconut_match_set_name_c  #266 (line in Coconut source)
                    r = _coconut_match_set_name_r  #266 (line in Coconut source)
                    start = _coconut_match_set_name_start  #266 (line in Coconut source)
                    end = _coconut_match_set_name_end  #266 (line in Coconut source)

                    return _coconut_tail_call_of(arc_neg_to)(c, r, start, end)  #266 (line in Coconut source)

            if not _coconut_match_check_1:  #267 (line in Coconut source)
                if TYPE_CHECKING:  #267 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #267 (line in Coconut source)
                if _coconut_match_args_len == 1:  #267 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_args[0]  #267 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_17, Close):  #267 (line in Coconut source)
                        _coconut_match_temp_18 = _coconut_match_temp_17 if _coconut_type(_coconut_match_temp_17) is Close and _coconut.len(_coconut_match_temp_17) == 0 else _coconut_match_data_fields(_coconut_match_temp_17, Close, 'Close', 0)  #267 (line in Coconut source)
                        if _coconut_match_temp_18 is not None:  #267 (line in Coconut source)
                            if not _coconut_match_kwargs:  #267 (line in Coconut source)
                                _coconut_match_check_1 = True  #267 (line in Coconut source)
                if _coconut_match_check_1:  #267 (line in Coconut source)

                    return closed  #267 (line in Coconut source)


            if _coconut_match_check_1 is False:  #261 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def folded:', _coconut_match_args, _coconut_match_kwargs)  #261 (line in Coconut source)




    return _coconut_tail_call_of(mconcat)((folded(step) for step in path.steps))  #269 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldPath)  #249 (line in Coconut source)


def _on_circle(centre: Point, radius: float, angle: float) -> Point:  #272 (line in Coconut source)
    return Point(centre.x + radius * math.cos(angle), centre.y + radius * math.sin(angle))  #273 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_on_circle)  #272 (line in Coconut source)


def makeLinesExplicit(path: Path) -> Path:  #276 (line in Coconut source)
    """
    makeLinesExplicit :: Path -> Path
    -- with the lines to where arcs start
    """  #280 (line in Coconut source)

    if TYPE_CHECKING:  #282 (line in Coconut source)
        def explicit(i: int, step: PathStep) -> _coconut.typing.Sequence[PathStep]:  #282 (line in Coconut source)

            return _coconut.typing.cast(_coconut.typing.Any, ...)  #282 (line in Coconut source)
    else:  #282 (line in Coconut source)
        @_coconut_match_params('0 i, step', {"i": 'int', "step": 'PathStep', "return": '_coconut.typing.Sequence[PathStep]'}, closure={"int": lambda: int, "PathStep": lambda: PathStep, "_coconut": lambda: _coconut})  #282 (line in Coconut source)
        def explicit(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #282 (line in Coconut source)

            _coconut_match_check_2 = False  # type: _coconut.bool  #282 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #282 (line in Coconut source)

            if TYPE_CHECKING:  #282 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #282 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #282 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #282 (line in Coconut source)
            if not _coconut_match_check_2:  #284 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #284 (line in Coconut source)
                if TYPE_CHECKING:  #284 (line in Coconut source)
                    _coconut_match_set_name_i = _coconut_sentinel  #284 (line in Coconut source)
                    _coconut_match_set_name_step = _coconut_sentinel  #284 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_sentinel  #284 (line in Coconut source)
                    _coconut_match_set_name_c = _coconut_sentinel  #284 (line in Coconut source)
                    _coconut_match_set_name_r = _coconut_sentinel  #284 (line in Coconut source)
                    _coconut_match_set_name_start = _coconut_sentinel  #284 (line in Coconut source)
                    i = _coconut_sentinel  #284 (line in Coconut source)
                    step = _coconut_sentinel  #284 (line in Coconut source)
                    c = _coconut_sentinel  #284 (line in Coconut source)
                    r = _coconut_sentinel  #284 (line in Coconut source)
                    start = _coconut_sentinel  #284 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("i" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("step" in _coconut_match_kwargs)):  #284 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("i")  #284 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("step")  #284 (line in Coconut source)
                    _coconut_match_set_name_i = _coconut_match_temp_20  #284 (line in Coconut source)
                    _coconut_match_set_name_step = _coconut_match_temp_19  #284 (line in Coconut source)
                    if not _coconut_match_kwargs:  #284 (line in Coconut source)
                        _coconut_match_check_2 = True  #284 (line in Coconut source)
                if _coconut_match_check_2:  #284 (line in Coconut source)
                    _coconut_match_check_2 = False  #284 (line in Coconut source)
                    if not _coconut_match_check_2:  #284 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_19, Arc):  #284 (line in Coconut source)
                            _coconut_match_temp_21 = _coconut_match_temp_19 if _coconut_type(_coconut_match_temp_19) is Arc and _coconut.len(_coconut_match_temp_19) == 4 else _coconut_match_data_fields(_coconut_match_temp_19, Arc, 'Arc', 4)  #284 (line in Coconut source)
                            if _coconut_match_temp_21 is not None:  #284 (line in Coconut source)
                                _coconut_match_set_name_c = _coconut_match_temp_21[0]  #284 (line in Coconut source)
                                _coconut_match_set_name_r = _coconut_match_temp_21[1]  #284 (line in Coconut source)
                                _coconut_match_set_name_start = _coconut_match_temp_21[2]  #284 (line in Coconut source)
                                _coconut_match_check_2 = True  #284 (line in Coconut source)
                        if _coconut_match_check_2:  #284 (line in Coconut source)
                            c = _coconut_match_set_name_c  #284 (line in Coconut source)
                            r = _coconut_match_set_name_r  #284 (line in Coconut source)
                            start = _coconut_match_set_name_start  #284 (line in Coconut source)

                    if not _coconut_match_check_2:  #284 (line in Coconut source)
                        _coconut_match_temp_22 = _coconut_match_temp_19  #284 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_22, ArcNeg):  #284 (line in Coconut source)
                            _coconut_match_temp_23 = _coconut_match_temp_22 if _coconut_type(_coconut_match_temp_22) is ArcNeg and _coconut.len(_coconut_match_temp_22) == 4 else _coconut_match_data_fields(_coconut_match_temp_22, ArcNeg, 'ArcNeg', 4)  #284 (line in Coconut source)
                            if _coconut_match_temp_23 is not None:  #284 (line in Coconut source)
                                _coconut_match_set_name_c = _coconut_match_temp_23[0]  #284 (line in Coconut source)
                                _coconut_match_set_name_r = _coconut_match_temp_23[1]  #284 (line in Coconut source)
                                _coconut_match_set_name_start = _coconut_match_temp_23[2]  #284 (line in Coconut source)
                                _coconut_match_check_2 = True  #284 (line in Coconut source)
                        if _coconut_match_check_2:  #284 (line in Coconut source)
                            c = _coconut_match_set_name_c  #284 (line in Coconut source)
                            r = _coconut_match_set_name_r  #284 (line in Coconut source)
                            start = _coconut_match_set_name_start  #284 (line in Coconut source)


                if _coconut_match_check_2:  #284 (line in Coconut source)
                    i = _coconut_match_set_name_i  #284 (line in Coconut source)
                    step = _coconut_match_set_name_step  #284 (line in Coconut source)
                    if i > 0:  #285 (line in Coconut source)

                        return [LineTo(_on_circle(c, r, start)), step]  #286 (line in Coconut source)
                    else:  #285 (line in Coconut source)
                        _coconut_match_check_2 = False  #284 (line in Coconut source)

            if not _coconut_match_check_2:  #287 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #287 (line in Coconut source)
                if TYPE_CHECKING:  #287 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #287 (line in Coconut source)
                    _coconut_match_set_name_step = _coconut_sentinel  #287 (line in Coconut source)
                    step = _coconut_sentinel  #287 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("step" in _coconut_match_kwargs)):  #287 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("step")  #287 (line in Coconut source)
                    _coconut_match_set_name_step = _coconut_match_temp_24  #287 (line in Coconut source)
                    if not _coconut_match_kwargs:  #287 (line in Coconut source)
                        _coconut_match_check_2 = True  #287 (line in Coconut source)
                if _coconut_match_check_2:  #287 (line in Coconut source)
                    step = _coconut_match_set_name_step  #287 (line in Coconut source)

                    return [step,]  #287 (line in Coconut source)


            if _coconut_match_check_2 is False:  #282 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def explicit:', _coconut_match_args, _coconut_match_kwargs)  #282 (line in Coconut source)




    return Path(tuple(flatten((explicit(i, step) for i, step in enumerate(path.steps)))))  #289 (line in Coconut source)


# Transformations:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(makeLinesExplicit)  #276 (line in Coconut source)


if TYPE_CHECKING:  #295 (line in Coconut source)
    class _coconut_data_fields_Matrix(_coconut.data_ops, _coconut.typing.NamedTuple("Matrix", [("xx", 'float'), ("yx", 'float'), ("xy", 'float'), ("yy", 'float'), ("x0", 'float'), ("y0", 'float')])):  #295 (line in Coconut source)
        pass  #295 (line in Coconut source)
else:  #295 (line in Coconut source)
    _coconut_data_fields_Matrix = _coconut.typing.NamedTuple("Matrix", [("xx", 'float'), ("yx", 'float'), ("xy", 'float'), ("yy", 'float'), ("x0", 'float'), ("y0", 'float')])  #295 (line in Coconut source)
class Matrix(_coconut_data_fields_Matrix):  #295 (line in Coconut source)
    """
    data Matrix = Matrix {xx, yx, xy, yy, x0, y0 :: Double}
    -- where a * b does a first
    """  #299 (line in Coconut source)

    __slots__ = ()  #295 (line in Coconut source)
    _coconut_is_data = True  #295 (line in Coconut source)
    __match_args__ = ('xx', 'yx', 'xy', 'yy', 'x0', 'y0')  #295 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #295 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #295 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #295 (line in Coconut source)
    def __eq__(self, other):  #295 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #295 (line in Coconut source)
    def __hash__(self):  #295 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #295 (line in Coconut source)
    if not TYPE_CHECKING:  #295 (line in Coconut source)
        xx: float  #295 (line in Coconut source)
        yx: float  #295 (line in Coconut source)
        xy: float  #295 (line in Coconut source)
        yy: float  #295 (line in Coconut source)
        x0: float  #295 (line in Coconut source)
        y0: float  #295 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #295 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #295 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #295 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #295 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #295 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (xx, yx, xy, yy, x0, y0,) = _coconut.data_field_getters(6)  #295 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #295 (line in Coconut source)

    def __mul__(self, other: Matrix) -> Matrix:  #301 (line in Coconut source)
        return Matrix(  #302 (line in Coconut source)
            self.xx * other.xx + self.yx * other.xy,  #303 (line in Coconut source)
            self.xx * other.yx + self.yx * other.yy,  #304 (line in Coconut source)
            self.xy * other.xx + self.yy * other.xy,  #305 (line in Coconut source)
            self.xy * other.yx + self.yy * other.yy,  #306 (line in Coconut source)
            self.x0 * other.xx + self.y0 * other.xy + other.x0,  #307 (line in Coconut source)
            self.x0 * other.yx + self.y0 * other.yy + other.y0)  #308 (line in Coconut source)


#: identity :: Matrix

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('xx', 'yx', 'xy', 'yy', 'x0', 'y0'))  #302 (line in Coconut source)

identity: Matrix = Matrix(1, 0, 0, 1, 0, 0)  #313 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #313 (line in Coconut source)


def translate(v: Vector, m: Matrix=identity) -> Matrix:  #316 (line in Coconut source)
    """
    translate :: Vector -> Matrix -> Matrix
    -- m, and then moving by v
    """  #320 (line in Coconut source)
    return m * Matrix(1, 0, 0, 1, v.x, v.y)  #321 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(translate)  #316 (line in Coconut source)


def scale(v: Vector, m: Matrix=identity) -> Matrix:  #324 (line in Coconut source)
    """
    scale :: Vector -> Matrix -> Matrix
    """  #327 (line in Coconut source)
    return m * Matrix(v.x, 0, 0, v.y, 0, 0)  #328 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scale)  #324 (line in Coconut source)


def rotate(angle: float, m: Matrix=identity) -> Matrix:  #331 (line in Coconut source)
    """
    rotate :: Double -> Matrix -> Matrix
    -- by an angle in radians, clockwise
    """  #335 (line in Coconut source)
    s, c = math.sin(angle), math.cos(angle)  #336 (line in Coconut source)
    return m * Matrix(c, s, -s, c, 0, 0)  #337 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rotate)  #331 (line in Coconut source)


def scalarMultiply(k: float, m: Matrix) -> Matrix:  #340 (line in Coconut source)
    """
    scalarMultiply :: Double -> Matrix -> Matrix
    """  #343 (line in Coconut source)
    return Matrix(*map((_coconut_complex_partial(_coconut.operator.mul, {1: k}, 2, ())), tuple(m)))  #344 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scalarMultiply)  #340 (line in Coconut source)


def adjoint(m: Matrix) -> Matrix:  #347 (line in Coconut source)
    """
    adjoint :: Matrix -> Matrix
    """  #350 (line in Coconut source)
    return Matrix(m.yy, -m.yx, -m.xy, m.xx, m.xy * m.y0 - m.yy * m.x0, m.yx * m.x0 - m.xx * m.y0)  #351 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(adjoint)  #347 (line in Coconut source)


@_coconut_tco  #354 (line in Coconut source)
def invert(m: Matrix) -> Matrix:  #354 (line in Coconut source)
    """
    invert :: Matrix -> Matrix
    """  #357 (line in Coconut source)
    return _coconut_tail_call_of(scalarMultiply)(1 / (m.xx * m.yy - m.yx * m.xy), adjoint(m))  #358 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(invert)  #354 (line in Coconut source)


def transformP(m: Matrix, p: Point) -> Point:  #361 (line in Coconut source)
    """
    transformP :: Matrix -> Point -> Point
    """  #364 (line in Coconut source)
    return Point(m.xx * p.x + m.xy * p.y + m.x0, m.yx * p.x + m.yy * p.y + m.y0)  #365 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(transformP)  #361 (line in Coconut source)


@_coconut_tco  #368 (line in Coconut source)
def rotateP(angle: float, p: Point) -> Point:  #368 (line in Coconut source)
    """
    rotateP :: Double -> Point -> Point
    """  #371 (line in Coconut source)
    return _coconut_tail_call_of(transformP)(rotate(angle), p)  #372 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rotateP)  #368 (line in Coconut source)


@_coconut_tco  #375 (line in Coconut source)
def scaleP(v: Vector, p: Point) -> Point:  #375 (line in Coconut source)
    """
    scaleP :: Vector -> Point -> Point
    """  #378 (line in Coconut source)
    return _coconut_tail_call_of(transformP)(scale(v), p)  #379 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scaleP)  #375 (line in Coconut source)


@_coconut_tco  #382 (line in Coconut source)
def translateP(v: Vector, p: Point) -> Point:  #382 (line in Coconut source)
    """
    translateP :: Vector -> Point -> Point
    """  #385 (line in Coconut source)
    return _coconut_tail_call_of(pvadd)(p, v)  #386 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(translateP)  #382 (line in Coconut source)


__all__ = [  #389 (line in Coconut source)
    "Point",  #390 (line in Coconut source)
    "Vector",  #391 (line in Coconut source)
    "Range",  #392 (line in Coconut source)
    "RectSize",  #393 (line in Coconut source)
    "pointToVec",  #394 (line in Coconut source)
    "vangle",  #395 (line in Coconut source)
    "vlen",  #396 (line in Coconut source)
    "vscale",  #397 (line in Coconut source)
    "pvadd",  #398 (line in Coconut source)
    "pvsub",  #399 (line in Coconut source)
    "psub",  #400 (line in Coconut source)
    "Limit",  #401 (line in Coconut source)
    "LMin",  #402 (line in Coconut source)
    "LValue",  #403 (line in Coconut source)
    "LMax",  #404 (line in Coconut source)
    "PointMapFn",  #405 (line in Coconut source)
    "Rect",  #406 (line in Coconut source)
    "RectEdge",  #407 (line in Coconut source)
    "E_Top",  #408 (line in Coconut source)
    "E_Bottom",  #409 (line in Coconut source)
    "E_Left",  #410 (line in Coconut source)
    "E_Right",  #411 (line in Coconut source)
    "mkrect",  #412 (line in Coconut source)
    "within",  #413 (line in Coconut source)
    "intersectRect",  #414 (line in Coconut source)
    "PathStep",  #415 (line in Coconut source)
    "MoveTo",  #416 (line in Coconut source)
    "LineTo",  #417 (line in Coconut source)
    "Arc",  #418 (line in Coconut source)
    "ArcNeg",  #419 (line in Coconut source)
    "Close",  #420 (line in Coconut source)
    "Path",  #421 (line in Coconut source)
    "moveTo",  #422 (line in Coconut source)
    "moveTo_",  #423 (line in Coconut source)
    "lineTo",  #424 (line in Coconut source)
    "lineTo_",  #425 (line in Coconut source)
    "arc",  #426 (line in Coconut source)
    "arc_",  #427 (line in Coconut source)
    "arcNeg",  #428 (line in Coconut source)
    "arcNeg_",  #429 (line in Coconut source)
    "close",  #430 (line in Coconut source)
    "polyline",  #431 (line in Coconut source)
    "rectPath",  #432 (line in Coconut source)
    "foldPath",  #433 (line in Coconut source)
    "makeLinesExplicit",  #434 (line in Coconut source)
    "Matrix",  #435 (line in Coconut source)
    "identity",  #436 (line in Coconut source)
    "translate",  #437 (line in Coconut source)
    "scale",  #438 (line in Coconut source)
    "rotate",  #439 (line in Coconut source)
    "scalarMultiply",  #440 (line in Coconut source)
    "adjoint",  #441 (line in Coconut source)
    "invert",  #442 (line in Coconut source)
    "transformP",  #443 (line in Coconut source)
    "rotateP",  #444 (line in Coconut source)
    "scaleP",  #445 (line in Coconut source)
    "translateP"]  #446 (line in Coconut source)
