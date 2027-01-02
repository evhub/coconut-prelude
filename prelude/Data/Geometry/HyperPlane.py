#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xad6ddb43

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Data/Geometry/HyperPlane.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Geometry.HyperPlane: planes in three dimensions, lines in two, and so on, each from
a point and a vector that's perpendicular to it.

    plane = from3Points(Point3(0, 0, 0), Point3(1, 0, 0), Point3(0, 1, 0))
    Point3(5, 5, 5) `onSideUpDown` plane
    # Above()
    Line(Point3(1, 2, 3), Vector3(0, 0, 1)) `intersect` plane
    # Point3(1, 2, 0)
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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



if TYPE_CHECKING:  #12 (line in Coconut source)
    import typing as T  #12 (line in Coconut source)
else:  #12 (line in Coconut source)
    try:  #12 (line in Coconut source)
        T = _coconut.typing  #12 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #12 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #12 (line in Coconut source)

from prelude.Data.Ext import coreOf  #14 (line in Coconut source)
from prelude.Data.Geometry.Internal import Line  #15 (line in Coconut source)
from prelude.Data.Geometry.Internal import Straight  #15 (line in Coconut source)
from prelude.Data.Geometry.Internal import dotted  #15 (line in Coconut source)
from prelude.Data.Geometry.Internal import perpendicularTo  #15 (line in Coconut source)
from prelude.Data.Geometry.Point import Point  #16 (line in Coconut source)
from prelude.Data.Geometry.Point import projectPoint  #16 (line in Coconut source)
from prelude.Data.Geometry.Transformation import Transformation  #17 (line in Coconut source)
from prelude.Data.Geometry.Transformation import _coconut_op_U7c_U2e_U7c  #17 (line in Coconut source)
from prelude.Data.Geometry.Transformation import rotateTo  #17 (line in Coconut source)
from prelude.Data.Geometry.Transformation import transformBy  #17 (line in Coconut source)
from prelude.Data.Geometry.Transformation import translation  #17 (line in Coconut source)
from prelude.Data.Geometry.Vector import V2  #24 (line in Coconut source)
from prelude.Data.Geometry.Vector import cross  #24 (line in Coconut source)
from prelude.Data.Geometry.Vector import isScalarMultipleOf  #24 (line in Coconut source)
from prelude.Data.Geometry.Vector import quotient  #24 (line in Coconut source)
from prelude.Data.Intersection import NoIntersection  #25 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #28 (line in Coconut source)
if TYPE_CHECKING:  #28 (line in Coconut source)
    class _coconut_data_fields_HyperPlane(_coconut.typing.Tuple['Point[_coconut_typevar_A_0]', 'T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #28 (line in Coconut source)
        __match_args__ = ('inPlane', 'normalVec')  #28 (line in Coconut source)
        def __new__(cls, inPlane: 'Point[_coconut_typevar_A_0]', normalVec: 'T.Any'):  #28 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #28 (line in Coconut source)
        @_coconut.property  #28 (line in Coconut source)
        def inPlane(self) -> 'Point[_coconut_typevar_A_0]':  #28 (line in Coconut source)
            raise _coconut.NotImplementedError()  #28 (line in Coconut source)
        @_coconut.property  #28 (line in Coconut source)
        def normalVec(self) -> 'T.Any':  #28 (line in Coconut source)
            raise _coconut.NotImplementedError()  #28 (line in Coconut source)
else:  #28 (line in Coconut source)
    class _coconut_data_fields_HyperPlane(_coconut.NamedTuple("HyperPlane", [("inPlane", 'Point[_coconut_typevar_A_0]'), ("normalVec", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #28 (line in Coconut source)
        __slots__ = ()  #28 (line in Coconut source)
class HyperPlane(_coconut_data_fields_HyperPlane[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #28 (line in Coconut source)
    """
    data HyperPlane d r = HyperPlane { _inPlane :: Point d r, _normalVec :: Vector d r }
    """  #31 (line in Coconut source)

    __slots__ = ()  #28 (line in Coconut source)
    _coconut_is_data = True  #28 (line in Coconut source)
    __match_args__ = ('inPlane', 'normalVec')  #28 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #28 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #28 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #28 (line in Coconut source)
    if not TYPE_CHECKING:  #28 (line in Coconut source)
        inPlane: Point[_coconut_typevar_A_0]  #28 (line in Coconut source)
        normalVec: T.Any  #28 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #28 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #28 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #28 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #28 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #28 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #28 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (inPlane, normalVec,) = _coconut.data_field_getters(2)  #28 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #28 (line in Coconut source)

    @_coconut_tco  #33 (line in Coconut source)
    def __upDown__(self, p: T.Any) -> T.Any:  #33 (line in Coconut source)
        return _coconut_tail_call_of(dotted)(self.normalVec, p - self.inPlane)  #33 (line in Coconut source)


    def __pmap__(self, func: _coconut.typing.Callable[[T.Any], T.Any]) -> HyperPlane[T.Any]:  #35 (line in Coconut source)
        return HyperPlane(  #35 (line in Coconut source)
            func(self.inPlane), func(self.inPlane + self.normalVec) - func(self.inPlane))  #36 (line in Coconut source)


    @_coconut_tco  #39 (line in Coconut source)
    def __supportingLine__(self) -> Line[T.Any]:  #39 (line in Coconut source)
        return _coconut_tail_call_of(perpendicularTo)(  #39 (line in Coconut source)
            Line(self.inPlane, self.normalVec))  #40 (line in Coconut source)


    @_coconut_tco  #43 (line in Coconut source)
    def __closestTo__(self, q: T.Any) -> T.Any:  #43 (line in Coconut source)
        n = self.normalVec  #44 (line in Coconut source)
        t = quotient(-self.__upDown__(q), dotted(n, n))  #45 (line in Coconut source)
        return _coconut_tail_call_of(Line(q, n).__span__().at)(t)  #46 (line in Coconut source)


    @_coconut_tco  #48 (line in Coconut source)
    def __intersect__(self, other: T.Any) -> T.Any:  #48 (line in Coconut source)
        if (isinstance)(other, Point):  #50 (line in Coconut source)
            return _coconut_tail_call_of(_ifIn)(other, self)  #49 (line in Coconut source)
        if (isinstance)(other, Straight):  #52 (line in Coconut source)
            return _coconut_tail_call_of(_crossed)(other, self)  #51 (line in Coconut source)
        return None  #48 (line in Coconut source)


    @_coconut_tco  #56 (line in Coconut source)
    def __eq__(self, other: object) -> bool:  #56 (line in Coconut source)
        if TYPE_CHECKING:  #56 (line in Coconut source)
            return ((_coconut.isinstance)(other, HyperPlane)  #57 (line in Coconut source)
                and self.__upDown__(other.inPlane) == 0  #58 (line in Coconut source)
                and isScalarMultipleOf(self.normalVec, other.normalVec))  #59 (line in Coconut source)
        else:  #57 (line in Coconut source)
            _coconut_tail_operand_0 = (_coconut.isinstance)(other, HyperPlane)  #57 (line in Coconut source)
            if not _coconut_tail_operand_0:  #58 (line in Coconut source)
                return _coconut_tail_operand_0  #58 (line in Coconut source)
            _coconut_tail_operand_0 = self.__upDown__(other.inPlane) == 0  #58 (line in Coconut source)
            if not _coconut_tail_operand_0:  #59 (line in Coconut source)
                return _coconut_tail_operand_0  #59 (line in Coconut source)
            return _coconut_tail_call_of(isScalarMultipleOf)(self.normalVec, other.normalVec)  #59 (line in Coconut source)



    def __ne__(self, other: object) -> bool:  #62 (line in Coconut source)
        return not self == other  #62 (line in Coconut source)


    def __hash__(self) -> int:  #64 (line in Coconut source)
        return hash((HyperPlane, len(self.normalVec._elements())))  #64 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('inPlane', 'normalVec'))  #64 (line in Coconut source)

@_coconut_tco  #67 (line in Coconut source)
def _ifIn(p: T.Any, h: HyperPlane[T.Any]) -> T.Any:  #67 (line in Coconut source)
    if h.__upDown__(p) == 0:  #68 (line in Coconut source)
        return p  #68 (line in Coconut source)
    return _coconut_tail_call_of(NoIntersection)()  #68 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_ifIn)  #67 (line in Coconut source)


@_coconut_tco  #72 (line in Coconut source)
def _crossed(l: T.Any, h: HyperPlane[T.Any]) -> T.Any:  #72 (line in Coconut source)
    s = l.__span__()  #73 (line in Coconut source)
    slope, height = dotted(h.normalVec, s.direction), -h.__upDown__(s.anchor)  #74 (line in Coconut source)
    t = quotient(height, slope) if slope != 0 else 0  #75 (line in Coconut source)
    if slope == 0:  #78 (line in Coconut source)
        if height == 0:  #77 (line in Coconut source)
            return l  #77 (line in Coconut source)
        return _coconut_tail_call_of(NoIntersection)()  #77 (line in Coconut source)
    if s.has(t):  #80 (line in Coconut source)
        return _coconut_tail_call_of(s.at)(t)  #79 (line in Coconut source)
    return _coconut_tail_call_of(NoIntersection)()  #80 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_crossed)  #72 (line in Coconut source)


Plane = HyperPlane  #85 (line in Coconut source)


def from3Points(p: T.Any, q: T.Any, r: T.Any) -> HyperPlane[T.Any]:  #88 (line in Coconut source)
    """
    from3Points :: Num r => Point 3 r -> Point 3 r -> Point 3 r -> HyperPlane 3 r
    -- the plane through three points, which are counterclockwise when seen from above it
    """  #92 (line in Coconut source)
    _coconut_where_a_0 = coreOf(p)  #94 (line in Coconut source)


    return HyperPlane(_coconut_where_a_0, cross(coreOf(q) - _coconut_where_a_0, coreOf(r) - _coconut_where_a_0))  #93 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(from3Points)  #88 (line in Coconut source)


def asHyperPlane(l: Line[T.Any]) -> HyperPlane[T.Any]:  #97 (line in Coconut source)
    """
    A line as a hyperplane of two dimensions, which is the opposite of supportingLine: what's
    left of the line is above it.
    """  #101 (line in Coconut source)
    return HyperPlane(l.anchorPoint, V2(-l.direction.y, l.direction.x))  #102 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asHyperPlane)  #97 (line in Coconut source)


@_coconut_tco  #105 (line in Coconut source)
def supportingPlane(x: T.Any) -> HyperPlane[T.Any]:  #105 (line in Coconut source)
    """
    supportingPlane :: HasSupportingPlane t => t -> HyperPlane (Dimension t) (NumType t)
    -- the plane that something, such as a triangle, is in
    """  #109 (line in Coconut source)
    if (_coconut.isinstance)(x, HyperPlane):  #110 (line in Coconut source)
        return x  #110 (line in Coconut source)
    return _coconut_tail_call_of(x.__supportingPlane__)()  #110 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(supportingPlane)  #105 (line in Coconut source)


@_coconut_tco  #113 (line in Coconut source)
def planeCoordinatesWith(h: HyperPlane[T.Any], up: T.Any, p: T.Any) -> T.Any:  #113 (line in Coconut source)
    """
    planeCoordinatesWith :: Fractional r => Plane r -> Vector 3 r -> Point 3 r -> Point 2 r
    -- where a point of a plane is in it, if its point is the origin and a unit vector in it
    -- points up
    """  #118 (line in Coconut source)
    return _coconut_tail_call_of(projectPoint)(2, transformBy(planeCoordinatesTransform(h, up), p))  #119 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(planeCoordinatesWith)  #113 (line in Coconut source)


@_coconut_tco  #122 (line in Coconut source)
def planeCoordinatesTransform(h: HyperPlane[T.Any], up: T.Any) -> Transformation:  #122 (line in Coconut source)
    """
    planeCoordinatesTransform :: Num r => Plane r -> Vector 3 r -> Transformation 3 r
    """  #125 (line in Coconut source)
    return _coconut_tail_call_of((_coconut_op_U7c_U2e_U7c))(rotateTo([cross(up, h.normalVec), up, h.normalVec]), translation(  #126 (line in Coconut source)
        [-x for x in h.inPlane._coords()]))  #127 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(planeCoordinatesTransform)  #122 (line in Coconut source)


__all__ = [  #131 (line in Coconut source)
    "asHyperPlane",  #132 (line in Coconut source)
    "from3Points",  #133 (line in Coconut source)
    "HyperPlane",  #134 (line in Coconut source)
    "Plane",  #135 (line in Coconut source)
    "planeCoordinatesTransform",  #136 (line in Coconut source)
    "planeCoordinatesWith",  #137 (line in Coconut source)
    "supportingPlane"]  #138 (line in Coconut source)
