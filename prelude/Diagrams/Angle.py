#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xefef635a

# Compiled with Coconut version 3.4.0-post_dev137
# This file was compiled from ../../prelude-source/Diagrams/Angle.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Diagrams.Angle (the diagrams-lib package): angles, in whichever unit is asked
for, so that they aren't confused with other numbers.

    45 @@ deg == 1/8 @@ turn
    rotate(quarterTurn, unitX)

They can be added, and multiplied by numbers. Turning something by a positive
angle goes anticlockwise.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev137', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-1])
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

import math as _math  #14 (line in Coconut source)

from prelude.base.instances import defines  #16 (line in Coconut source)
from prelude.base.instances import method  #16 (line in Coconut source)
from prelude.base.instances import noInstance  #16 (line in Coconut source)
from prelude.Control.Lens.Iso import iso  #17 (line in Coconut source)
from prelude.Control.Lens.Lens import lens  #18 (line in Coconut source)
from prelude.Control.Lens.Review import review  #19 (line in Coconut source)
from prelude.Control.Lens.Type import Iso  #20 (line in Coconut source)
from prelude.Diagrams.Core.Transform import Transformation  #21 (line in Coconut source)
from prelude.Diagrams.Core.Transform import Vector  #21 (line in Coconut source)
from prelude.Diagrams.Core.Transform import transform  #21 (line in Coconut source)
from prelude.Linear.Affine import P  #22 (line in Coconut source)
from prelude.Linear.Affine import Point  #22 (line in Coconut source)
from prelude.Linear.V2 import V2  #23 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #50 (line in Coconut source)
if TYPE_CHECKING:  #26 (line in Coconut source)
    class _coconut_data_fields_Angle(_coconut.data_ops, _coconut.NamedTuple("Angle", [("radians", 'float')])):  #26 (line in Coconut source)
        pass  #26 (line in Coconut source)
else:  #26 (line in Coconut source)
    _coconut_data_fields_Angle = _coconut.NamedTuple("Angle", [("radians", 'float')])  #26 (line in Coconut source)
class Angle(_coconut_data_fields_Angle):  #26 (line in Coconut source)
    """
    newtype Angle n
    """  #29 (line in Coconut source)

    __slots__ = ()  #26 (line in Coconut source)
    _coconut_is_data = True  #26 (line in Coconut source)
    __match_args__ = ('radians',)  #26 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #26 (line in Coconut source)
    def __eq__(self, other):  #26 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #26 (line in Coconut source)
    def __hash__(self):  #26 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #26 (line in Coconut source)
    if not TYPE_CHECKING:  #26 (line in Coconut source)
        radians: float  #26 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #26 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #26 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #26 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #26 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (radians,) = _coconut.data_field_getters(1)  #26 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #26 (line in Coconut source)

    def __mappend__(self, other: Angle) -> Angle:  #31 (line in Coconut source)
        return Angle(self.radians + other.radians)  #31 (line in Coconut source)


    @staticmethod  #33 (line in Coconut source)
    def __mempty__() -> Angle:  #34 (line in Coconut source)
        return Angle(0)  #34 (line in Coconut source)


    def __add__(self, other: Angle) -> Angle:  # type: ignore[override]  #36 (line in Coconut source)
        return Angle(self.radians + other.radians)  # type: ignore[override]  #36 (line in Coconut source)


    def __sub__(self, other: Angle) -> Angle:  #38 (line in Coconut source)
        return Angle(self.radians - other.radians)  #38 (line in Coconut source)


    def __neg__(self) -> Angle:  #40 (line in Coconut source)
        return Angle(-self.radians)  #40 (line in Coconut source)


    def __abs__(self) -> Angle:  #42 (line in Coconut source)
        return Angle(abs(self.radians))  #42 (line in Coconut source)


    def __mul__(self, by: float) -> Angle:  # type: ignore[override]  #44 (line in Coconut source)
        return Angle(self.radians * by)  # type: ignore[override]  #44 (line in Coconut source)


    def __rmul__(self, by: float) -> Angle:  # type: ignore[override]  #46 (line in Coconut source)
        return Angle(self.radians * by)  # type: ignore[override]  #46 (line in Coconut source)


    def __truediv__(self, by: float) -> Angle:  #48 (line in Coconut source)
        return Angle(self.radians / by)  #48 (line in Coconut source)


    @_coconut_tco  #50 (line in Coconut source)
    def __act__(self, x: _coconut_typevar_A_0) -> _coconut_typevar_A_0:  #50 (line in Coconut source)
        return _coconut_tail_call_of(rotate)(self, x)  #50 (line in Coconut source)


    def __repr__(self) -> str:  #52 (line in Coconut source)
        return f"{self.radians!r} @@ rad"  #52 (line in Coconut source)


    #: rad, turn, deg :: Iso' (Angle n) n
    #: -- units, which view turns an angle into numbers of, and (@@) numbers into angles

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('radians',))  #52 (line in Coconut source)

