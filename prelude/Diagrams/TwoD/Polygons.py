#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xb4e56166

# Compiled with Coconut version 3.4.0-post_dev75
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



if TYPE_CHECKING:  #10 (line in Coconut source)
    import typing as T  #10 (line in Coconut source)
else:  #10 (line in Coconut source)
    try:  #10 (line in Coconut source)
        T = _coconut.typing  #10 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #10 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #10 (line in Coconut source)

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
if not TYPE_CHECKING: _coconut_union_PolyType = _coconut.class_named(_coconut_py_str('PolyType'))(_coconut_union_PolyType)  #36 (line in Coconut source)
class PolyPolar(_coconut_union_PolyType, _coconut.NamedTuple("PolyPolar", [("angles", '_coconut.typing.Iterable[Angle]'), ("radii", '_coconut.typing.Iterable[float]')]), _coconut.union_variant):  #43 (line in Coconut source)
    __slots__ = ()  #43 (line in Coconut source)
    _coconut_is_data = True  #43 (line in Coconut source)
    __match_args__ = ('angles', 'radii')  #43 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #43 (line in Coconut source)
    def __eq__(self, other):  #43 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #43 (line in Coconut source)
    def __hash__(self):  #43 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #43 (line in Coconut source)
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
class PolySides(_coconut_union_PolyType, _coconut.NamedTuple("PolySides", [("angles", '_coconut.typing.Iterable[Angle]'), ("sides", '_coconut.typing.Iterable[float]')]), _coconut.union_variant):  #44 (line in Coconut source)
    __slots__ = ()  #44 (line in Coconut source)
    _coconut_is_data = True  #44 (line in Coconut source)
    __match_args__ = ('angles', 'sides')  #44 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #44 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #44 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #44 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #44 (line in Coconut source)
    def __eq__(self, other):  #44 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #44 (line in Coconut source)
    def __hash__(self):  #44 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #44 (line in Coconut source)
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
class PolyRegular(_coconut_union_PolyType, _coconut.NamedTuple("PolyRegular", [("sides", 'int'), ("radius", 'float')]), _coconut.union_variant):  #45 (line in Coconut source)
    __slots__ = ()  #45 (line in Coconut source)
    _coconut_is_data = True  #45 (line in Coconut source)
    __match_args__ = ('sides', 'radius')  #45 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #45 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #45 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #45 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #45 (line in Coconut source)
    def __eq__(self, other):  #45 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #45 (line in Coconut source)
    def __hash__(self):  #45 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #45 (line in Coconut source)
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
if not TYPE_CHECKING: _coconut_union_PolyOrientation = _coconut.class_named(_coconut_py_str('PolyOrientation'))(_coconut_union_PolyOrientation)  #48 (line in Coconut source)
class NoOrient(_coconut_union_PolyOrientation, _coconut.collections.namedtuple("NoOrient", ()), _coconut.union_variant):  #55 (line in Coconut source)
    __slots__ = ()  #55 (line in Coconut source)
    _coconut_is_data = True  #55 (line in Coconut source)
    __match_args__ = ()  #55 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #55 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #55 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #55 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #55 (line in Coconut source)
    def __eq__(self, other):  #55 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #55 (line in Coconut source)
    def __hash__(self):  #55 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #55 (line in Coconut source)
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
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #56 (line in Coconut source)
    def __hash__(self):  #56 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #56 (line in Coconut source)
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
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #57 (line in Coconut source)
    def __hash__(self):  #57 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #57 (line in Coconut source)
    if not TYPE_CHECKING:  #57 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #57 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #57 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #57 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #57 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #57 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #57 (line in Coconut source)

class OrientTo(_coconut_union_PolyOrientation, _coconut.NamedTuple("OrientTo", [("vector", 'Vector')]), _coconut.union_variant):  #58 (line in Coconut source)
    __slots__ = ()  #58 (line in Coconut source)
    _coconut_is_data = True  #58 (line in Coconut source)
    __match_args__ = ('vector',)  #58 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #58 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #58 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #58 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #58 (line in Coconut source)
    def __eq__(self, other):  #58 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #58 (line in Coconut source)
    def __hash__(self):  #58 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #58 (line in Coconut source)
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

class PolygonOpts(_coconut.NamedTuple("PolygonOpts", [("polyType", 'PolyType'), ("polyOrient", 'PolyOrientation'), ("polyCenter", 'Point')])):  #61 (line in Coconut source)
    """
    data PolygonOpts n = PolygonOpts {_polyType, _polyOrient, _polyCenter}
    """  #68 (line in Coconut source)


    #: polyType :: Lens' (PolygonOpts n) (PolyType n)
    __slots__ = ()  #61 (line in Coconut source)
    _coconut_is_data = True  #61 (line in Coconut source)
    __match_args__ = ('polyType', 'polyOrient', 'polyCenter')  #61 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #61 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #61 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #61 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #61 (line in Coconut source)
    def __eq__(self, other):  #61 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #61 (line in Coconut source)
    def __hash__(self):  #61 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #61 (line in Coconut source)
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
        polyType: PolyType=PolyRegular(5, 1),  #62 (line in Coconut source)
        polyOrient: PolyOrientation=OrientH(),  #63 (line in Coconut source)
        polyCenter: Point=origin):  #64 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (polyType, polyOrient, polyCenter))  #61 (line in Coconut source)
    if not TYPE_CHECKING:  #61 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2]}  #61 (line in Coconut source)
        _field_defaults = {"polyType": __new__.__defaults__[0], "polyOrient": __new__.__defaults__[1], "polyCenter": __new__.__defaults__[2]}  #61 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('polyType', 'polyOrient', 'polyCenter'))  #61 (line in Coconut source)

