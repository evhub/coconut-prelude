#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x691d04f6

# Compiled with Coconut version 3.4.0-post_dev34
# This file was compiled from ../../../prelude-source/Diagrams/TwoD/Polygons.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Diagrams.TwoD.Polygons (the diagrams-lib package): polygons, from their
angles and the lengths of their sides, or from where their vertices are around
the middle, and stars, which join up the vertices of a polygon.

    polygon(PolygonOpts(PolySides([20 @@ deg, 90 @@ deg, 40 @@ deg], [1, 3, 2, 1])))
    star(StarSkip(2), trailVertices(regPoly(5, 1))) |> stroke
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev34', '39', True)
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



if TYPE_CHECKING:  #10 (line in Coconut source)
    import typing as T  #10 (line in Coconut source)
else:  #10 (line in Coconut source)
    try:  #10 (line in Coconut source)
        T = _coconut.typing  #10 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #10 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #10 (line in Coconut source)

import math as _math  #12 (line in Coconut source)

from prelude.Control.Lens.Lens import lens  #14 (line in Coconut source)
from prelude.Diagrams.Angle import Angle  #15 (line in Coconut source)
from prelude.Diagrams.Angle import fullTurn  #15 (line in Coconut source)
from prelude.Diagrams.Core.Points import origin  #16 (line in Coconut source)
from prelude.Diagrams.Core.Transform import Transformation  #17 (line in Coconut source)
from prelude.Diagrams.Core.Transform import Vector  #17 (line in Coconut source)
from prelude.Diagrams.Core.Transform import identity  #17 (line in Coconut source)
from prelude.Diagrams.Core.Types import QDiagram  #18 (line in Coconut source)
from prelude.Diagrams.Located import Located  #19 (line in Coconut source)
from prelude.Diagrams.Located import at  #19 (line in Coconut source)
from prelude.Diagrams.Path import Path  #20 (line in Coconut source)
from prelude.Diagrams.Points import centroid  #21 (line in Coconut source)
from prelude.Diagrams.Trail import Trail  #22 (line in Coconut source)
from prelude.Diagrams.Trail import closeTrail  #22 (line in Coconut source)
from prelude.Diagrams.Trail import emptyTrail  #22 (line in Coconut source)
from prelude.Diagrams.Trail import trailFromOffsets  #22 (line in Coconut source)
from prelude.Diagrams.Trail import toPoints  #22 (line in Coconut source)
from prelude.Diagrams.Trail import trailFromVertices  #22 (line in Coconut source)
from prelude.Diagrams.Trail import trailVertices  #22 (line in Coconut source)
from prelude.Diagrams.TrailLike import trailLike  #30 (line in Coconut source)
from prelude.Diagrams.TwoD.Transform import rotation  #31 (line in Coconut source)
from prelude.Linear.Affine import P  #32 (line in Coconut source)
from prelude.Linear.Affine import Point  #32 (line in Coconut source)
from prelude.Linear.V2 import V2  #33 (line in Coconut source)


class _coconut_union_PolyType(_coconut.union_base):  #36 (line in Coconut source)
    """
    data PolyType n
    -- the angles between vertices around the middle, and how far each one is
    --  from there; the angles that each vertex turns by, and the lengths of
    --  the sides; or how many sides a regular one has, and its radius
    """  #42 (line in Coconut source)
    __slots__ = ()  #36 (line in Coconut source)
    if TYPE_CHECKING:  #36 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[PolyPolar], _coconut.typing.Type[PolySides], _coconut.typing.Type[PolyRegular]], ...]]'  #36 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_PolyType]]'  #36 (line in Coconut source)
    else:  #36 (line in Coconut source)
        _coconut_union_variants = ('PolyPolar', 'PolySides', 'PolyRegular')  #36 (line in Coconut source)
_coconut.class_named(_coconut_py_str('PolyType'))(_coconut_union_PolyType)  #36 (line in Coconut source)
class PolyPolar(_coconut_union_PolyType, _coconut.typing.NamedTuple("PolyPolar", [("angles", '_coconut.typing.Iterable[Angle]'), ("radii", '_coconut.typing.Iterable[float]')]), _coconut.union_variant):  #43 (line in Coconut source)
    __slots__ = ()  #43 (line in Coconut source)
    _coconut_is_data = True  #43 (line in Coconut source)
    __match_args__ = ('angles', 'radii')  #43 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #43 (line in Coconut source)
    def __eq__(self, other):  #43 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #43 (line in Coconut source)
    def __hash__(self):  #43 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #43 (line in Coconut source)
    if not TYPE_CHECKING:  #43 (line in Coconut source)
        angles: _coconut.typing.Iterable[Angle]  #43 (line in Coconut source)
        radii: _coconut.typing.Iterable[float]  #43 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #43 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #43 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #43 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #43 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #43 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (angles, radii,) = _coconut.data_field_getters(2)  #43 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #43 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('angles', 'radii'))  #43 (line in Coconut source)
class PolySides(_coconut_union_PolyType, _coconut.typing.NamedTuple("PolySides", [("angles", '_coconut.typing.Iterable[Angle]'), ("sides", '_coconut.typing.Iterable[float]')]), _coconut.union_variant):  #44 (line in Coconut source)
    __slots__ = ()  #44 (line in Coconut source)
    _coconut_is_data = True  #44 (line in Coconut source)
    __match_args__ = ('angles', 'sides')  #44 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #44 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #44 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #44 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #44 (line in Coconut source)
    def __eq__(self, other):  #44 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #44 (line in Coconut source)
    def __hash__(self):  #44 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #44 (line in Coconut source)
    if not TYPE_CHECKING:  #44 (line in Coconut source)
        angles: _coconut.typing.Iterable[Angle]  #44 (line in Coconut source)
        sides: _coconut.typing.Iterable[float]  #44 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #44 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #44 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #44 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #44 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #44 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (angles, sides,) = _coconut.data_field_getters(2)  #44 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #44 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('angles', 'sides'))  #44 (line in Coconut source)
class PolyRegular(_coconut_union_PolyType, _coconut.typing.NamedTuple("PolyRegular", [("sides", 'int'), ("radius", 'float')]), _coconut.union_variant):  #45 (line in Coconut source)
    __slots__ = ()  #45 (line in Coconut source)
    _coconut_is_data = True  #45 (line in Coconut source)
    __match_args__ = ('sides', 'radius')  #45 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #45 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #45 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #45 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #45 (line in Coconut source)
    def __eq__(self, other):  #45 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #45 (line in Coconut source)
    def __hash__(self):  #45 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #45 (line in Coconut source)
    if not TYPE_CHECKING:  #45 (line in Coconut source)
        sides: int  #45 (line in Coconut source)
        radius: float  #45 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #45 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #45 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #45 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #45 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #45 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (sides, radius,) = _coconut.data_field_getters(2)  #45 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #45 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('sides', 'radius'))  #45 (line in Coconut source)


