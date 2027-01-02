#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x423adba7

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Data/Geometry/Ball.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Geometry.Ball: disks and balls, and with Boundary around them, circles and spheres.

    disk(Point2(0, 10), Point2(10, 0), Point2(-10, 0))
    # Just(Ball(Point2(0, 0), 100))
    horizontalLine(3) `intersect` Circle(Point2(0, 0), 25)
    # (Point2(-4, 3), Point2(4, 3))

Their radii are squared, so that they can be exact.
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
from fractions import Fraction  #13 (line in Coconut source)
from math import isqrt  #14 (line in Coconut source)

from prelude.base.num import sqrt  #16 (line in Coconut source)
from prelude.base.types import Just  #17 (line in Coconut source)
from prelude.base.types import Maybe  #17 (line in Coconut source)
from prelude.base.types import nothing  #17 (line in Coconut source)
from prelude.Control.Lens.Lens import lens  #18 (line in Coconut source)
from prelude.Data.Ext import coreOf  #19 (line in Coconut source)
from prelude.Data.Geometry.Boundary import Boundary  #20 (line in Coconut source)
from prelude.Data.Geometry.Boundary import Inside  #20 (line in Coconut source)
from prelude.Data.Geometry.Boundary import OnBoundary  #20 (line in Coconut source)
from prelude.Data.Geometry.Boundary import Outside  #20 (line in Coconut source)
from prelude.Data.Geometry.Boundary import PointLocationResult  #20 (line in Coconut source)
from prelude.Data.Geometry.Internal import Straight  #27 (line in Coconut source)
from prelude.Data.Geometry.Internal import bisector  #27 (line in Coconut source)
from prelude.Data.Geometry.Internal import dotted  #27 (line in Coconut source)
from prelude.Data.Geometry.Internal import within  #27 (line in Coconut source)
from prelude.Data.Geometry.Point import Point  #33 (line in Coconut source)
from prelude.Data.Geometry.Point import origin  #33 (line in Coconut source)
from prelude.Data.Geometry.Point import point  #33 (line in Coconut source)
from prelude.Data.Geometry.Point import squaredEuclideanDist  #33 (line in Coconut source)
from prelude.Data.Geometry.Vector import quotient  #39 (line in Coconut source)
from prelude.Data.Maybe import fromJust  #40 (line in Coconut source)
from prelude.Data.Intersection import NoIntersection  #41 (line in Coconut source)
from prelude.Data.Intersection import intersect  #41 (line in Coconut source)