polyType = lens(((lambda _coconut_obj: _coconut_obj.polyType) if TYPE_CHECKING else _coconut.operator.attrgetter("polyType")), lambda opts, x: opts._replace(polyType=x))  #72 (line in Coconut source)

#: polyOrient :: Lens' (PolygonOpts n) (PolyOrientation n)
polyOrient = lens(((lambda _coconut_obj: _coconut_obj.polyOrient) if TYPE_CHECKING else _coconut.operator.attrgetter("polyOrient")), lambda opts, x: opts._replace(polyOrient=x))  #75 (line in Coconut source)

#: polyCenter :: Lens' (PolygonOpts n) (Point V2 n)
#: -- (which nothing uses, in Haskell either)
polyCenter = lens(((lambda _coconut_obj: _coconut_obj.polyCenter) if TYPE_CHECKING else _coconut.operator.attrgetter("polyCenter")), lambda opts, x: opts._replace(polyCenter=x))  #79 (line in Coconut source)


if TYPE_CHECKING:  #82 (line in Coconut source)
    @_coconut_tco  #82 (line in Coconut source)
    def _poly_trail(kind: PolyType) -> Located[Trail]:  #82 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #82 (line in Coconut source)
            if _coconut.isinstance(kind, PolyPolar) or _coconut.isinstance(kind, PolySides) or _coconut.isinstance(kind, PolyRegular):  #82 (line in Coconut source)
                pass  #82 (line in Coconut source)
            else:  #82 (line in Coconut source)
                _coconut.match_must_be_total(kind)  #82 (line in Coconut source)
        if _coconut.isinstance(kind, PolyPolar):  #84 (line in Coconut source)
            _coconut_case_angles_0 = kind.angles  #84 (line in Coconut source)
            radii = kind.radii  #84 (line in Coconut source)
            _coconut_case_turns_0 = scan((_coconut.operator.add), (a.radians for a in _coconut_case_angles_0), 0.0)  #85 (line in Coconut source)
            points = [  #86 (line in Coconut source)
                P(V2(r * _math.cos(a), r * _math.sin(a))) for a, r in zip(_coconut_case_turns_0, radii)]  #87 (line in Coconut source)
            return (  #89 (line in Coconut source)
                at(closeTrail(trailFromVertices(points)), points[0])  #90 (line in Coconut source)
                if points  #91 (line in Coconut source)
                else at(emptyTrail, origin))  #92 (line in Coconut source)
        if _coconut.isinstance(kind, PolySides):  #94 (line in Coconut source)
            _coconut_case_angles_1 = kind.angles  #94 (line in Coconut source)
            sides = kind.sides  #94 (line in Coconut source)
            _coconut_case_turns_1 = scan((_coconut.operator.add), (a.radians for a in _coconut_case_angles_1), 0.0)  #95 (line in Coconut source)
            offsets = [V2(-s * _math.sin(a), s * _math.cos(a)) for a, s in zip(_coconut_case_turns_1, sides)]  #96 (line in Coconut source)
            trail = closeTrail(trailFromOffsets(offsets))  #97 (line in Coconut source)
            middle = centroid((P(v) for v in scan((_coconut.operator.add), offsets, V2(0, 0)))).unP  #98 (line in Coconut source)
            return at(trail, P(-middle))  #99 (line in Coconut source)
        if _coconut.isinstance(kind, PolyRegular):  #100 (line in Coconut source)
            n = kind.sides  #100 (line in Coconut source)
            _coconut_case_r_0 = kind.radius  #100 (line in Coconut source)
            return _poly_trail(PolyPolar([fullTurn / n,] * (n - 1), [_coconut_case_r_0,] * n))  #100 (line in Coconut source)


        raise _coconut.NotImplementedError  #82 (line in Coconut source)