rad = iso(((lambda _coconut_obj: _coconut_obj.radians) if TYPE_CHECKING else _coconut.operator.attrgetter("radians")), Angle)  #57 (line in Coconut source)
turn = iso(lambda a: a.radians / _math.tau, lambda x: Angle(x * _math.tau))  #58 (line in Coconut source)
deg = iso(lambda a: a.radians / (_math.tau / 360), lambda x: Angle(x * (_math.tau / 360)))  #59 (line in Coconut source)




@_coconut_tco  #65 (line in Coconut source)
def _coconut_op_U40_U40(x: float, unit: Iso) -> Angle:  #65 (line in Coconut source)
    """
    (@@) :: b -> AReview a b -> a
    """  #68 (line in Coconut source)
    return _coconut_tail_call_of(review)(unit, x)  #69 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U40_U40)  #65 (line in Coconut source)


fullTurn = Angle(_math.tau)  #72 (line in Coconut source)
halfTurn = Angle(_math.pi)  #73 (line in Coconut source)
quarterTurn = Angle(_math.pi / 2)  #74 (line in Coconut source)


def angleRatio(a: Angle, b: Angle) -> float:  #77 (line in Coconut source)
    """
    angleRatio :: Angle n -> Angle n -> n
    """  #80 (line in Coconut source)
    return a.radians / b.radians  #81 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(angleRatio)  #77 (line in Coconut source)


@_coconut_tco  #84 (line in Coconut source)
def sinA(a: Angle) -> float:  #84 (line in Coconut source)
    """
    sinA :: Angle n -> n
    """  #87 (line in Coconut source)
    return _coconut_tail_call_of(_math.sin)(a.radians)  #88 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sinA)  #84 (line in Coconut source)


@_coconut_tco  #91 (line in Coconut source)
def cosA(a: Angle) -> float:  #91 (line in Coconut source)
    """
    cosA :: Angle n -> n
    """  #94 (line in Coconut source)
    return _coconut_tail_call_of(_math.cos)(a.radians)  #95 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cosA)  #91 (line in Coconut source)


@_coconut_tco  #98 (line in Coconut source)
def tanA(a: Angle) -> float:  #98 (line in Coconut source)
    """
    tanA :: Angle n -> n
    """  #101 (line in Coconut source)
    return _coconut_tail_call_of(_math.tan)(a.radians)  #102 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tanA)  #98 (line in Coconut source)


def asinA(x: float) -> Angle:  #105 (line in Coconut source)
    """
    asinA :: n -> Angle n
    """  #108 (line in Coconut source)
    return Angle(_math.asin(x))  #109 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asinA)  #105 (line in Coconut source)


def acosA(x: float) -> Angle:  #112 (line in Coconut source)
    """
    acosA :: n -> Angle n
    """  #115 (line in Coconut source)
    return Angle(_math.acos(x))  #116 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(acosA)  #112 (line in Coconut source)


def atanA(x: float) -> Angle:  #119 (line in Coconut source)
    """
    atanA :: n -> Angle n
    """  #122 (line in Coconut source)
    return Angle(_math.atan(x))  #123 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(atanA)  #119 (line in Coconut source)