if TYPE_CHECKING:  #36 (line in Coconut source)
    PolyType = PolyPolar | PolySides | PolyRegular  #36 (line in Coconut source)
else:  #36 (line in Coconut source)
    _coconut_union_PolyType.__union_variants__ = (PolyPolar, PolySides, PolyRegular)  #36 (line in Coconut source)
    _coconut_union_PolyType.__union__ = _coconut_union_PolyType  #36 (line in Coconut source)
    PolyType = _coconut_union_PolyType  #36 (line in Coconut source)

class _coconut_union_PolyOrientation(_coconut.union_base):  #48 (line in Coconut source)
    """
    data PolyOrientation n
    -- how it's turned: not at all, with its lowest side horizontal, with the
    --  rightmost one vertical, or with a side at a right angle to a vector,
    --  on the side that it points to
    """  #54 (line in Coconut source)
    __slots__ = ()  #48 (line in Coconut source)
    if TYPE_CHECKING:  #48 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[NoOrient], _coconut.typing.Type[OrientH], _coconut.typing.Type[OrientV], _coconut.typing.Type[OrientTo]], ...]]'  #48 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_PolyOrientation]]'  #48 (line in Coconut source)
    else:  #48 (line in Coconut source)
        _coconut_union_variants = ('NoOrient', 'OrientH', 'OrientV', 'OrientTo')  #48 (line in Coconut source)
_coconut.class_named(_coconut_py_str('PolyOrientation'))(_coconut_union_PolyOrientation)  #48 (line in Coconut source)
class NoOrient(_coconut_union_PolyOrientation, _coconut.collections.namedtuple("NoOrient", ()), _coconut.union_variant):  #55 (line in Coconut source)
    __slots__ = ()  #55 (line in Coconut source)
    _coconut_is_data = True  #55 (line in Coconut source)
    __match_args__ = ()  #55 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #55 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #55 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #55 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #55 (line in Coconut source)
    def __eq__(self, other):  #55 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #55 (line in Coconut source)
    def __hash__(self):  #55 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #55 (line in Coconut source)
    if not TYPE_CHECKING:  #55 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #55 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #55 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #55 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #55 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #55 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #55 (line in Coconut source)

class OrientH(_coconut_union_PolyOrientation, _coconut.collections.namedtuple("OrientH", ()), _coconut.union_variant):  #56 (line in Coconut source)
    __slots__ = ()  #56 (line in Coconut source)
    _coconut_is_data = True  #56 (line in Coconut source)
    __match_args__ = ()  #56 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #56 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #56 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #56 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #56 (line in Coconut source)
    def __eq__(self, other):  #56 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #56 (line in Coconut source)
    def __hash__(self):  #56 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #56 (line in Coconut source)
    if not TYPE_CHECKING:  #56 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #56 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #56 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #56 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #56 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #56 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #56 (line in Coconut source)

class OrientV(_coconut_union_PolyOrientation, _coconut.collections.namedtuple("OrientV", ()), _coconut.union_variant):  #57 (line in Coconut source)
    __slots__ = ()  #57 (line in Coconut source)
    _coconut_is_data = True  #57 (line in Coconut source)
    __match_args__ = ()  #57 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #57 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #57 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #57 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #57 (line in Coconut source)
    def __eq__(self, other):  #57 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #57 (line in Coconut source)
    def __hash__(self):  #57 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #57 (line in Coconut source)
    if not TYPE_CHECKING:  #57 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #57 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #57 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #57 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #57 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #57 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #57 (line in Coconut source)

class OrientTo(_coconut_union_PolyOrientation, _coconut.typing.NamedTuple("OrientTo", [("vector", 'Vector')]), _coconut.union_variant):  #58 (line in Coconut source)
    __slots__ = ()  #58 (line in Coconut source)
    _coconut_is_data = True  #58 (line in Coconut source)
    __match_args__ = ('vector',)  #58 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #58 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #58 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #58 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #58 (line in Coconut source)
    def __eq__(self, other):  #58 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #58 (line in Coconut source)
    def __hash__(self):  #58 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #58 (line in Coconut source)
    if not TYPE_CHECKING:  #58 (line in Coconut source)
        vector: Vector  #58 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #58 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #58 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #58 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #58 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #58 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (vector,) = _coconut.data_field_getters(1)  #58 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #58 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('vector',))  #58 (line in Coconut source)


if TYPE_CHECKING:  #48 (line in Coconut source)
    PolyOrientation = NoOrient | OrientH | OrientV | OrientTo  #48 (line in Coconut source)
else:  #48 (line in Coconut source)
    _coconut_union_PolyOrientation.__union_variants__ = (NoOrient, OrientH, OrientV, OrientTo)  #48 (line in Coconut source)
    _coconut_union_PolyOrientation.__union__ = _coconut_union_PolyOrientation  #48 (line in Coconut source)
    PolyOrientation = _coconut_union_PolyOrientation  #48 (line in Coconut source)

class PolygonOpts(_coconut.typing.NamedTuple("PolygonOpts", [("polyType", 'PolyType'), ("polyOrient", 'PolyOrientation'), ("polyCenter", 'Point')])):  #61 (line in Coconut source)
    """
    data PolygonOpts n = PolygonOpts {_polyType, _polyOrient, _polyCenter}
    """  #66 (line in Coconut source)


#: polyType :: Lens' (PolygonOpts n) (PolyType n)
    __slots__ = ()  #61 (line in Coconut source)
    _coconut_is_data = True  #61 (line in Coconut source)
    __match_args__ = ('polyType', 'polyOrient', 'polyCenter')  #61 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #61 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #61 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #61 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #61 (line in Coconut source)
    def __eq__(self, other):  #61 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #61 (line in Coconut source)
    def __hash__(self):  #61 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #61 (line in Coconut source)
    if not TYPE_CHECKING:  #61 (line in Coconut source)
        polyType: PolyType  #61 (line in Coconut source)
        polyOrient: PolyOrientation  #61 (line in Coconut source)
        polyCenter: Point  #61 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #61 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #61 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #61 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #61 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #61 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (polyType, polyOrient, polyCenter,) = _coconut.data_field_getters(3)  #61 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #61 (line in Coconut source)
    def __new__(cls,  #61 (line in Coconut source)
        polyType: PolyType=PolyRegular(5, 1), polyOrient: PolyOrientation=OrientH(), polyCenter: Point=origin):  #62 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (polyType, polyOrient, polyCenter))  #61 (line in Coconut source)
    if not TYPE_CHECKING:  #61 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2]}  #61 (line in Coconut source)
        _field_defaults = {"polyType": __new__.__defaults__[0], "polyOrient": __new__.__defaults__[1], "polyCenter": __new__.__defaults__[2]}  #61 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('polyType', 'polyOrient', 'polyCenter'))  #61 (line in Coconut source)