else:  #82 (line in Coconut source)
    @_coconut_tco  #82 (line in Coconut source)
    @_coconut_match_params('1 kind', {"kind": 'PolyType', "return": 'Located[Trail]'})  #82 (line in Coconut source)
    def _poly_trail(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #82 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #82 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #82 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #82 (line in Coconut source)
        if not _coconut_match_check_0:  #84 (line in Coconut source)
            if _coconut_match_args_len == 1:  #84 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #84 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, PolyPolar):  #84 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is PolyPolar and _coconut.len(_coconut_match_temp_0) == 2 else _coconut_match_data_fields(_coconut_match_temp_0, PolyPolar, 'PolyPolar', 2)  #84 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #84 (line in Coconut source)
                        _coconut_match_set_name_angles = _coconut_match_temp_1[0]  #84 (line in Coconut source)
                        _coconut_match_set_name_radii = _coconut_match_temp_1[1]  #84 (line in Coconut source)
                        if not _coconut_match_kwargs:  #84 (line in Coconut source)
                            _coconut_match_check_0 = True  #84 (line in Coconut source)
            if _coconut_match_check_0:  #84 (line in Coconut source)
                angles = _coconut_match_set_name_angles  #84 (line in Coconut source)
                radii = _coconut_match_set_name_radii  #84 (line in Coconut source)

                turns = scan((_coconut.operator.add), (a.radians for a in angles), 0.0)  #85 (line in Coconut source)
                points = [  #86 (line in Coconut source)
                    P(V2(r * _math.cos(a), r * _math.sin(a))) for a, r in zip(turns, radii)]  #87 (line in Coconut source)
                if points:  #91 (line in Coconut source)
                    return _coconut_tail_call_of(at)(closeTrail(trailFromVertices(points)), points[0])  #90 (line in Coconut source)
                return _coconut_tail_call_of(at)(emptyTrail, origin)  #92 (line in Coconut source)

        if not _coconut_match_check_0:  #94 (line in Coconut source)
            if _coconut_match_args_len == 1:  #94 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #94 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, PolySides):  #94 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_temp_2 if _coconut_type(_coconut_match_temp_2) is PolySides and _coconut.len(_coconut_match_temp_2) == 2 else _coconut_match_data_fields(_coconut_match_temp_2, PolySides, 'PolySides', 2)  #94 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #94 (line in Coconut source)
                        _coconut_match_set_name_angles = _coconut_match_temp_3[0]  #94 (line in Coconut source)
                        _coconut_match_set_name_sides = _coconut_match_temp_3[1]  #94 (line in Coconut source)
                        if not _coconut_match_kwargs:  #94 (line in Coconut source)
                            _coconut_match_check_0 = True  #94 (line in Coconut source)
            if _coconut_match_check_0:  #94 (line in Coconut source)
                angles = _coconut_match_set_name_angles  #94 (line in Coconut source)
                sides = _coconut_match_set_name_sides  #94 (line in Coconut source)

                turns = scan((_coconut.operator.add), (a.radians for a in angles), 0.0)  #95 (line in Coconut source)
                offsets = [V2(-s * _math.sin(a), s * _math.cos(a)) for a, s in zip(turns, sides)]  #96 (line in Coconut source)
                trail = closeTrail(trailFromOffsets(offsets))  #97 (line in Coconut source)
                middle = centroid((P(v) for v in scan((_coconut.operator.add), offsets, V2(0, 0)))).unP  #98 (line in Coconut source)
                return _coconut_tail_call_of(at)(trail, P(-middle))  #99 (line in Coconut source)

        if not _coconut_match_check_0:  #100 (line in Coconut source)
            if _coconut_match_args_len == 1:  #100 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0]  #100 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, PolyRegular):  #100 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_temp_4 if _coconut_type(_coconut_match_temp_4) is PolyRegular and _coconut.len(_coconut_match_temp_4) == 2 else _coconut_match_data_fields(_coconut_match_temp_4, PolyRegular, 'PolyRegular', 2)  #100 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #100 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_5[0]  #100 (line in Coconut source)
                        _coconut_match_set_name_r = _coconut_match_temp_5[1]  #100 (line in Coconut source)
                        if not _coconut_match_kwargs:  #100 (line in Coconut source)
                            _coconut_match_check_0 = True  #100 (line in Coconut source)
            if _coconut_match_check_0:  #100 (line in Coconut source)
                n = _coconut_match_set_name_n  #100 (line in Coconut source)
                r = _coconut_match_set_name_r  #100 (line in Coconut source)

                return _coconut_tail_call_of(_poly_trail)(PolyPolar([fullTurn / n,] * (n - 1), [r,] * n))  #100 (line in Coconut source)



        if _coconut_match_check_0 is False:  #82 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _poly_trail', _coconut_match_args, _coconut_match_kwargs)  #82 (line in Coconut source)




if TYPE_CHECKING:  #103 (line in Coconut source)
    def _toward(orientation: PolyOrientation) -> _coconut.typing.Optional[((_coconut.typing.Tuple[float, float]))]:  #103 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #103 (line in Coconut source)
            if _coconut.isinstance(orientation, NoOrient) or _coconut.isinstance(orientation, OrientH) or _coconut.isinstance(orientation, OrientV) or _coconut.isinstance(orientation, OrientTo):  #103 (line in Coconut source)
                pass  #103 (line in Coconut source)
            else:  #103 (line in Coconut source)
                _coconut.match_must_be_total(orientation)  #103 (line in Coconut source)
        if _coconut.isinstance(orientation, NoOrient):  #105 (line in Coconut source)
            return None  #105 (line in Coconut source)
        if _coconut.isinstance(orientation, OrientH):  #106 (line in Coconut source)
            return (0, -1)  #106 (line in Coconut source)
        if _coconut.isinstance(orientation, OrientV):  #107 (line in Coconut source)
            return (1, 0)  #107 (line in Coconut source)
        if _coconut.isinstance(orientation, OrientTo):  #108 (line in Coconut source)
            v = orientation.vector  #108 (line in Coconut source)
            return (v.x, v.y)  #108 (line in Coconut source)


        raise _coconut.NotImplementedError  #103 (line in Coconut source)
else:  #103 (line in Coconut source)
    @_coconut_match_params('1 orientation', {"orientation": 'PolyOrientation', "return": '_coconut.typing.Optional[((_coconut.typing.Tuple[float, float]))]'})  #103 (line in Coconut source)
    def _toward(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #103 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #103 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #103 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #103 (line in Coconut source)
        if not _coconut_match_check_1:  #105 (line in Coconut source)
            if _coconut_match_args_len == 1:  #105 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #105 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, NoOrient):  #105 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_temp_6 if _coconut_type(_coconut_match_temp_6) is NoOrient and _coconut.len(_coconut_match_temp_6) == 0 else _coconut_match_data_fields(_coconut_match_temp_6, NoOrient, 'NoOrient', 0)  #105 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #105 (line in Coconut source)
                        if not _coconut_match_kwargs:  #105 (line in Coconut source)
                            _coconut_match_check_1 = True  #105 (line in Coconut source)
            if _coconut_match_check_1:  #105 (line in Coconut source)

                return None  #105 (line in Coconut source)

        if not _coconut_match_check_1:  #106 (line in Coconut source)
            if _coconut_match_args_len == 1:  #106 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0]  #106 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, OrientH):  #106 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_temp_8 if _coconut_type(_coconut_match_temp_8) is OrientH and _coconut.len(_coconut_match_temp_8) == 0 else _coconut_match_data_fields(_coconut_match_temp_8, OrientH, 'OrientH', 0)  #106 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #106 (line in Coconut source)
                        if not _coconut_match_kwargs:  #106 (line in Coconut source)
                            _coconut_match_check_1 = True  #106 (line in Coconut source)
            if _coconut_match_check_1:  #106 (line in Coconut source)

                return (0, -1)  #106 (line in Coconut source)

        if not _coconut_match_check_1:  #107 (line in Coconut source)
            if _coconut_match_args_len == 1:  #107 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0]  #107 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_10, OrientV):  #107 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_temp_10 if _coconut_type(_coconut_match_temp_10) is OrientV and _coconut.len(_coconut_match_temp_10) == 0 else _coconut_match_data_fields(_coconut_match_temp_10, OrientV, 'OrientV', 0)  #107 (line in Coconut source)
                    if _coconut_match_temp_11 is not None:  #107 (line in Coconut source)
                        if not _coconut_match_kwargs:  #107 (line in Coconut source)
                            _coconut_match_check_1 = True  #107 (line in Coconut source)
            if _coconut_match_check_1:  #107 (line in Coconut source)

                return (1, 0)  #107 (line in Coconut source)

        if not _coconut_match_check_1:  #108 (line in Coconut source)
            if _coconut_match_args_len == 1:  #108 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0]  #108 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_12, OrientTo):  #108 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_temp_12 if _coconut_type(_coconut_match_temp_12) is OrientTo and _coconut.len(_coconut_match_temp_12) == 1 else _coconut_match_data_fields(_coconut_match_temp_12, OrientTo, 'OrientTo', 1)  #108 (line in Coconut source)
                    if _coconut_match_temp_13 is not None:  #108 (line in Coconut source)
                        _coconut_match_set_name_v = _coconut_match_temp_13[0]  #108 (line in Coconut source)
                        if not _coconut_match_kwargs:  #108 (line in Coconut source)
                            _coconut_match_check_1 = True  #108 (line in Coconut source)
            if _coconut_match_check_1:  #108 (line in Coconut source)
                v = _coconut_match_set_name_v  #108 (line in Coconut source)

                return (v.x, v.y)  #108 (line in Coconut source)



        if _coconut_match_check_1 is False:  #103 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _toward', _coconut_match_args, _coconut_match_kwargs)  #103 (line in Coconut source)




@_coconut_tco  #111 (line in Coconut source)
def polyTrail(opts: PolygonOpts) -> Located[Trail]:  #111 (line in Coconut source)
    """
    polyTrail :: PolygonOpts n -> Located (Trail V2 n)
    """  #114 (line in Coconut source)
    trail = _poly_trail(opts.polyType)  #115 (line in Coconut source)
    toward = _toward(opts.polyOrient)  #116 (line in Coconut source)
    if toward is None:  #117 (line in Coconut source)
        return trail  #117 (line in Coconut source)
    return _coconut_tail_call_of(trail.__transform__)(orient(V2(*toward), trail))  #117 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(polyTrail)  #111 (line in Coconut source)


@_coconut_tco  #120 (line in Coconut source)
def polygon(opts: PolygonOpts) -> QDiagram:  #120 (line in Coconut source)
    """
    polygon :: TrailLike t => PolygonOpts n -> t
    """  #123 (line in Coconut source)
    return _coconut_tail_call_of(trailLike)(polyTrail(opts))  #124 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(polygon)  #120 (line in Coconut source)


@_coconut_tco  #127 (line in Coconut source)
def orient(v: Vector, trail: T.Any) -> Transformation:  #127 (line in Coconut source)
    """
    orient :: V2 n -> Located (Trail V2 n) -> Transformation V2 n
    -- the least that a polygon can be turned for the side that's furthest in
    --  the direction of v to be at a right angle to it
    """  #132 (line in Coconut source)
    points = [p.unP for p in trailVertices(trail)]  #133 (line in Coconut source)
    if len(points) < 2:  #134 (line in Coconut source)
        return identity  #135 (line in Coconut source)
    along = lambda p: p.x * v.x + p.y * v.y  #136 (line in Coconut source)
    index = max(range(len(points)), key=lambda i: along(points[i]))  #137 (line in Coconut source)
    there, toward = points[index], _math.atan2(v.y, v.x)  #138 (line in Coconut source)

    def turned(other: Vector) -> float:  #140 (line in Coconut source)
        # how far this side is from being at a right angle to v, either way
        side = _math.atan2(other.y - there.y, other.x - there.x)  #142 (line in Coconut source)
        away = (toward - side + _math.pi) % _math.tau - _math.pi  #143 (line in Coconut source)
        return away - _math.copysign(_math.pi / 2, away)  #144 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(turned, None, lambda: {"Vector": lambda: Vector, "float": lambda: float})  #140 (line in Coconut source)


    return _coconut_tail_call_of(rotation)(  #146 (line in Coconut source)
        Angle(  #147 (line in Coconut source)
            min(  #148 (line in Coconut source)
                (turned(points[index - 1]), turned(points[(index + 1) % len(points)])),  #149 (line in Coconut source)
                key=abs)))  #150 (line in Coconut source)


# stars:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(orient)  #127 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #159 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #168 (line in Coconut source)
if TYPE_CHECKING: _coconut_union_type_GraphPart: 'GraphPart[_coconut.typing.Any]'  #159 (line in Coconut source)
class _coconut_union_GraphPart(_coconut.union_base, _coconut.typing.Generic[_coconut_typevar_A_0]):  #159 (line in Coconut source)
    """
    data GraphPart a = Cycle [a] | Hair [a]
    -- of the graph of a function: values that lead back to the first one, or
    --  into another part
    """  #164 (line in Coconut source)
    __slots__ = ()  #159 (line in Coconut source)
    if TYPE_CHECKING:  #159 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_GraphPart[_coconut.typing.Any]], ...]]'  #159 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_GraphPart[_coconut.typing.Any]]]'  #159 (line in Coconut source)
    else:  #159 (line in Coconut source)
        _coconut_union_variants = ('Cycle', 'Hair')  #159 (line in Coconut source)

    if TYPE_CHECKING:  #168 (line in Coconut source)
        def __fmap__(self: _coconut.typing.Union[Cycle[_coconut_typevar_A_0], Hair[_coconut_typevar_A_0]], func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_0]) -> GraphPart[_coconut_typevar_B_0]:  # pyright: ignore[reportGeneralTypeIssues]  #168 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #168 (line in Coconut source)
                if _coconut.isinstance(self, Cycle) or _coconut.isinstance(self, Hair):  #168 (line in Coconut source)
                    pass  #168 (line in Coconut source)
                else:  #168 (line in Coconut source)
                    _coconut.match_must_be_total(self)  #168 (line in Coconut source)
            if _coconut.isinstance(self, Cycle):  #170 (line in Coconut source)
                _coconut_case_xs_0 = self.items  #170 (line in Coconut source)
                return Cycle(list(map(func, _coconut_case_xs_0)))  #170 (line in Coconut source)
            if _coconut.isinstance(self, Hair):  #171 (line in Coconut source)
                _coconut_case_xs_1 = self.items  #171 (line in Coconut source)
                return Hair(list(map(func, _coconut_case_xs_1)))  #171 (line in Coconut source)


            raise _coconut.NotImplementedError  #168 (line in Coconut source)
    else:  #168 (line in Coconut source)
        @_coconut_match_params('1 self, func')  #168 (line in Coconut source)
        def __fmap__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #168 (line in Coconut source)

            _coconut_match_check_2 = False  # type: _coconut.bool  #168 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #168 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #168 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #168 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #168 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #168 (line in Coconut source)
            if not _coconut_match_check_2:  #170 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #170 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #170 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_args[0]  #170 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #170 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_14, Cycle):  #170 (line in Coconut source)
                        _coconut_match_temp_16 = _coconut_match_temp_14 if _coconut_type(_coconut_match_temp_14) is Cycle and _coconut.len(_coconut_match_temp_14) == 1 else _coconut_match_data_fields(_coconut_match_temp_14, Cycle, 'Cycle', 1)  #170 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_15  #170 (line in Coconut source)
                        if _coconut_match_temp_16 is not None:  #170 (line in Coconut source)
                            _coconut_match_set_name_xs = _coconut_match_temp_16[0]  #170 (line in Coconut source)
                            if not _coconut_match_kwargs:  #170 (line in Coconut source)
                                _coconut_match_check_2 = True  #170 (line in Coconut source)
                if _coconut_match_check_2:  #170 (line in Coconut source)
                    xs = _coconut_match_set_name_xs  #170 (line in Coconut source)
                    func = _coconut_match_set_name_func  #170 (line in Coconut source)

                    return Cycle(list(map(func, xs)))  #170 (line in Coconut source)

            if not _coconut_match_check_2:  #171 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #171 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #171 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_args[0]  #171 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #171 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_17, Hair):  #171 (line in Coconut source)
                        _coconut_match_temp_19 = _coconut_match_temp_17 if _coconut_type(_coconut_match_temp_17) is Hair and _coconut.len(_coconut_match_temp_17) == 1 else _coconut_match_data_fields(_coconut_match_temp_17, Hair, 'Hair', 1)  #171 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_18  #171 (line in Coconut source)
                        if _coconut_match_temp_19 is not None:  #171 (line in Coconut source)
                            _coconut_match_set_name_xs = _coconut_match_temp_19[0]  #171 (line in Coconut source)
                            if not _coconut_match_kwargs:  #171 (line in Coconut source)
                                _coconut_match_check_2 = True  #171 (line in Coconut source)
                if _coconut_match_check_2:  #171 (line in Coconut source)
                    xs = _coconut_match_set_name_xs  #171 (line in Coconut source)
                    func = _coconut_match_set_name_func  #171 (line in Coconut source)

                    return Hair(list(map(func, xs)))  #171 (line in Coconut source)



            if _coconut_match_check_2 is False:  #168 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __fmap__[B]', _coconut_match_args, _coconut_match_kwargs)  #168 (line in Coconut source)




    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #159 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_GraphPart = _coconut.class_named(_coconut_py_str('GraphPart'))(_coconut_union_GraphPart)  #159 (line in Coconut source)
if TYPE_CHECKING:  #165 (line in Coconut source)
    class _coconut_data_fields_Cycle(_coconut.typing.Tuple['T.List[_coconut_typevar_A_0]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #165 (line in Coconut source)
        __match_args__ = ('items',)  #165 (line in Coconut source)
        def __new__(cls, items: 'T.List[_coconut_typevar_A_0]'):  #165 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #165 (line in Coconut source)
        @_coconut.property  #165 (line in Coconut source)
        def items(self) -> 'T.List[_coconut_typevar_A_0]':  #165 (line in Coconut source)
            raise _coconut.NotImplementedError()  #165 (line in Coconut source)
else:  #165 (line in Coconut source)
    class _coconut_data_fields_Cycle(_coconut.NamedTuple("Cycle", [("items", 'T.List[_coconut_typevar_A_0]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #165 (line in Coconut source)
        __slots__ = ()  #165 (line in Coconut source)
class Cycle(_coconut_union_GraphPart[_coconut_typevar_A_0], _coconut_data_fields_Cycle[_coconut_typevar_A_0], _coconut.union_variant):  #165 (line in Coconut source)
    __slots__ = ()  #165 (line in Coconut source)
    _coconut_is_data = True  #165 (line in Coconut source)
    __match_args__ = ('items',)  #165 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #165 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #165 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #165 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #165 (line in Coconut source)
    def __eq__(self, other):  #165 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #165 (line in Coconut source)
    def __hash__(self):  #165 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #165 (line in Coconut source)
    if not TYPE_CHECKING:  #165 (line in Coconut source)
        items: T.List[_coconut_typevar_A_0]  #165 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #165 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #165 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #165 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #165 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #165 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (items,) = _coconut.data_field_getters(1)  #165 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #165 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('items',))  #165 (line in Coconut source)
if TYPE_CHECKING:  #166 (line in Coconut source)
    class _coconut_data_fields_Hair(_coconut.typing.Tuple['T.List[_coconut_typevar_A_0]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #166 (line in Coconut source)
        __match_args__ = ('items',)  #166 (line in Coconut source)
        def __new__(cls, items: 'T.List[_coconut_typevar_A_0]'):  #166 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #166 (line in Coconut source)
        @_coconut.property  #166 (line in Coconut source)
        def items(self) -> 'T.List[_coconut_typevar_A_0]':  #166 (line in Coconut source)
            raise _coconut.NotImplementedError()  #166 (line in Coconut source)
else:  #166 (line in Coconut source)
    class _coconut_data_fields_Hair(_coconut.NamedTuple("Hair", [("items", 'T.List[_coconut_typevar_A_0]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #166 (line in Coconut source)
        __slots__ = ()  #166 (line in Coconut source)
class Hair(_coconut_union_GraphPart[_coconut_typevar_A_0], _coconut_data_fields_Hair[_coconut_typevar_A_0], _coconut.union_variant):  #166 (line in Coconut source)
    __slots__ = ()  #166 (line in Coconut source)
    _coconut_is_data = True  #166 (line in Coconut source)
    __match_args__ = ('items',)  #166 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #166 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #166 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #166 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #166 (line in Coconut source)
    def __eq__(self, other):  #166 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #166 (line in Coconut source)
    def __hash__(self):  #166 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #166 (line in Coconut source)
    if not TYPE_CHECKING:  #166 (line in Coconut source)
        items: T.List[_coconut_typevar_A_0]  #166 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #166 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #166 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #166 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #166 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #166 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (items,) = _coconut.data_field_getters(1)  #166 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #166 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('items',))  #166 (line in Coconut source)
if TYPE_CHECKING:  #159 (line in Coconut source)
    GraphPart = _coconut.typing.Union[Cycle[_coconut_typevar_A_0], Hair[_coconut_typevar_A_0]]  #159 (line in Coconut source)
else:  #159 (line in Coconut source)
    _coconut_union_GraphPart.__union_variants__ = (Cycle, Hair)  #159 (line in Coconut source)
    _coconut_union_GraphPart.__union__ = _coconut_union_GraphPart  #159 (line in Coconut source)
    GraphPart = _coconut_union_GraphPart  #159 (line in Coconut source)

def orbits(func: _coconut.typing.Callable[[int], int], n: int) -> T.List[GraphPart[int]]:  #174 (line in Coconut source)
    """
    orbits :: (Int -> Int) -> Int -> [GraphPart Int]
    -- the parts of the graph of a function on the numbers below n
    """  #178 (line in Coconut source)
    step = lambda i: func(i) % n  #179 (line in Coconut source)

    if TYPE_CHECKING:  #181 (line in Coconut source)
        @_coconut_tco  #181 (line in Coconut source)
        def walk(seen: frozenset[int], i: int, walked: T.Tuple[int, ...]) -> T.Tuple[int, ...]:  #181 (line in Coconut source)
            """What comes after i that hasn't been seen, with everything that has."""  #181 (line in Coconut source)

            if i in seen or i in walked:  #188 (line in Coconut source)
                return walked  #188 (line in Coconut source)
            return walk(seen, step(i), (*walked, i))  #189 (line in Coconut source)

    else:  #181 (line in Coconut source)
        @_coconut_tco  #181 (line in Coconut source)
        @_coconut_match_params('0 seen, i, walked', {"seen": 'frozenset[int]', "i": 'int', "walked": 'T.Tuple[int, ...]', "return": 'T.Tuple[int, ...]'}, closure={"frozenset": lambda: frozenset, "int": lambda: int, "T": lambda: T})  #181 (line in Coconut source)
        def walk(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #181 (line in Coconut source)
            """What comes after i that hasn't been seen, with everything that has."""  #181 (line in Coconut source)
            def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #181 (line in Coconut source)
                return (_coconut_match_args, _coconut_match_kwargs,)  #181 (line in Coconut source)
            while True:  #181 (line in Coconut source)

                _coconut_match_check_3 = False  # type: _coconut.bool  #181 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #181 (line in Coconut source)

                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #181 (line in Coconut source)
                _coconut_match_kwargs_store = _coconut_match_kwargs  #181 (line in Coconut source)
                if not _coconut_match_check_3:  #188 (line in Coconut source)
                    _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #188 (line in Coconut source)
                    if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("seen" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("i" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("walked" in _coconut_match_kwargs)):  #188 (line in Coconut source)
                        _coconut_match_temp_20 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("seen")  #188 (line in Coconut source)
                        _coconut_match_temp_21 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("i")  #188 (line in Coconut source)
                        _coconut_match_temp_22 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("walked")  #188 (line in Coconut source)
                        _coconut_match_set_name_seen = _coconut_match_temp_20  #188 (line in Coconut source)
                        _coconut_match_set_name_i = _coconut_match_temp_21  #188 (line in Coconut source)
                        _coconut_match_set_name_walked = _coconut_match_temp_22  #188 (line in Coconut source)
                        if not _coconut_match_kwargs:  #188 (line in Coconut source)
                            _coconut_match_check_3 = True  #188 (line in Coconut source)
                    if _coconut_match_check_3:  #188 (line in Coconut source)
                        seen = _coconut_match_set_name_seen  #188 (line in Coconut source)
                        i = _coconut_match_set_name_i  #188 (line in Coconut source)
                        walked = _coconut_match_set_name_walked  #188 (line in Coconut source)
                        if i in seen or i in walked:  #188 (line in Coconut source)

                            return walked  #188 (line in Coconut source)
                        else:  #188 (line in Coconut source)
                            _coconut_match_check_3 = False  #188 (line in Coconut source)

                if not _coconut_match_check_3:  #189 (line in Coconut source)
                    _coconut_match_kwargs = _coconut_match_kwargs_store  #189 (line in Coconut source)
                    if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("seen" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("i" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("walked" in _coconut_match_kwargs)):  #189 (line in Coconut source)
                        _coconut_match_temp_23 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("seen")  #189 (line in Coconut source)
                        _coconut_match_temp_24 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("i")  #189 (line in Coconut source)
                        _coconut_match_temp_25 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("walked")  #189 (line in Coconut source)
                        _coconut_match_set_name_seen = _coconut_match_temp_23  #189 (line in Coconut source)
                        _coconut_match_set_name_i = _coconut_match_temp_24  #189 (line in Coconut source)
                        _coconut_match_set_name_walked = _coconut_match_temp_25  #189 (line in Coconut source)
                        if not _coconut_match_kwargs:  #189 (line in Coconut source)
                            _coconut_match_check_3 = True  #189 (line in Coconut source)
                    if _coconut_match_check_3:  #189 (line in Coconut source)
                        seen = _coconut_match_set_name_seen  #189 (line in Coconut source)
                        i = _coconut_match_set_name_i  #189 (line in Coconut source)
                        walked = _coconut_match_set_name_walked  #189 (line in Coconut source)

                        try:  #189 (line in Coconut source)
                            _coconut_tre_check_0 = walk is _coconut_recursive_func_0  #189 (line in Coconut source)
                        except _coconut.NameError:  #189 (line in Coconut source)
                            _coconut_tre_check_0 = False  #189 (line in Coconut source)
                        if not TYPE_CHECKING and _coconut_tre_check_0:  #189 (line in Coconut source)
                            (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(seen, step(i), (*walked, i))  #189 (line in Coconut source)
                            continue  #189 (line in Coconut source)
                        else:  #189 (line in Coconut source)
                            return _coconut_tail_call_of(walk)(seen, step(i), (*walked, i))  #189 (line in Coconut source)



                if _coconut_match_check_3 is False:  #181 (line in Coconut source)
                    raise _coconut_FunctionMatchError('case def walk', _coconut_match_args, _coconut_match_kwargs)  #181 (line in Coconut source)
                return None  #181 (line in Coconut source)

        _coconut_recursive_func_0 = walk  #181 (line in Coconut source)



    def visit(state: T.Any, i: int) -> T.Any:  #191 (line in Coconut source)
        seen, parts = state  #192 (line in Coconut source)
        walked = walk(seen, i, ())  #193 (line in Coconut source)
        return (seen | frozenset(walked), parts + _split_parts(step, list(walked)))  #194 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(visit, None, lambda: {"T": lambda: T, "int": lambda: int})  #191 (line in Coconut source)


    return reduce(visit, range(n), (frozenset(), []))[1]  #196 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(orbits)  #174 (line in Coconut source)


def _split_parts(step: _coconut.typing.Callable[[int], int], walked: T.List[int]) -> T.List[GraphPart[int]]:  #199 (line in Coconut source)
    if not walked:  #200 (line in Coconut source)
        return []  #201 (line in Coconut source)
    next_one = step(walked[-1])  #202 (line in Coconut source)
    start = walked.index(next_one) if next_one in walked else len(walked)  #203 (line in Coconut source)
    return [  #204 (line in Coconut source)
        *([Hair([*walked[:start], next_one]),] if start else []),  #205 (line in Coconut source)
        *([Cycle(walked[start:]),] if start < len(walked) else [])]  #206 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_split_parts)  #199 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #210 (line in Coconut source)

def mkGraph(func: _coconut.typing.Callable[[int], int], xs: _coconut.typing.Sequence[_coconut_typevar_A_1]) -> T.List[GraphPart[_coconut_typevar_A_1]]:  #210 (line in Coconut source)
    """
    mkGraph :: (Int -> Int) -> [a] -> [GraphPart a]
    -- with other values for the numbers
    """  #214 (line in Coconut source)
    return [part.__fmap__(lambda i: xs[i]) for part in orbits(func, len(xs))]  #215 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkGraph)  #210 (line in Coconut source)


class _coconut_union_StarOpts(_coconut.union_base):  #218 (line in Coconut source)
    """
    data StarOpts
    -- which vertex comes after each one, or how many further on it is
    """  #222 (line in Coconut source)
    __slots__ = ()  #218 (line in Coconut source)
    if TYPE_CHECKING:  #218 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[StarFun], _coconut.typing.Type[StarSkip]], ...]]'  #218 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_StarOpts]]'  #218 (line in Coconut source)
    else:  #218 (line in Coconut source)
        _coconut_union_variants = ('StarFun', 'StarSkip')  #218 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_StarOpts = _coconut.class_named(_coconut_py_str('StarOpts'))(_coconut_union_StarOpts)  #218 (line in Coconut source)
class StarFun(_coconut_union_StarOpts, _coconut.NamedTuple("StarFun", [("func", '_coconut.typing.Callable[[int], int]')]), _coconut.union_variant):  #223 (line in Coconut source)
    __slots__ = ()  #223 (line in Coconut source)
    _coconut_is_data = True  #223 (line in Coconut source)
    __match_args__ = ('func',)  #223 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #223 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #223 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #223 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #223 (line in Coconut source)
    def __eq__(self, other):  #223 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #223 (line in Coconut source)
    def __hash__(self):  #223 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #223 (line in Coconut source)
    if not TYPE_CHECKING:  #223 (line in Coconut source)
        func: _coconut.typing.Callable[[int], int]  #223 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #223 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #223 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #223 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #223 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #223 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (func,) = _coconut.data_field_getters(1)  #223 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #223 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('func',))  #223 (line in Coconut source)
class StarSkip(_coconut_union_StarOpts, _coconut.NamedTuple("StarSkip", [("skip", 'int')]), _coconut.union_variant):  #224 (line in Coconut source)
    __slots__ = ()  #224 (line in Coconut source)
    _coconut_is_data = True  #224 (line in Coconut source)
    __match_args__ = ('skip',)  #224 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #224 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #224 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #224 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #224 (line in Coconut source)
    def __eq__(self, other):  #224 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #224 (line in Coconut source)
    def __hash__(self):  #224 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #224 (line in Coconut source)
    if not TYPE_CHECKING:  #224 (line in Coconut source)
        skip: int  #224 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #224 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #224 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #224 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #224 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #224 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (skip,) = _coconut.data_field_getters(1)  #224 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #224 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('skip',))  #224 (line in Coconut source)


if TYPE_CHECKING:  #218 (line in Coconut source)
    StarOpts = StarFun | StarSkip  #218 (line in Coconut source)
else:  #218 (line in Coconut source)
    _coconut_union_StarOpts.__union_variants__ = (StarFun, StarSkip)  #218 (line in Coconut source)
    _coconut_union_StarOpts.__union__ = _coconut_union_StarOpts  #218 (line in Coconut source)
    StarOpts = _coconut_union_StarOpts  #218 (line in Coconut source)

@_coconut_tco  #227 (line in Coconut source)
def star(opts: StarOpts, points: T.Any) -> Path:  #227 (line in Coconut source)
    """
    star :: StarOpts -> [Point V2 n] -> Path V2 n
    -- the points may also be a polygon
    """  #231 (line in Coconut source)
    func = opts.func if (isinstance)(opts, StarFun) else lambda i: i + opts.skip  #232 (line in Coconut source)
    return _coconut_tail_call_of(Path)(tuple(  #233 (line in Coconut source)
        (at(closeTrail(trail) if (isinstance)(part, Cycle) else trail, part.items[0])  #234 (line in Coconut source)
        for part,  #235 (line in Coconut source)
        trail in (  #236 (line in Coconut source)
            (part, trailFromVertices(part.items))  #237 (line in Coconut source)
            for part in mkGraph(func, list(toPoints(points)))))))  #238 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(star)  #227 (line in Coconut source)


__all__ = [  #243 (line in Coconut source)
    "PolyType",  #244 (line in Coconut source)
    "PolyPolar",  #245 (line in Coconut source)
    "PolySides",  #246 (line in Coconut source)
    "PolyRegular",  #247 (line in Coconut source)
    "PolyOrientation",  #248 (line in Coconut source)
    "NoOrient",  #249 (line in Coconut source)
    "OrientH",  #250 (line in Coconut source)
    "OrientV",  #251 (line in Coconut source)
    "OrientTo",  #252 (line in Coconut source)
    "PolygonOpts",  #253 (line in Coconut source)
    "polyType",  #254 (line in Coconut source)
    "polyOrient",  #255 (line in Coconut source)
    "polyCenter",  #256 (line in Coconut source)
    "polyTrail",  #257 (line in Coconut source)
    "polygon",  #258 (line in Coconut source)
    "orient",  #259 (line in Coconut source)
    "GraphPart",  #260 (line in Coconut source)
    "Cycle",  #261 (line in Coconut source)
    "Hair",  #262 (line in Coconut source)
    "orbits",  #263 (line in Coconut source)
    "mkGraph",  #264 (line in Coconut source)
    "StarOpts",  #265 (line in Coconut source)
    "StarFun",  #266 (line in Coconut source)
    "StarSkip",  #267 (line in Coconut source)
    "star"]  #268 (line in Coconut source)