def atan2A(y: float, x: float) -> Angle:  #126 (line in Coconut source)
    """
    atan2A :: RealFloat n => n -> n -> Angle n
    """  #129 (line in Coconut source)
    return Angle(_math.atan2(y, x))  #130 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(atan2A)  #126 (line in Coconut source)


def angleBetween(u: Vector, v: Vector) -> Angle:  #133 (line in Coconut source)
    """
    angleBetween :: v n -> v n -> Angle n
    -- from 0 to halfTurn, whichever way around it is
    """  #137 (line in Coconut source)
    return Angle(abs(_math.atan2(u.x * v.y - u.y * v.x, u.x * v.x + u.y * v.y)))  #138 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(angleBetween)  #133 (line in Coconut source)


def normalizeAngle(a: Angle) -> Angle:  #141 (line in Coconut source)
    """
    normalizeAngle :: Angle n -> Angle n
    -- the same direction, from 0 to fullTurn
    """  #145 (line in Coconut source)
    return Angle(a.radians % _math.tau)  #146 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(normalizeAngle)  #141 (line in Coconut source)


@_coconut_tco  #149 (line in Coconut source)
def rotation(a: Angle) -> Transformation:  #149 (line in Coconut source)
    """
    rotation :: Angle n -> Transformation V2 n
    -- around the origin
    """  #153 (line in Coconut source)
    c, s = _math.cos(a.radians), _math.sin(a.radians)  #154 (line in Coconut source)
    return _coconut_tail_call_of(Transformation)(c, -s, s, c, 0, 0)  #155 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rotation)  #149 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #158 (line in Coconut source)

@_coconut_tco  #161 (line in Coconut source)
def rotate(a: Angle, x: _coconut_typevar_A_1) -> _coconut_typevar_A_1:  #158 (line in Coconut source)
    """
    rotate :: Transformable t => Angle n -> t -> t
    """  #161 (line in Coconut source)
    return _coconut_tail_call_of(transform)(rotation(a), x)  #162 (line in Coconut source)


# polar coordinates:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rotate)  #158 (line in Coconut source)


if TYPE_CHECKING:  #168 (line in Coconut source)
    @_coconut_tco  #168 (line in Coconut source)
    def _get_theta(x: T.Any) -> Angle:  #168 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, V2, 'V2', 2)  # type: _coconut_matched_fields  #170 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, P, 'P', 1)  # type: _coconut_matched_fields  #171 (line in Coconut source)
        if _coconut.isinstance(x, V2):  #170 (line in Coconut source)
            _coconut_case_x_0 = _coconut.data_fields_tuple(_coconut.fields_of(V2)(x))[0]  #170 (line in Coconut source)
            y = _coconut.data_fields_tuple(_coconut.fields_of(V2)(x))[1]  #170 (line in Coconut source)
            return Angle(_math.atan2(y, _coconut_case_x_0))  #170 (line in Coconut source)
        if _coconut.isinstance(x, P):  #171 (line in Coconut source)
            v = _coconut.data_fields_tuple(_coconut.fields_of(P)(x))[0]  #171 (line in Coconut source)
            return _get_theta(v)  #171 (line in Coconut source)
        _coconut_case_item_0 = x  #172 (line in Coconut source)
        if _coconut.bool():  #172 (line in Coconut source)
            _coconut_case_x_1 = _coconut_sentinel  #172 (line in Coconut source)
            return method(_coconut_case_x_1, "__theta__")()  #172 (line in Coconut source)
        _coconut_case_x_2 = _coconut_sentinel  #173 (line in Coconut source)
        return noInstance("HasTheta", _coconut_case_x_2)  #173 (line in Coconut source)