polyType = lens(((lambda _coconut_obj: _coconut_obj.polyType) if TYPE_CHECKING else _coconut.operator.attrgetter("polyType")), lambda opts, x: opts._replace(polyType=x))  #70 (line in Coconut source)

#: polyOrient :: Lens' (PolygonOpts n) (PolyOrientation n)
polyOrient = lens(((lambda _coconut_obj: _coconut_obj.polyOrient) if TYPE_CHECKING else _coconut.operator.attrgetter("polyOrient")), lambda opts, x: opts._replace(polyOrient=x))  #73 (line in Coconut source)

#: polyCenter :: Lens' (PolygonOpts n) (Point V2 n)
#: -- (which nothing uses, in Haskell either)
polyCenter = lens(((lambda _coconut_obj: _coconut_obj.polyCenter) if TYPE_CHECKING else _coconut.operator.attrgetter("polyCenter")), lambda opts, x: opts._replace(polyCenter=x))  #77 (line in Coconut source)


if TYPE_CHECKING:  #80 (line in Coconut source)
    @_coconut_tco  #80 (line in Coconut source)
    def _poly_trail(kind: PolyType) -> Located[Trail]:  #80 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #80 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_0(kind: PolyType) -> None:  #80 (line in Coconut source)
        if _coconut.isinstance(kind, PolyPolar) or _coconut.isinstance(kind, PolySides) or _coconut.isinstance(kind, PolyRegular):  #80 (line in Coconut source)
            pass  #80 (line in Coconut source)
        else:  #80 (line in Coconut source)
            _coconut.match_must_be_total(kind)  #80 (line in Coconut source)