_coconut_typevar_P_0 = _coconut.typing.TypeVar("_coconut_typevar_P_0", infer_variance=True)  #44 (line in Coconut source)
if TYPE_CHECKING:  #44 (line in Coconut source)
    class _coconut_data_fields_Ball(_coconut.typing.Tuple['_coconut_typevar_P_0', 'T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_P_0]):  #44 (line in Coconut source)
        __match_args__ = ('center', 'squaredRadius')  #44 (line in Coconut source)
        def __new__(cls, center: '_coconut_typevar_P_0', squaredRadius: 'T.Any'):  #44 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #44 (line in Coconut source)
        @_coconut.property  #44 (line in Coconut source)
        def center(self) -> '_coconut_typevar_P_0':  #44 (line in Coconut source)
            raise _coconut.NotImplementedError()  #44 (line in Coconut source)
        @_coconut.property  #44 (line in Coconut source)
        def squaredRadius(self) -> 'T.Any':  #44 (line in Coconut source)
            raise _coconut.NotImplementedError()  #44 (line in Coconut source)
else:  #44 (line in Coconut source)
    class _coconut_data_fields_Ball(_coconut.NamedTuple("Ball", [("center", '_coconut_typevar_P_0'), ("squaredRadius", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_P_0]):  #44 (line in Coconut source)
        __slots__ = ()  #44 (line in Coconut source)
class Ball(_coconut_data_fields_Ball[_coconut_typevar_P_0], _coconut.typing.Generic[_coconut_typevar_P_0]):  #44 (line in Coconut source)
    """
    data Ball d p r = Ball { _center :: Point d r :+ p, _squaredRadius :: r }
    """  #47 (line in Coconut source)

    __slots__ = ()  #44 (line in Coconut source)
    _coconut_is_data = True  #44 (line in Coconut source)
    __match_args__ = ('center', 'squaredRadius')  #44 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #44 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #44 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #44 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #44 (line in Coconut source)
    def __eq__(self, other):  #44 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #44 (line in Coconut source)
    def __hash__(self):  #44 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #44 (line in Coconut source)
    if not TYPE_CHECKING:  #44 (line in Coconut source)
        center: _coconut_typevar_P_0  #44 (line in Coconut source)
        squaredRadius: T.Any  #44 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #44 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #44 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #44 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #44 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #44 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #44 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (center, squaredRadius,) = _coconut.data_field_getters(2)  #44 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #44 (line in Coconut source)

    def __boundingPoints__(self) -> _coconut.typing.Iterable[T.Any]:  #49 (line in Coconut source)
        _coconut_where_r_0 = exactSqrt(self.squaredRadius)  #52 (line in Coconut source)

        return [point(*(x + sign * _coconut_where_r_0 for x in coreOf(self.center)._coords())) for sign in (-1, 1)]  #50 (line in Coconut source)


    def __closestTo__(self, q: T.Any) -> T.Any:  #54 (line in Coconut source)
        c = coreOf(self.center)  #55 (line in Coconut source)
        far = squaredEuclideanDist(c, q)  #56 (line in Coconut source)
        return (  #57 (line in Coconut source)
            q if far <= self.squaredRadius  #58 (line in Coconut source)
            else c + (q - c) * exactSqrt(quotient(self.squaredRadius, far)))  #59 (line in Coconut source)


    @_coconut_tco  #62 (line in Coconut source)
    def __intersect__(self, other: T.Any) -> T.Any:  #62 (line in Coconut source)
        if (isinstance)(other, Point):  #64 (line in Coconut source)
            if inClosedBall(other, self):  #63 (line in Coconut source)
                return other  #63 (line in Coconut source)
            return _coconut_tail_call_of(NoIntersection)()  #63 (line in Coconut source)
        if (isinstance)(other, Straight):  #66 (line in Coconut source)
            return _coconut_tail_call_of(_inside)(other, self)  #65 (line in Coconut source)
        return None  #62 (line in Coconut source)


    @_coconut_tco  #70 (line in Coconut source)
    def __intersectBoundary__(self, other: T.Any) -> T.Any:  #70 (line in Coconut source)
        if (isinstance)(other, Point):  #72 (line in Coconut source)
            if onBall(other, self):  #71 (line in Coconut source)
                return other  #71 (line in Coconut source)
            return _coconut_tail_call_of(NoIntersection)()  #71 (line in Coconut source)
        if (isinstance)(other, Straight):  #74 (line in Coconut source)
            return _coconut_tail_call_of(_through)(other, self)  #73 (line in Coconut source)
        return None  #70 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('center', 'squaredRadius'))  #70 (line in Coconut source)

Disk = Ball  #79 (line in Coconut source)


_coconut_typevar_P_1 = _coconut.typing.TypeVar("_coconut_typevar_P_1", infer_variance=True)  #82 (line in Coconut source)
if TYPE_CHECKING:  #82 (line in Coconut source)
    class _coconut_data_fields_Touching(_coconut.typing.Tuple['_coconut_typevar_P_1'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_P_1]):  #82 (line in Coconut source)
        __match_args__ = ('point',)  #82 (line in Coconut source)
        def __new__(cls, point: '_coconut_typevar_P_1'):  #82 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #82 (line in Coconut source)
        @_coconut.property  #82 (line in Coconut source)
        def point(self) -> '_coconut_typevar_P_1':  #82 (line in Coconut source)
            raise _coconut.NotImplementedError()  #82 (line in Coconut source)
else:  #82 (line in Coconut source)
    class _coconut_data_fields_Touching(_coconut.NamedTuple("Touching", [("point", '_coconut_typevar_P_1')]), _coconut.typing.Generic[_coconut_typevar_P_1]):  #82 (line in Coconut source)
        __slots__ = ()  #82 (line in Coconut source)
class Touching(_coconut_data_fields_Touching[_coconut_typevar_P_1], _coconut.typing.Generic[_coconut_typevar_P_1]):  #82 (line in Coconut source)
    """
    newtype Touching p = Touching p
    -- the only point where a line and a circle meet, if the line doesn't go inside
    """  #86 (line in Coconut source)


    __slots__ = ()  #82 (line in Coconut source)
    _coconut_is_data = True  #82 (line in Coconut source)
    __match_args__ = ('point',)  #82 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #82 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #82 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #82 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #82 (line in Coconut source)
    def __eq__(self, other):  #82 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #82 (line in Coconut source)
    def __hash__(self):  #82 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #82 (line in Coconut source)
    if not TYPE_CHECKING:  #82 (line in Coconut source)
        point: _coconut_typevar_P_1  #82 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #82 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #82 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #82 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #82 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #82 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #82 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (point,) = _coconut.data_field_getters(1)  #82 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #82 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('point',))  #82 (line in Coconut source)

@_coconut_tco  #89 (line in Coconut source)
def Sphere(center: T.Any, squaredRadius: T.Any) -> Boundary[Ball[T.Any]]:  #89 (line in Coconut source)
    """
    pattern Sphere :: Point d r :+ p -> r -> Sphere d p r
    """  #92 (line in Coconut source)
    return _coconut_tail_call_of(Boundary)(Ball(center, squaredRadius))  #93 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(Sphere)  #89 (line in Coconut source)


Circle = Sphere  #96 (line in Coconut source)


if TYPE_CHECKING:  #99 (line in Coconut source)
    @_coconut_tco  #99 (line in Coconut source)
    def exactSqrt(x: T.Any) -> T.Any:  #99 (line in Coconut source)

        _coconut_case_item_0 = x  #101 (line in Coconut source)
        if _coconut.bool():  #101 (line in Coconut source)
            _coconut_case_x_0 = _coconut_sentinel  #101 (line in Coconut source)
            """
        The square root of a number that isn't negative: exact, if it's a fraction too.
        """  #104 (line in Coconut source)
            num, denom = isqrt(_coconut_case_x_0.numerator), isqrt(_coconut_case_x_0.denominator)  #105 (line in Coconut source)
            return (  #106 (line in Coconut source)
                quotient(num, denom)  #107 (line in Coconut source)
                if num * num == _coconut_case_x_0.numerator and denom * denom == _coconut_case_x_0.denominator  #108 (line in Coconut source)
                else sqrt(float(_coconut_case_x_0)))  #109 (line in Coconut source)
        _coconut_case_x_1 = _coconut_sentinel  #111 (line in Coconut source)
        return sqrt(_coconut_case_x_1)  #111 (line in Coconut source)


else:  #99 (line in Coconut source)
    @_coconut_tco  #99 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": 'T.Any'})  #99 (line in Coconut source)
    def exactSqrt(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #99 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #99 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #99 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #99 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #99 (line in Coconut source)
        if not _coconut_match_check_0:  #101 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #101 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #101 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #101 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_0, (int, Fraction)):  #101 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_0  #101 (line in Coconut source)
                    if not _coconut_match_kwargs:  #101 (line in Coconut source)
                        _coconut_match_check_0 = True  #101 (line in Coconut source)
            if _coconut_match_check_0:  #101 (line in Coconut source)
                x = _coconut_match_set_name_x  #101 (line in Coconut source)

                """
        The square root of a number that isn't negative: exact, if it's a fraction too.
        """  #104 (line in Coconut source)
                num, denom = isqrt(x.numerator), isqrt(x.denominator)  #105 (line in Coconut source)
                if num * num == x.numerator and denom * denom == x.denominator:  #108 (line in Coconut source)
                    return _coconut_tail_call_of(quotient)(num, denom)  #107 (line in Coconut source)
                return _coconut_tail_call_of(sqrt)(float(x))  #109 (line in Coconut source)

        if not _coconut_match_check_0:  #111 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #111 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #111 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #111 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_1  #111 (line in Coconut source)
                if not _coconut_match_kwargs:  #111 (line in Coconut source)
                    _coconut_match_check_0 = True  #111 (line in Coconut source)
            if _coconut_match_check_0:  #111 (line in Coconut source)
                x = _coconut_match_set_name_x  #111 (line in Coconut source)

                return _coconut_tail_call_of(sqrt)(x)  #111 (line in Coconut source)



        if _coconut_match_check_0 is False:  #99 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def exactSqrt', _coconut_match_args, _coconut_match_kwargs)  #99 (line in Coconut source)




def _crossings(x: T.Any, b: Ball[T.Any]) -> T.List[T.Any]:  #114 (line in Coconut source)
    """
    Where the line that something is part of crosses a sphere, as multiples of its direction.
    """  #117 (line in Coconut source)
    s = x.__span__()  #118 (line in Coconut source)
    u = s.anchor - coreOf(b.center)  #119 (line in Coconut source)
    a, half = dotted(s.direction, s.direction), dotted(s.direction, u)  #120 (line in Coconut source)
    under = half * half - a * (dotted(u, u) - b.squaredRadius)  #121 (line in Coconut source)
    if under < 0:  #122 (line in Coconut source)
        return []  #123 (line in Coconut source)
    root = exactSqrt(under)  #124 (line in Coconut source)
    return (  #125 (line in Coconut source)
        [quotient(-half, a),]  #126 (line in Coconut source)
        if under == 0  #127 (line in Coconut source)
        else [quotient(-half - root, a), quotient(-half + root, a)])  #128 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_crossings)  #114 (line in Coconut source)


@_coconut_tco  #132 (line in Coconut source)
def _inside(x: T.Any, b: Ball[T.Any]) -> T.Any:  #132 (line in Coconut source)
    found = _crossings(x, b)  #133 (line in Coconut source)
    if found:  #134 (line in Coconut source)
        return _coconut_tail_call_of(within)(x, found[0], found[-1])  #134 (line in Coconut source)
    return _coconut_tail_call_of(NoIntersection)()  #134 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_inside)  #132 (line in Coconut source)


@_coconut_tco  #137 (line in Coconut source)
def _through(x: T.Any, b: Ball[T.Any]) -> T.Any:  #137 (line in Coconut source)
    s = x.__span__()  #138 (line in Coconut source)
    crossings = _crossings(x, b)  #139 (line in Coconut source)
    found = [s.at(t) for t in crossings if s.has(t)]  #140 (line in Coconut source)
    if not found:  #143 (line in Coconut source)
        return _coconut_tail_call_of(NoIntersection)()  #142 (line in Coconut source)
    return Touching(found[0]) if len(crossings) == 1 else found[0] if len(found) == 1 else tuple(found)  #144 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_through)  #137 (line in Coconut source)


radius = lens((lambda b: exactSqrt(b.squaredRadius)), lambda b, r: Ball(b.center, r * r))  #152 (line in Coconut source)


def fromDiameter(p: T.Any, q: T.Any) -> Ball[T.Any]:  #155 (line in Coconut source)
    """
    fromDiameter :: (Arity d, Fractional r) => Point d r -> Point d r -> Ball d () r
    -- the smallest ball with two points
    """  #159 (line in Coconut source)
    return Ball(  #160 (line in Coconut source)
        point(*(  #161 (line in Coconut source)
                quotient(x + y, 2)  #163 (line in Coconut source)
                for x, y in zip(coreOf(p)._coords(), coreOf(q)._coords()))),  #164 (line in Coconut source)
        quotient(squaredEuclideanDist(p, q), 4))  #167 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromDiameter)  #155 (line in Coconut source)


def fromCenterAndPoint(c: T.Any, p: T.Any) -> Ball[T.Any]:  #171 (line in Coconut source)
    """
    fromCenterAndPoint :: (Arity d, Num r) => Point d r :+ p -> Point d r :+ p -> Ball d p r
    """  #174 (line in Coconut source)
    return Ball(c, squaredEuclideanDist(c, p))  #175 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromCenterAndPoint)  #171 (line in Coconut source)


def unitBall(dimensions: int) -> Ball[T.Any]:  #178 (line in Coconut source)
    """
    unitBall :: (Arity d, Num r) => Ball d () r
    """  #181 (line in Coconut source)
    return Ball(origin(dimensions), 1)  #182 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unitBall)  #178 (line in Coconut source)


@_coconut_tco  #185 (line in Coconut source)
def inBall(p: T.Any, b: Ball[T.Any]) -> PointLocationResult:  #185 (line in Coconut source)
    """
    inBall :: (Arity d, Ord r, Num r) => Point d r -> Ball d p r -> PointLocationResult
    """  #188 (line in Coconut source)
    _coconut_where_far_0 = squaredEuclideanDist(p, b.center) - b.squaredRadius  #190 (line in Coconut source)


    if _coconut_where_far_0 < 0:  #189 (line in Coconut source)
        return _coconut_tail_call_of(Inside)()  #189 (line in Coconut source)
    if _coconut_where_far_0 > 0:  #189 (line in Coconut source)
        return _coconut_tail_call_of(Outside)()  #189 (line in Coconut source)
    return _coconut_tail_call_of(OnBoundary)()  #189 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(inBall)  #185 (line in Coconut source)


def insideBall(p: T.Any, b: Ball[T.Any]) -> bool:  #193 (line in Coconut source)
    """
    insideBall :: (Arity d, Ord r, Num r) => Point d r -> Ball d p r -> Bool
    """  #196 (line in Coconut source)
    return squaredEuclideanDist(p, b.center) < b.squaredRadius  #197 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insideBall)  #193 (line in Coconut source)


def inClosedBall(p: T.Any, b: Ball[T.Any]) -> bool:  #200 (line in Coconut source)
    """
    inClosedBall :: (Arity d, Ord r, Num r) => Point d r -> Ball d p r -> Bool
    """  #203 (line in Coconut source)
    return squaredEuclideanDist(p, b.center) <= b.squaredRadius  #204 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(inClosedBall)  #200 (line in Coconut source)


def onBall(p: T.Any, b: Ball[T.Any]) -> bool:  #207 (line in Coconut source)
    """
    onBall :: (Arity d, Ord r, Num r) => Point d r -> Ball d p r -> Bool
    """  #210 (line in Coconut source)
    return squaredEuclideanDist(p, b.center) == b.squaredRadius  #211 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(onBall)  #207 (line in Coconut source)


@_coconut_tco  #214 (line in Coconut source)
def disk(p: T.Any, q: T.Any, r: T.Any) -> Maybe[Ball[T.Any]]:  #214 (line in Coconut source)
    """
    disk :: (Ord r, Fractional r) => Point 2 r -> Point 2 r -> Point 2 r -> Maybe (Disk () r)
    -- the disk with three points on its boundary, if they aren't on a line
    """  #218 (line in Coconut source)
    _coconut_where_center_0 = (intersect)(bisector(p, q), bisector(q, r))  #222 (line in Coconut source)


    if (isinstance)(_coconut_where_center_0, Point):  #220 (line in Coconut source)
        return _coconut_tail_call_of(Just)(fromCenterAndPoint(_coconut_where_center_0, p))  #220 (line in Coconut source)
    return nothing  #220 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(disk)  #214 (line in Coconut source)


@_coconut_tco  #225 (line in Coconut source)
def from3Points(p: T.Any, q: T.Any, r: T.Any) -> Boundary[Ball[T.Any]]:  #225 (line in Coconut source)
    """
    from3Points :: Fractional r => Point 2 r :+ p -> Point 2 r :+ q -> Point 2 r :+ s -> Circle () r
    -- the circle through three points
    """  #229 (line in Coconut source)
    return _coconut_tail_call_of(Boundary)(fromJust(disk(p, q, r)))  #230 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(from3Points)  #225 (line in Coconut source)


__all__ = [  #233 (line in Coconut source)
    "Ball",  #234 (line in Coconut source)
    "Circle",  #235 (line in Coconut source)
    "Disk",  #236 (line in Coconut source)
    "disk",  #237 (line in Coconut source)
    "exactSqrt",  #238 (line in Coconut source)
    "from3Points",  #239 (line in Coconut source)
    "fromCenterAndPoint",  #240 (line in Coconut source)
    "fromDiameter",  #241 (line in Coconut source)
    "inBall",  #242 (line in Coconut source)
    "inClosedBall",  #243 (line in Coconut source)
    "insideBall",  #244 (line in Coconut source)
    "onBall",  #245 (line in Coconut source)
    "radius",  #246 (line in Coconut source)
    "Sphere",  #247 (line in Coconut source)
    "Touching",  #248 (line in Coconut source)
    "unitBall"]  #249 (line in Coconut source)