else:  #168 (line in Coconut source)
    @_coconut_tco  #168 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": 'Angle'})  #168 (line in Coconut source)
    def _get_theta(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #168 (line in Coconut source)

        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #168 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #168 (line in Coconut source)
        while True:  #168 (line in Coconut source)
            _coconut_match_check_0 = False  # type: _coconut.bool  #168 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #168 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #168 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #168 (line in Coconut source)
            if not _coconut_match_check_0:  #170 (line in Coconut source)
                if _coconut_match_args_len == 1:  #170 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0]  #170 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_0, V2 if TYPE_CHECKING or _coconut_type(V2) is _coconut_type else _coconut_checkable(V2)):  #170 (line in Coconut source)
                        _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, V2, 'V2', 2)  # type: _coconut_matched_fields  #170 (line in Coconut source)
                        if _coconut_match_temp_1 is not None:  #170 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_1[0]  #170 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_1[1]  #170 (line in Coconut source)
                            if not _coconut_match_kwargs:  #170 (line in Coconut source)
                                _coconut_match_check_0 = True  #170 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_1 is None:  #170 (line in Coconut source)
                            _coconut_match_check_0 = None  #170 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_0, V2, 'V2', 2, ())  #170 (line in Coconut source)
                if _coconut_match_check_0:  #170 (line in Coconut source)
                    x = _coconut_match_set_name_x  #170 (line in Coconut source)
                    y = _coconut_match_set_name_y  #170 (line in Coconut source)

                    return Angle(_math.atan2(y, x))  #170 (line in Coconut source)

            if not _coconut_match_check_0:  #171 (line in Coconut source)
                if _coconut_match_args_len == 1:  #171 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0]  #171 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_2, P if TYPE_CHECKING or _coconut_type(P) is _coconut_type else _coconut_checkable(P)):  #171 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, P, 'P', 1)  # type: _coconut_matched_fields  #171 (line in Coconut source)
                        if _coconut_match_temp_3 is not None:  #171 (line in Coconut source)
                            _coconut_match_set_name_v = _coconut_match_temp_3[0]  #171 (line in Coconut source)
                            if not _coconut_match_kwargs:  #171 (line in Coconut source)
                                _coconut_match_check_0 = True  #171 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_3 is None:  #171 (line in Coconut source)
                            _coconut_match_check_0 = None  #171 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_2, P, 'P', 1, ())  #171 (line in Coconut source)
                if _coconut_match_check_0:  #171 (line in Coconut source)
                    v = _coconut_match_set_name_v  #171 (line in Coconut source)

                    try:  #171 (line in Coconut source)
                        _coconut_tre_check_0 = _get_theta is _coconut_recursive_func_0  #171 (line in Coconut source)
                    except _coconut.NameError:  #171 (line in Coconut source)
                        _coconut_tre_check_0 = False  #171 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #171 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(v)  #171 (line in Coconut source)
                        continue  #171 (line in Coconut source)
                    else:  #171 (line in Coconut source)
                        return _coconut_tail_call_of(_get_theta)(v)  #171 (line in Coconut source)


            if not _coconut_match_check_0:  #172 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #172 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #172 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #172 (line in Coconut source)
                    if (defines)(_coconut_match_temp_4, "__theta__"):  #172 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_4  #172 (line in Coconut source)
                        if not _coconut_match_kwargs:  #172 (line in Coconut source)
                            _coconut_match_check_0 = True  #172 (line in Coconut source)
                if _coconut_match_check_0:  #172 (line in Coconut source)
                    x = _coconut_match_set_name_x  #172 (line in Coconut source)

                    return _coconut_tail_call_of(method(x, "__theta__"))()  #172 (line in Coconut source)

            if not _coconut_match_check_0:  #173 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #173 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #173 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #173 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_5  #173 (line in Coconut source)
                    if not _coconut_match_kwargs:  #173 (line in Coconut source)
                        _coconut_match_check_0 = True  #173 (line in Coconut source)
                if _coconut_match_check_0:  #173 (line in Coconut source)
                    x = _coconut_match_set_name_x  #173 (line in Coconut source)

                    return _coconut_tail_call_of(noInstance)("HasTheta", x)  #173 (line in Coconut source)



            if not _coconut_match_check_0:  #168 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _get_theta', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #168 (line in Coconut source)
            return None  #168 (line in Coconut source)

    _coconut_recursive_func_0 = _get_theta  #168 (line in Coconut source)