else:  #80 (line in Coconut source)
    @_coconut_tco  #80 (line in Coconut source)
    @_coconut_match_params('1 kind', {"kind": 'PolyType', "return": 'Located[Trail]'})  #81 (line in Coconut source)
    def _poly_trail(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #80 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #80 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #80 (line in Coconut source)

        if TYPE_CHECKING:  #80 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #80 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #80 (line in Coconut source)
        if not _coconut_match_check_0:  #82 (line in Coconut source)
            if TYPE_CHECKING:  #82 (line in Coconut source)
                _coconut_match_set_name_angles = _coconut_sentinel  #82 (line in Coconut source)
                _coconut_match_set_name_radii = _coconut_sentinel  #82 (line in Coconut source)
                angles = _coconut_sentinel  #82 (line in Coconut source)
                radii = _coconut_sentinel  #82 (line in Coconut source)
            if _coconut_match_args_len == 1:  #82 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #82 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, PolyPolar):  #82 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is PolyPolar and _coconut.len(_coconut_match_temp_0) == 2 else _coconut_match_data_fields(_coconut_match_temp_0, PolyPolar, 'PolyPolar', 2)  #82 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #82 (line in Coconut source)
                        _coconut_match_set_name_angles = _coconut_match_temp_1[0]  #82 (line in Coconut source)
                        _coconut_match_set_name_radii = _coconut_match_temp_1[1]  #82 (line in Coconut source)
                        if not _coconut_match_kwargs:  #82 (line in Coconut source)
                            _coconut_match_check_0 = True  #82 (line in Coconut source)
            if _coconut_match_check_0:  #82 (line in Coconut source)
                angles = _coconut_match_set_name_angles  #82 (line in Coconut source)
                radii = _coconut_match_set_name_radii  #82 (line in Coconut source)

                turns = scan((_coconut.operator.add), (a.radians for a in angles), 0.0)  #83 (line in Coconut source)
                points = [P(V2(r * _math.cos(a), r * _math.sin(a))) for a, r in zip(turns, radii)]  #84 (line in Coconut source)
                if points:  #85 (line in Coconut source)
                    return _coconut_tail_call_of(at)(closeTrail(trailFromVertices(points)), points[0])  #85 (line in Coconut source)
                return _coconut_tail_call_of(at)(emptyTrail, origin)  #85 (line in Coconut source)

        if not _coconut_match_check_0:  #86 (line in Coconut source)
            if TYPE_CHECKING:  #86 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #86 (line in Coconut source)
                _coconut_match_set_name_angles = _coconut_sentinel  #86 (line in Coconut source)
                _coconut_match_set_name_sides = _coconut_sentinel  #86 (line in Coconut source)
                angles = _coconut_sentinel  #86 (line in Coconut source)
                sides = _coconut_sentinel  #86 (line in Coconut source)
            if _coconut_match_args_len == 1:  #86 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #86 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, PolySides):  #86 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_temp_2 if _coconut_type(_coconut_match_temp_2) is PolySides and _coconut.len(_coconut_match_temp_2) == 2 else _coconut_match_data_fields(_coconut_match_temp_2, PolySides, 'PolySides', 2)  #86 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #86 (line in Coconut source)
                        _coconut_match_set_name_angles = _coconut_match_temp_3[0]  #86 (line in Coconut source)
                        _coconut_match_set_name_sides = _coconut_match_temp_3[1]  #86 (line in Coconut source)
                        if not _coconut_match_kwargs:  #86 (line in Coconut source)
                            _coconut_match_check_0 = True  #86 (line in Coconut source)
            if _coconut_match_check_0:  #86 (line in Coconut source)
                angles = _coconut_match_set_name_angles  #86 (line in Coconut source)
                sides = _coconut_match_set_name_sides  #86 (line in Coconut source)

                turns = scan((_coconut.operator.add), (a.radians for a in angles), 0.0)  #87 (line in Coconut source)
                offsets = [V2(-s * _math.sin(a), s * _math.cos(a)) for a, s in zip(turns, sides)]  #88 (line in Coconut source)
                trail = closeTrail(trailFromOffsets(offsets))  #89 (line in Coconut source)
                middle = centroid((P(v) for v in scan((_coconut.operator.add), offsets, V2(0, 0)))).unP  #90 (line in Coconut source)
                return _coconut_tail_call_of(at)(trail, P(-middle))  #91 (line in Coconut source)

        if not _coconut_match_check_0:  #92 (line in Coconut source)
            if TYPE_CHECKING:  #92 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #92 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_sentinel  #92 (line in Coconut source)
                _coconut_match_set_name_r = _coconut_sentinel  #92 (line in Coconut source)
                n = _coconut_sentinel  #92 (line in Coconut source)
                r = _coconut_sentinel  #92 (line in Coconut source)
            if _coconut_match_args_len == 1:  #92 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0]  #92 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, PolyRegular):  #92 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_temp_4 if _coconut_type(_coconut_match_temp_4) is PolyRegular and _coconut.len(_coconut_match_temp_4) == 2 else _coconut_match_data_fields(_coconut_match_temp_4, PolyRegular, 'PolyRegular', 2)  #92 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #92 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_5[0]  #92 (line in Coconut source)
                        _coconut_match_set_name_r = _coconut_match_temp_5[1]  #92 (line in Coconut source)
                        if not _coconut_match_kwargs:  #92 (line in Coconut source)
                            _coconut_match_check_0 = True  #92 (line in Coconut source)
            if _coconut_match_check_0:  #92 (line in Coconut source)
                n = _coconut_match_set_name_n  #92 (line in Coconut source)
                r = _coconut_match_set_name_r  #92 (line in Coconut source)

                return _coconut_tail_call_of(_poly_trail)(PolyPolar([fullTurn / n,] * (n - 1), [r,] * n))  #92 (line in Coconut source)



        if _coconut_match_check_0 is False:  #80 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _poly_trail:', _coconut_match_args, _coconut_match_kwargs)  #80 (line in Coconut source)




if TYPE_CHECKING:  #95 (line in Coconut source)
    def _toward(orientation: PolyOrientation) -> _coconut.typing.Optional[((_coconut.typing.Tuple[float, float]))]:  #95 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #95 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_1(orientation: PolyOrientation) -> None:  #95 (line in Coconut source)
        if _coconut.isinstance(orientation, NoOrient) or _coconut.isinstance(orientation, OrientH) or _coconut.isinstance(orientation, OrientV) or _coconut.isinstance(orientation, OrientTo):  #95 (line in Coconut source)
            pass  #95 (line in Coconut source)
        else:  #95 (line in Coconut source)
            _coconut.match_must_be_total(orientation)  #95 (line in Coconut source)

else:  #95 (line in Coconut source)
    @_coconut_match_params('1 orientation', {"orientation": 'PolyOrientation', "return": '_coconut.typing.Optional[((_coconut.typing.Tuple[float, float]))]'})  #95 (line in Coconut source)
    def _toward(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #95 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #95 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #95 (line in Coconut source)

        if TYPE_CHECKING:  #95 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #95 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #95 (line in Coconut source)
        if not _coconut_match_check_1:  #97 (line in Coconut source)
            if _coconut_match_args_len == 1:  #97 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #97 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, NoOrient):  #97 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_temp_6 if _coconut_type(_coconut_match_temp_6) is NoOrient and _coconut.len(_coconut_match_temp_6) == 0 else _coconut_match_data_fields(_coconut_match_temp_6, NoOrient, 'NoOrient', 0)  #97 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #97 (line in Coconut source)
                        if not _coconut_match_kwargs:  #97 (line in Coconut source)
                            _coconut_match_check_1 = True  #97 (line in Coconut source)
            if _coconut_match_check_1:  #97 (line in Coconut source)

                return None  #97 (line in Coconut source)

        if not _coconut_match_check_1:  #98 (line in Coconut source)
            if TYPE_CHECKING:  #98 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #98 (line in Coconut source)
            if _coconut_match_args_len == 1:  #98 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0]  #98 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, OrientH):  #98 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_temp_8 if _coconut_type(_coconut_match_temp_8) is OrientH and _coconut.len(_coconut_match_temp_8) == 0 else _coconut_match_data_fields(_coconut_match_temp_8, OrientH, 'OrientH', 0)  #98 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #98 (line in Coconut source)
                        if not _coconut_match_kwargs:  #98 (line in Coconut source)
                            _coconut_match_check_1 = True  #98 (line in Coconut source)
            if _coconut_match_check_1:  #98 (line in Coconut source)

                return (0, -1)  #98 (line in Coconut source)

        if not _coconut_match_check_1:  #99 (line in Coconut source)
            if TYPE_CHECKING:  #99 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #99 (line in Coconut source)
            if _coconut_match_args_len == 1:  #99 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0]  #99 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_10, OrientV):  #99 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_temp_10 if _coconut_type(_coconut_match_temp_10) is OrientV and _coconut.len(_coconut_match_temp_10) == 0 else _coconut_match_data_fields(_coconut_match_temp_10, OrientV, 'OrientV', 0)  #99 (line in Coconut source)
                    if _coconut_match_temp_11 is not None:  #99 (line in Coconut source)
                        if not _coconut_match_kwargs:  #99 (line in Coconut source)
                            _coconut_match_check_1 = True  #99 (line in Coconut source)
            if _coconut_match_check_1:  #99 (line in Coconut source)

                return (1, 0)  #99 (line in Coconut source)

        if not _coconut_match_check_1:  #100 (line in Coconut source)
            if TYPE_CHECKING:  #100 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #100 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_sentinel  #100 (line in Coconut source)
                v = _coconut_sentinel  #100 (line in Coconut source)
            if _coconut_match_args_len == 1:  #100 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0]  #100 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_12, OrientTo):  #100 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_temp_12 if _coconut_type(_coconut_match_temp_12) is OrientTo and _coconut.len(_coconut_match_temp_12) == 1 else _coconut_match_data_fields(_coconut_match_temp_12, OrientTo, 'OrientTo', 1)  #100 (line in Coconut source)
                    if _coconut_match_temp_13 is not None:  #100 (line in Coconut source)
                        _coconut_match_set_name_v = _coconut_match_temp_13[0]  #100 (line in Coconut source)
                        if not _coconut_match_kwargs:  #100 (line in Coconut source)
                            _coconut_match_check_1 = True  #100 (line in Coconut source)
            if _coconut_match_check_1:  #100 (line in Coconut source)
                v = _coconut_match_set_name_v  #100 (line in Coconut source)

                return (v.x, v.y)  #100 (line in Coconut source)



        if _coconut_match_check_1 is False:  #95 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _toward:', _coconut_match_args, _coconut_match_kwargs)  #95 (line in Coconut source)




@_coconut_tco  #103 (line in Coconut source)
def polyTrail(opts: PolygonOpts) -> Located[Trail]:  #103 (line in Coconut source)
    """
    polyTrail :: PolygonOpts n -> Located (Trail V2 n)
    """  #106 (line in Coconut source)
    trail = _poly_trail(opts.polyType)  #107 (line in Coconut source)
    toward = _toward(opts.polyOrient)  #108 (line in Coconut source)
    if toward is None:  #109 (line in Coconut source)
        return trail  #109 (line in Coconut source)
    return _coconut_tail_call_of(trail.__transform__)(orient(V2(*toward), trail))  #109 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(polyTrail)  #103 (line in Coconut source)


@_coconut_tco  #112 (line in Coconut source)
def polygon(opts: PolygonOpts) -> QDiagram:  #112 (line in Coconut source)
    """
    polygon :: TrailLike t => PolygonOpts n -> t
    """  #115 (line in Coconut source)
    return _coconut_tail_call_of(trailLike)(polyTrail(opts))  #116 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(polygon)  #112 (line in Coconut source)


@_coconut_tco  #119 (line in Coconut source)
def orient(v: Vector, trail: T.Any) -> Transformation:  #119 (line in Coconut source)
    """
    orient :: V2 n -> Located (Trail V2 n) -> Transformation V2 n
    -- the least that a polygon can be turned for the side that's furthest in
    --  the direction of v to be at a right angle to it
    """  #124 (line in Coconut source)
    points = [p.unP for p in trailVertices(trail)]  #125 (line in Coconut source)
    if len(points) < 2:  #126 (line in Coconut source)
        return identity  #127 (line in Coconut source)
    along = lambda p: p.x * v.x + p.y * v.y  #128 (line in Coconut source)
    index = max(range(len(points)), key=lambda i: along(points[i]))  #129 (line in Coconut source)
    there, toward = points[index], _math.atan2(v.y, v.x)  #130 (line in Coconut source)

    def turned(other: Vector) -> float:  #132 (line in Coconut source)
# how far this side is from being at a right angle to v, either way
        side = _math.atan2(other.y - there.y, other.x - there.x)  #134 (line in Coconut source)
        away = (toward - side + _math.pi) % _math.tau - _math.pi  #135 (line in Coconut source)
        return away - _math.copysign(_math.pi / 2, away)  #136 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(turned, None, lambda: {"Vector": lambda: Vector, "float": lambda: float})  #132 (line in Coconut source)


    return _coconut_tail_call_of(rotation)(Angle(min((turned(points[index - 1]), turned(points[(index + 1) % len(points)])), key=abs)))  #138 (line in Coconut source)


# stars:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(orient)  #119 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #144 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #153 (line in Coconut source)
if TYPE_CHECKING: _coconut_union_type_GraphPart: 'GraphPart[_coconut.typing.Any]'  #144 (line in Coconut source)
class _coconut_union_GraphPart(_coconut.union_base, _coconut.typing.Generic[_coconut_typevar_A_0]):  #144 (line in Coconut source)
    """
    data GraphPart a = Cycle [a] | Hair [a]
    -- of the graph of a function: values that lead back to the first one, or
    --  into another part
    """  #149 (line in Coconut source)
    __slots__ = ()  #144 (line in Coconut source)
    if TYPE_CHECKING:  #144 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_GraphPart[_coconut.typing.Any]], ...]]'  #144 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_GraphPart[_coconut.typing.Any]]]'  #144 (line in Coconut source)
    else:  #144 (line in Coconut source)
        _coconut_union_variants = ('Cycle', 'Hair')  #144 (line in Coconut source)

    if TYPE_CHECKING:  #153 (line in Coconut source)
        def __fmap__(self: _coconut.typing.Union[Cycle[_coconut_typevar_A_0], Hair[_coconut_typevar_A_0]], func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_0]) -> GraphPart[_coconut_typevar_B_0]:  # pyright: ignore[reportGeneralTypeIssues]  #153 (line in Coconut source)

            return _coconut.typing.cast(_coconut.typing.Any, ...)  #153 (line in Coconut source)
        def _coconut_case_def_exhaustiveness_check_0_2(self: _coconut.typing.Union[Cycle[_coconut_typevar_A_0], Hair[_coconut_typevar_A_0]], func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_0]) -> None:  # pyright: ignore[reportGeneralTypeIssues]  #153 (line in Coconut source)
            if _coconut.isinstance(self, Cycle) or _coconut.isinstance(self, Hair):  #153 (line in Coconut source)
                pass  #153 (line in Coconut source)
            else:  #153 (line in Coconut source)
                _coconut.match_must_be_total(self)  #153 (line in Coconut source)

    else:  #153 (line in Coconut source)
        @_coconut_match_params('1 self, func')  #153 (line in Coconut source)
        def __fmap__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #153 (line in Coconut source)

            _coconut_match_check_2 = False  # type: _coconut.bool  #153 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #153 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #153 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #153 (line in Coconut source)
            if TYPE_CHECKING:  #153 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #153 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #153 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #153 (line in Coconut source)
            if not _coconut_match_check_2:  #155 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #155 (line in Coconut source)
                if TYPE_CHECKING:  #155 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_sentinel  #155 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_sentinel  #155 (line in Coconut source)
                    xs = _coconut_sentinel  #155 (line in Coconut source)
                    func = _coconut_sentinel  #155 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #155 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_args[0]  #155 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #155 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_14, Cycle):  #155 (line in Coconut source)
                        _coconut_match_temp_16 = _coconut_match_temp_14 if _coconut_type(_coconut_match_temp_14) is Cycle and _coconut.len(_coconut_match_temp_14) == 1 else _coconut_match_data_fields(_coconut_match_temp_14, Cycle, 'Cycle', 1)  #155 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_15  #155 (line in Coconut source)
                        if _coconut_match_temp_16 is not None:  #155 (line in Coconut source)
                            _coconut_match_set_name_xs = _coconut_match_temp_16[0]  #155 (line in Coconut source)
                            if not _coconut_match_kwargs:  #155 (line in Coconut source)
                                _coconut_match_check_2 = True  #155 (line in Coconut source)
                if _coconut_match_check_2:  #155 (line in Coconut source)
                    xs = _coconut_match_set_name_xs  #155 (line in Coconut source)
                    func = _coconut_match_set_name_func  #155 (line in Coconut source)

                    return Cycle(list(map(func, xs)))  #155 (line in Coconut source)

            if not _coconut_match_check_2:  #156 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #156 (line in Coconut source)
                if TYPE_CHECKING:  #156 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #156 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_sentinel  #156 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_sentinel  #156 (line in Coconut source)
                    xs = _coconut_sentinel  #156 (line in Coconut source)
                    func = _coconut_sentinel  #156 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #156 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_args[0]  #156 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #156 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_17, Hair):  #156 (line in Coconut source)
                        _coconut_match_temp_19 = _coconut_match_temp_17 if _coconut_type(_coconut_match_temp_17) is Hair and _coconut.len(_coconut_match_temp_17) == 1 else _coconut_match_data_fields(_coconut_match_temp_17, Hair, 'Hair', 1)  #156 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_18  #156 (line in Coconut source)
                        if _coconut_match_temp_19 is not None:  #156 (line in Coconut source)
                            _coconut_match_set_name_xs = _coconut_match_temp_19[0]  #156 (line in Coconut source)
                            if not _coconut_match_kwargs:  #156 (line in Coconut source)
                                _coconut_match_check_2 = True  #156 (line in Coconut source)
                if _coconut_match_check_2:  #156 (line in Coconut source)
                    xs = _coconut_match_set_name_xs  #156 (line in Coconut source)
                    func = _coconut_match_set_name_func  #156 (line in Coconut source)

                    return Hair(list(map(func, xs)))  #156 (line in Coconut source)



            if _coconut_match_check_2 is False:  #153 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __fmap__[B]:', _coconut_match_args, _coconut_match_kwargs)  #153 (line in Coconut source)




    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #144 (line in Coconut source)