if TYPE_CHECKING:  #176 (line in Coconut source)
    _coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #176 (line in Coconut source)
    @_coconut_tco  #176 (line in Coconut source)
    def _set_theta(x: _coconut_typevar_A_2, a: Angle) -> _coconut_typevar_A_2:  #176 (line in Coconut source)

        _coconut_case_fields_2 = _coconut_match_fields(None, V2, 'V2', 2)  # type: _coconut_matched_fields  #178 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, P, 'P', 1)  # type: _coconut_matched_fields  #181 (line in Coconut source)
        if _coconut.isinstance(x, V2):  #178 (line in Coconut source)
            _coconut_case_x_3 = _coconut.data_fields_tuple(_coconut.fields_of(V2)(x))[0]  #178 (line in Coconut source)
            y = _coconut.data_fields_tuple(_coconut.fields_of(V2)(x))[1]  #178 (line in Coconut source)
            r = _math.hypot(_coconut_case_x_3, y)  #179 (line in Coconut source)
            return T.cast(T.Any, V2(r * _math.cos(a.radians), r * _math.sin(a.radians)))  #180 (line in Coconut source)
        if _coconut.isinstance(x, P):  #181 (line in Coconut source)
            v = _coconut.data_fields_tuple(_coconut.fields_of(P)(x))[0]  #181 (line in Coconut source)
            return T.cast(T.Any, Point(_set_theta(v, a)))  #181 (line in Coconut source)
        if _coconut.bool():  #182 (line in Coconut source)
            _coconut_case_x_4 = _coconut_sentinel  #182 (line in Coconut source)
            return method(_coconut_case_x_4, "__withTheta__")(a)  #182 (line in Coconut source)
        _coconut_case_x_5 = _coconut_sentinel  #183 (line in Coconut source)
        return noInstance("HasTheta", _coconut_case_x_5)  #183 (line in Coconut source)


#: _theta :: (HasTheta t, RealFloat n) => Lens' (t n) (Angle n)
#: -- from the x axis, for vectors, points, and directions
else:  #176 (line in Coconut source)
    @_coconut_tco  #176 (line in Coconut source)
    @_coconut_match_params('0 x, a', {"a": 'Angle'})  #176 (line in Coconut source)
    def _set_theta(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #176 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #176 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #176 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #176 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #176 (line in Coconut source)
        if not _coconut_match_check_1:  #178 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #178 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("a" in _coconut_match_kwargs)):  #178 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #178 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("a")  #178 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, V2 if TYPE_CHECKING or _coconut_type(V2) is _coconut_type else _coconut_checkable(V2)):  #178 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_fields(_coconut_match_temp_6, V2, 'V2', 2)  # type: _coconut_matched_fields  #178 (line in Coconut source)
                    _coconut_match_set_name_a = _coconut_match_temp_7  #178 (line in Coconut source)
                    if _coconut_match_temp_8 is not None:  #178 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_8[0]  #178 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_8[1]  #178 (line in Coconut source)
                        if not _coconut_match_kwargs:  #178 (line in Coconut source)
                            _coconut_match_check_1 = True  #178 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_8 is None:  #178 (line in Coconut source)
                        _coconut_match_check_1 = None  #178 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_6, V2, 'V2', 2, ())  #178 (line in Coconut source)
            if _coconut_match_check_1:  #178 (line in Coconut source)
                x = _coconut_match_set_name_x  #178 (line in Coconut source)
                y = _coconut_match_set_name_y  #178 (line in Coconut source)
                a = _coconut_match_set_name_a  #178 (line in Coconut source)

                r = _math.hypot(x, y)  #179 (line in Coconut source)
                return T.cast(T.Any, V2(r * _math.cos(a.radians), r * _math.sin(a.radians)))  #180 (line in Coconut source)

        if not _coconut_match_check_1:  #181 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #181 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("a" in _coconut_match_kwargs)):  #181 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0]  #181 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("a")  #181 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_9, P if TYPE_CHECKING or _coconut_type(P) is _coconut_type else _coconut_checkable(P)):  #181 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_fields(_coconut_match_temp_9, P, 'P', 1)  # type: _coconut_matched_fields  #181 (line in Coconut source)
                    _coconut_match_set_name_a = _coconut_match_temp_10  #181 (line in Coconut source)
                    if _coconut_match_temp_11 is not None:  #181 (line in Coconut source)
                        _coconut_match_set_name_v = _coconut_match_temp_11[0]  #181 (line in Coconut source)
                        if not _coconut_match_kwargs:  #181 (line in Coconut source)
                            _coconut_match_check_1 = True  #181 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_11 is None:  #181 (line in Coconut source)
                        _coconut_match_check_1 = None  #181 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_9, P, 'P', 1, ())  #181 (line in Coconut source)
            if _coconut_match_check_1:  #181 (line in Coconut source)
                v = _coconut_match_set_name_v  #181 (line in Coconut source)
                a = _coconut_match_set_name_a  #181 (line in Coconut source)

                return T.cast(T.Any, Point(_set_theta(v, a)))  #181 (line in Coconut source)

        if not _coconut_match_check_1:  #182 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #182 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("a" in _coconut_match_kwargs)):  #182 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #182 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("a")  #182 (line in Coconut source)
                if (defines)(_coconut_match_temp_12, "__withTheta__"):  #182 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_12  #182 (line in Coconut source)
                    _coconut_match_set_name_a = _coconut_match_temp_13  #182 (line in Coconut source)
                    if not _coconut_match_kwargs:  #182 (line in Coconut source)
                        _coconut_match_check_1 = True  #182 (line in Coconut source)
            if _coconut_match_check_1:  #182 (line in Coconut source)
                x = _coconut_match_set_name_x  #182 (line in Coconut source)
                a = _coconut_match_set_name_a  #182 (line in Coconut source)

                return _coconut_tail_call_of(method(x, "__withTheta__"))(a)  #182 (line in Coconut source)

        if not _coconut_match_check_1:  #183 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #183 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("x" not in _coconut_match_kwargs):  #183 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_args[0]  #183 (line in Coconut source)
                if not _coconut_match_kwargs:  #183 (line in Coconut source)
                    _coconut_match_check_1 = True  #183 (line in Coconut source)
            if _coconut_match_check_1:  #183 (line in Coconut source)
                x = _coconut_match_set_name_x  #183 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("HasTheta", x)  #183 (line in Coconut source)





        if not _coconut_match_check_1:  #176 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _set_theta[A]', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_1)  #176 (line in Coconut source)




_theta = lens(_get_theta, _set_theta)  #188 (line in Coconut source)


__all__ = [  #191 (line in Coconut source)
    "Angle",  #192 (line in Coconut source)
    "rad",  #193 (line in Coconut source)
    "turn",  #194 (line in Coconut source)
    "deg", "_coconut_op_U40_U40",  #195 (line in Coconut source)
    "fullTurn",  #197 (line in Coconut source)
    "halfTurn",  #198 (line in Coconut source)
    "quarterTurn",  #199 (line in Coconut source)
    "angleRatio",  #200 (line in Coconut source)
    "sinA",  #201 (line in Coconut source)
    "cosA",  #202 (line in Coconut source)
    "tanA",  #203 (line in Coconut source)
    "asinA",  #204 (line in Coconut source)
    "acosA",  #205 (line in Coconut source)
    "atanA",  #206 (line in Coconut source)
    "atan2A",  #207 (line in Coconut source)
    "angleBetween",  #208 (line in Coconut source)
    "normalizeAngle",  #209 (line in Coconut source)
    "rotation",  #210 (line in Coconut source)
    "rotate",  #211 (line in Coconut source)
    "_theta"]  #212 (line in Coconut source)