_coconut.class_named(_coconut_py_str('GraphPart'))(_coconut_union_GraphPart)  #144 (line in Coconut source)
if TYPE_CHECKING:  #150 (line in Coconut source)
    class _coconut_data_fields_Cycle(_coconut.typing.Tuple['T.List[_coconut_typevar_A_0]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #150 (line in Coconut source)
        __match_args__ = ('items',)  #150 (line in Coconut source)
        def __new__(cls, items: 'T.List[_coconut_typevar_A_0]'):  #150 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #150 (line in Coconut source)
        @_coconut.property  #150 (line in Coconut source)
        def items(self) -> 'T.List[_coconut_typevar_A_0]':  #150 (line in Coconut source)
            raise _coconut.NotImplementedError()  #150 (line in Coconut source)
else:  #150 (line in Coconut source)
    class _coconut_data_fields_Cycle(_coconut.typing.NamedTuple("Cycle", [("items", 'T.List[_coconut_typevar_A_0]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #150 (line in Coconut source)
        __slots__ = ()  #150 (line in Coconut source)
class Cycle(_coconut_union_GraphPart[_coconut_typevar_A_0], _coconut_data_fields_Cycle[_coconut_typevar_A_0], _coconut.union_variant):  #150 (line in Coconut source)
    __slots__ = ()  #150 (line in Coconut source)
    _coconut_is_data = True  #150 (line in Coconut source)
    __match_args__ = ('items',)  #150 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #150 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #150 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #150 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #150 (line in Coconut source)
    def __eq__(self, other):  #150 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #150 (line in Coconut source)
    def __hash__(self):  #150 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #150 (line in Coconut source)
    if not TYPE_CHECKING:  #150 (line in Coconut source)
        items: T.List[_coconut_typevar_A_0]  #150 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #150 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #150 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #150 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #150 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #150 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (items,) = _coconut.data_field_getters(1)  #150 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #150 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('items',))  #150 (line in Coconut source)
if TYPE_CHECKING:  #151 (line in Coconut source)
    class _coconut_data_fields_Hair(_coconut.typing.Tuple['T.List[_coconut_typevar_A_0]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #151 (line in Coconut source)
        __match_args__ = ('items',)  #151 (line in Coconut source)
        def __new__(cls, items: 'T.List[_coconut_typevar_A_0]'):  #151 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #151 (line in Coconut source)
        @_coconut.property  #151 (line in Coconut source)
        def items(self) -> 'T.List[_coconut_typevar_A_0]':  #151 (line in Coconut source)
            raise _coconut.NotImplementedError()  #151 (line in Coconut source)
else:  #151 (line in Coconut source)
    class _coconut_data_fields_Hair(_coconut.typing.NamedTuple("Hair", [("items", 'T.List[_coconut_typevar_A_0]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #151 (line in Coconut source)
        __slots__ = ()  #151 (line in Coconut source)
class Hair(_coconut_union_GraphPart[_coconut_typevar_A_0], _coconut_data_fields_Hair[_coconut_typevar_A_0], _coconut.union_variant):  #151 (line in Coconut source)
    __slots__ = ()  #151 (line in Coconut source)
    _coconut_is_data = True  #151 (line in Coconut source)
    __match_args__ = ('items',)  #151 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #151 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #151 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #151 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #151 (line in Coconut source)
    def __eq__(self, other):  #151 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #151 (line in Coconut source)
    def __hash__(self):  #151 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #151 (line in Coconut source)
    if not TYPE_CHECKING:  #151 (line in Coconut source)
        items: T.List[_coconut_typevar_A_0]  #151 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #151 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #151 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #151 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #151 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #151 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (items,) = _coconut.data_field_getters(1)  #151 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #151 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('items',))  #151 (line in Coconut source)
if TYPE_CHECKING:  #144 (line in Coconut source)
    GraphPart = _coconut.typing.Union[Cycle[_coconut_typevar_A_0], Hair[_coconut_typevar_A_0]]  #144 (line in Coconut source)
else:  #144 (line in Coconut source)
    _coconut_union_GraphPart.__union_variants__ = (Cycle, Hair)  #144 (line in Coconut source)
    _coconut_union_GraphPart.__union__ = _coconut_union_GraphPart  #144 (line in Coconut source)
    GraphPart = _coconut_union_GraphPart  #144 (line in Coconut source)

def orbits(func: _coconut.typing.Callable[[int], int], n: int) -> T.List[GraphPart[int]]:  #159 (line in Coconut source)
    """
    orbits :: (Int -> Int) -> Int -> [GraphPart Int]
    -- the parts of the graph of a function on the numbers below n
    """  #163 (line in Coconut source)
    step = lambda i: func(i) % n  #164 (line in Coconut source)

    if TYPE_CHECKING:  #166 (line in Coconut source)
        @_coconut_tco  #166 (line in Coconut source)
        def walk(seen: frozenset[int], i: int, walked: T.Tuple[int, ...]) -> T.Tuple[int, ...]:  #166 (line in Coconut source)
            """What comes after i that hasn't been seen, with everything that has."""  #166 (line in Coconut source)

            return _coconut.typing.cast(_coconut.typing.Any, ...)  #166 (line in Coconut source)
    else:  #166 (line in Coconut source)
        @_coconut_tco  #166 (line in Coconut source)
        @_coconut_match_params('0 seen, i, walked', {"seen": 'frozenset[int]', "i": 'int', "walked": 'T.Tuple[int, ...]', "return": 'T.Tuple[int, ...]'}, closure={"frozenset": lambda: frozenset, "int": lambda: int, "T": lambda: T})  #167 (line in Coconut source)
        def walk(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #166 (line in Coconut source)
            """What comes after i that hasn't been seen, with everything that has."""  #166 (line in Coconut source)
            def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #166 (line in Coconut source)
                return (_coconut_match_args, _coconut_match_kwargs,)  #166 (line in Coconut source)
            while True:  #166 (line in Coconut source)

                _coconut_match_check_3 = False  # type: _coconut.bool  #166 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #166 (line in Coconut source)

                if TYPE_CHECKING:  #166 (line in Coconut source)
                    _coconut_match_args_orig = _coconut_match_args  #166 (line in Coconut source)
                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #166 (line in Coconut source)
                _coconut_match_kwargs_store = _coconut_match_kwargs  #166 (line in Coconut source)
                if not _coconut_match_check_3:  #169 (line in Coconut source)
                    _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #169 (line in Coconut source)
                    if TYPE_CHECKING:  #169 (line in Coconut source)
                        _coconut_match_set_name_seen = _coconut_sentinel  #169 (line in Coconut source)
                        _coconut_match_set_name_i = _coconut_sentinel  #169 (line in Coconut source)
                        _coconut_match_set_name_walked = _coconut_sentinel  #169 (line in Coconut source)
                        seen = _coconut_sentinel  #169 (line in Coconut source)
                        i = _coconut_sentinel  #169 (line in Coconut source)
                        walked = _coconut_sentinel  #169 (line in Coconut source)
                    if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("seen" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("i" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("walked" in _coconut_match_kwargs)):  #169 (line in Coconut source)
                        _coconut_match_temp_20 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("seen")  #169 (line in Coconut source)
                        _coconut_match_temp_21 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("i")  #169 (line in Coconut source)
                        _coconut_match_temp_22 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("walked")  #169 (line in Coconut source)
                        _coconut_match_set_name_seen = _coconut_match_temp_20  #169 (line in Coconut source)
                        _coconut_match_set_name_i = _coconut_match_temp_21  #169 (line in Coconut source)
                        _coconut_match_set_name_walked = _coconut_match_temp_22  #169 (line in Coconut source)
                        if not _coconut_match_kwargs:  #169 (line in Coconut source)
                            _coconut_match_check_3 = True  #169 (line in Coconut source)
                    if _coconut_match_check_3:  #169 (line in Coconut source)
                        seen = _coconut_match_set_name_seen  #169 (line in Coconut source)
                        i = _coconut_match_set_name_i  #169 (line in Coconut source)
                        walked = _coconut_match_set_name_walked  #169 (line in Coconut source)
                        if i in seen or i in walked:  #169 (line in Coconut source)

                            return walked  #169 (line in Coconut source)
                        else:  #169 (line in Coconut source)
                            _coconut_match_check_3 = False  #169 (line in Coconut source)

                if not _coconut_match_check_3:  #170 (line in Coconut source)
                    _coconut_match_kwargs = _coconut_match_kwargs_store  #170 (line in Coconut source)
                    if TYPE_CHECKING:  #170 (line in Coconut source)
                        _coconut_match_args = _coconut_match_args_orig  #170 (line in Coconut source)
                        _coconut_match_set_name_seen = _coconut_sentinel  #170 (line in Coconut source)
                        _coconut_match_set_name_i = _coconut_sentinel  #170 (line in Coconut source)
                        _coconut_match_set_name_walked = _coconut_sentinel  #170 (line in Coconut source)
                        seen = _coconut_sentinel  #170 (line in Coconut source)
                        i = _coconut_sentinel  #170 (line in Coconut source)
                        walked = _coconut_sentinel  #170 (line in Coconut source)
                    if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("seen" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("i" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("walked" in _coconut_match_kwargs)):  #170 (line in Coconut source)
                        _coconut_match_temp_23 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("seen")  #170 (line in Coconut source)
                        _coconut_match_temp_24 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("i")  #170 (line in Coconut source)
                        _coconut_match_temp_25 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("walked")  #170 (line in Coconut source)
                        _coconut_match_set_name_seen = _coconut_match_temp_23  #170 (line in Coconut source)
                        _coconut_match_set_name_i = _coconut_match_temp_24  #170 (line in Coconut source)
                        _coconut_match_set_name_walked = _coconut_match_temp_25  #170 (line in Coconut source)
                        if not _coconut_match_kwargs:  #170 (line in Coconut source)
                            _coconut_match_check_3 = True  #170 (line in Coconut source)
                    if _coconut_match_check_3:  #170 (line in Coconut source)
                        seen = _coconut_match_set_name_seen  #170 (line in Coconut source)
                        i = _coconut_match_set_name_i  #170 (line in Coconut source)
                        walked = _coconut_match_set_name_walked  #170 (line in Coconut source)

                        try:  #170 (line in Coconut source)
                            _coconut_tre_check_0 = walk is _coconut_recursive_func_0  #170 (line in Coconut source)
                        except _coconut.NameError:  #170 (line in Coconut source)
                            _coconut_tre_check_0 = False  #170 (line in Coconut source)
                        if _coconut_tre_check_0:  #170 (line in Coconut source)
                            (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(seen, step(i), (*walked, i))  #170 (line in Coconut source)
                            continue  #170 (line in Coconut source)
                        else:  #170 (line in Coconut source)
                            return _coconut_tail_call_of(walk)(seen, step(i), (*walked, i))  #170 (line in Coconut source)



                if _coconut_match_check_3 is False:  #166 (line in Coconut source)
                    raise _coconut_FunctionMatchError('case def walk:', _coconut_match_args, _coconut_match_kwargs)  #166 (line in Coconut source)
                return None  #166 (line in Coconut source)

        _coconut_recursive_func_0 = walk  #166 (line in Coconut source)



    def visit(state: T.Any, i: int) -> T.Any:  #172 (line in Coconut source)
        seen, parts = state  #173 (line in Coconut source)
        walked = walk(seen, i, ())  #174 (line in Coconut source)
        return (seen | frozenset(walked), parts + _split_parts(step, list(walked)))  #175 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(visit, None, lambda: {"T": lambda: T, "int": lambda: int})  #172 (line in Coconut source)


    return reduce(visit, range(n), (frozenset(), []))[1]  #177 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(orbits)  #159 (line in Coconut source)


def _split_parts(step: _coconut.typing.Callable[[int], int], walked: T.List[int]) -> T.List[GraphPart[int]]:  #180 (line in Coconut source)
    if not walked:  #181 (line in Coconut source)
        return []  #182 (line in Coconut source)
    next_one = step(walked[-1])  #183 (line in Coconut source)
    start = walked.index(next_one) if next_one in walked else len(walked)  #184 (line in Coconut source)
    return [  #185 (line in Coconut source)
        *([Hair([*walked[:start], next_one]),] if start else []),  #186 (line in Coconut source)
        *([Cycle(walked[start:]),] if start < len(walked) else [])]  #187 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_split_parts)  #180 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #191 (line in Coconut source)

def mkGraph(func: _coconut.typing.Callable[[int], int], xs: _coconut.typing.Sequence[_coconut_typevar_A_1]) -> T.List[GraphPart[_coconut_typevar_A_1]]:  #191 (line in Coconut source)
    """
    mkGraph :: (Int -> Int) -> [a] -> [GraphPart a]
    -- with other values for the numbers
    """  #195 (line in Coconut source)
    return [part.__fmap__(lambda i: xs[i]) for part in orbits(func, len(xs))]  #196 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkGraph)  #191 (line in Coconut source)


class _coconut_union_StarOpts(_coconut.union_base):  #199 (line in Coconut source)
    """
    data StarOpts
    -- which vertex comes after each one, or how many further on it is
    """  #203 (line in Coconut source)
    __slots__ = ()  #199 (line in Coconut source)
    if TYPE_CHECKING:  #199 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[StarFun], _coconut.typing.Type[StarSkip]], ...]]'  #199 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_StarOpts]]'  #199 (line in Coconut source)
    else:  #199 (line in Coconut source)
        _coconut_union_variants = ('StarFun', 'StarSkip')  #199 (line in Coconut source)
_coconut.class_named(_coconut_py_str('StarOpts'))(_coconut_union_StarOpts)  #199 (line in Coconut source)
class StarFun(_coconut_union_StarOpts, _coconut.typing.NamedTuple("StarFun", [("func", '_coconut.typing.Callable[[int], int]')]), _coconut.union_variant):  #204 (line in Coconut source)
    __slots__ = ()  #204 (line in Coconut source)
    _coconut_is_data = True  #204 (line in Coconut source)
    __match_args__ = ('func',)  #204 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #204 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #204 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #204 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #204 (line in Coconut source)
    def __eq__(self, other):  #204 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #204 (line in Coconut source)
    def __hash__(self):  #204 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #204 (line in Coconut source)
    if not TYPE_CHECKING:  #204 (line in Coconut source)
        func: _coconut.typing.Callable[[int], int]  #204 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #204 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #204 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #204 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #204 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #204 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (func,) = _coconut.data_field_getters(1)  #204 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #204 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('func',))  #204 (line in Coconut source)
class StarSkip(_coconut_union_StarOpts, _coconut.typing.NamedTuple("StarSkip", [("skip", 'int')]), _coconut.union_variant):  #205 (line in Coconut source)
    __slots__ = ()  #205 (line in Coconut source)
    _coconut_is_data = True  #205 (line in Coconut source)
    __match_args__ = ('skip',)  #205 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #205 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #205 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #205 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #205 (line in Coconut source)
    def __eq__(self, other):  #205 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #205 (line in Coconut source)
    def __hash__(self):  #205 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #205 (line in Coconut source)
    if not TYPE_CHECKING:  #205 (line in Coconut source)
        skip: int  #205 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #205 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #205 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #205 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #205 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #205 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (skip,) = _coconut.data_field_getters(1)  #205 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #205 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('skip',))  #205 (line in Coconut source)


if TYPE_CHECKING:  #199 (line in Coconut source)
    StarOpts = StarFun | StarSkip  #199 (line in Coconut source)
else:  #199 (line in Coconut source)
    _coconut_union_StarOpts.__union_variants__ = (StarFun, StarSkip)  #199 (line in Coconut source)
    _coconut_union_StarOpts.__union__ = _coconut_union_StarOpts  #199 (line in Coconut source)
    StarOpts = _coconut_union_StarOpts  #199 (line in Coconut source)

@_coconut_tco  #208 (line in Coconut source)
def star(opts: StarOpts, points: T.Any) -> Path:  #208 (line in Coconut source)
    """
    star :: StarOpts -> [Point V2 n] -> Path V2 n
    -- the points may also be a polygon
    """  #212 (line in Coconut source)
    func = opts.func if (isinstance)(opts, StarFun) else lambda i: i + opts.skip  #213 (line in Coconut source)
    return _coconut_tail_call_of(Path)(tuple(  #214 (line in Coconut source)
        (at(closeTrail(trail) if (isinstance)(part, Cycle) else trail, part.items[0])  #215 (line in Coconut source)
        for part, trail in ((part, trailFromVertices(part.items)) for part in mkGraph(func, list(toPoints(points)))))))  #216 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(star)  #208 (line in Coconut source)


__all__ = [  #220 (line in Coconut source)
    "PolyType",  #221 (line in Coconut source)
    "PolyPolar",  #222 (line in Coconut source)
    "PolySides",  #223 (line in Coconut source)
    "PolyRegular",  #224 (line in Coconut source)
    "PolyOrientation",  #225 (line in Coconut source)
    "NoOrient",  #226 (line in Coconut source)
    "OrientH",  #227 (line in Coconut source)
    "OrientV",  #228 (line in Coconut source)
    "OrientTo",  #229 (line in Coconut source)
    "PolygonOpts",  #230 (line in Coconut source)
    "polyType",  #231 (line in Coconut source)
    "polyOrient",  #232 (line in Coconut source)
    "polyCenter",  #233 (line in Coconut source)
    "polyTrail",  #234 (line in Coconut source)
    "polygon",  #235 (line in Coconut source)
    "orient",  #236 (line in Coconut source)
    "GraphPart",  #237 (line in Coconut source)
    "Cycle",  #238 (line in Coconut source)
    "Hair",  #239 (line in Coconut source)
    "orbits",  #240 (line in Coconut source)
    "mkGraph",  #241 (line in Coconut source)
    "StarOpts",  #242 (line in Coconut source)
    "StarFun",  #243 (line in Coconut source)
    "StarSkip",  #244 (line in Coconut source)
    "star"]  #245 (line in Coconut source)
