#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xe31112d1

# Compiled with Coconut version 3.4.0-post_dev34
# This file was compiled from ../../../prelude-source/Diagrams/Core/Transform.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Diagrams.Core.Transform (the diagrams-core package): affine transformations
of the plane, and applying them to anything Transformable.

    scale(2, V2(1, 2)) == V2(2, 4)
    transform(translation(V2(1, 0)) <> scaling(2), P(V2(1, 1))) == P(V2(3, 2))

A transformation t <> u does u, and then t. To make a type of your own
Transformable, define __transform__, which takes a transformation. Lists,
tuples, sets, the values of a mapping, and functions already are.

Haskell's diagrams can be in a space of any dimension. These are always in
the plane, and their vectors are V2s.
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



if TYPE_CHECKING:  #16 (line in Coconut source)
    import typing as T  #16 (line in Coconut source)
else:  #16 (line in Coconut source)
    try:  #16 (line in Coconut source)
        T = _coconut.typing  #16 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #16 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #16 (line in Coconut source)

import math as _math  #18 (line in Coconut source)

from prelude.base.classes import _is_plain_tuple  #20 (line in Coconut source)
from prelude.base.classes import rebuild  #20 (line in Coconut source)
from prelude.base.instances import defines  #21 (line in Coconut source)
from prelude.base.instances import method  #21 (line in Coconut source)
from prelude.base.instances import noInstance  #21 (line in Coconut source)
from prelude.Linear.Affine import Point  #22 (line in Coconut source)
from prelude.Linear.V2 import V2  #23 (line in Coconut source)


if TYPE_CHECKING:  #26 (line in Coconut source)
    Vector = _coconut.TypeAliasType("Vector", 'V2[float]')  # type: _coconut.typing.TypeAlias  #26 (line in Coconut source)
else:  #26 (line in Coconut source)
    Vector = _coconut_type_alias('Vector', 'V2[float]', _coconut.globals())  #26 (line in Coconut source)



_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #49 (line in Coconut source)
class Transformation(_coconut.typing.NamedTuple("Transformation", [("xx", 'float'), ("xy", 'float'), ("yx", 'float'), ("yy", 'float'), ("dx", 'float'), ("dy", 'float')])):  #29 (line in Coconut source)
    """
    data Transformation v n
    -- takes V2(x, y) to V2(xx * x + xy * y, yx * x + yy * y), and a point there and then by V2(dx, dy)
    """  #33 (line in Coconut source)

    __slots__ = ()  #29 (line in Coconut source)
    _coconut_is_data = True  #29 (line in Coconut source)
    __match_args__ = ('xx', 'xy', 'yx', 'yy', 'dx', 'dy')  #29 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #29 (line in Coconut source)
    def __eq__(self, other):  #29 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #29 (line in Coconut source)
    def __hash__(self):  #29 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #29 (line in Coconut source)
    if not TYPE_CHECKING:  #29 (line in Coconut source)
        xx: float  #29 (line in Coconut source)
        xy: float  #29 (line in Coconut source)
        yx: float  #29 (line in Coconut source)
        yy: float  #29 (line in Coconut source)
        dx: float  #29 (line in Coconut source)
        dy: float  #29 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #29 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #29 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #29 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #29 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #29 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (xx, xy, yx, yy, dx, dy,) = _coconut.data_field_getters(6)  #29 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #29 (line in Coconut source)

    def __mappend__(self, other: Transformation) -> Transformation:  #35 (line in Coconut source)
        return Transformation(  #35 (line in Coconut source)
            self.xx * other.xx + self.xy * other.yx,  #36 (line in Coconut source)
            self.xx * other.xy + self.xy * other.yy,  #37 (line in Coconut source)
            self.yx * other.xx + self.yy * other.yx,  #38 (line in Coconut source)
            self.yx * other.xy + self.yy * other.yy,  #39 (line in Coconut source)
            self.xx * other.dx + self.xy * other.dy + self.dx,  #40 (line in Coconut source)
            self.yx * other.dx + self.yy * other.dy + self.dy)  #41 (line in Coconut source)


    @staticmethod  #44 (line in Coconut source)
    def __mempty__() -> Transformation:  #45 (line in Coconut source)
        return identity  #45 (line in Coconut source)


    @_coconut_tco  #47 (line in Coconut source)
    def __transform__(self, t: Transformation) -> Transformation:  #47 (line in Coconut source)
        return _coconut_tail_call_of(t.__mappend__)(self)  #47 (line in Coconut source)


    @_coconut_tco  #49 (line in Coconut source)
    def __act__(self, x: _coconut_typevar_A_0) -> _coconut_typevar_A_0:  #49 (line in Coconut source)
        return _coconut_tail_call_of(transform)(self, x)  #49 (line in Coconut source)


#: the transformation that leaves everything where it is (Haskell's mempty)

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('xx', 'xy', 'yx', 'yy', 'dx', 'dy'))  #49 (line in Coconut source)

identity = Transformation(1, 0, 0, 1, 0, 0)  #53 (line in Coconut source)


def fromLinear(func: _coconut.typing.Callable[[Vector], Vector]) -> Transformation:  #56 (line in Coconut source)
    """
    fromLinear :: (v n :-: v n) -> (v n :-: v n) -> Transformation v n
    -- from a function that has to be linear, whose inverse doesn't need to be
    --  given as it does in Haskell
    """  #61 (line in Coconut source)
    x, y = func(V2(1, 0)), func(V2(0, 1))  #62 (line in Coconut source)
    return Transformation(x.x, y.x, x.y, y.y, 0, 0)  #63 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromLinear)  #56 (line in Coconut source)


def determinant(t: Transformation) -> float:  #66 (line in Coconut source)
    """
    determinant :: Transformation v n -> n
    """  #69 (line in Coconut source)
    return t.xx * t.yy - t.xy * t.yx  #70 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(determinant)  #66 (line in Coconut source)


def inv(t: Transformation) -> Transformation:  #73 (line in Coconut source)
    """
    inv :: Transformation v n -> Transformation v n
    -- what undoes a transformation
    """  #77 (line in Coconut source)
    d = determinant(t)  #78 (line in Coconut source)
    if d == 0:  #79 (line in Coconut source)
        raise ValueError(f"inv: {t!r} can't be undone, since it flattens the plane")  #80 (line in Coconut source)
    return Transformation(  #81 (line in Coconut source)
        t.yy / d, -t.xy / d, -t.yx / d, t.xx / d, (t.xy * t.dy - t.yy * t.dx) / d, (t.yx * t.dx - t.xx * t.dy) / d)  #82 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(inv)  #73 (line in Coconut source)


def transp(t: Transformation) -> Transformation:  #86 (line in Coconut source)
    """
    transp :: Transformation v n -> v n :-: v n
    -- the transpose of its linear part
    """  #90 (line in Coconut source)
    return Transformation(t.xx, t.yx, t.xy, t.yy, 0, 0)  #91 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(transp)  #86 (line in Coconut source)


@_coconut_tco  #94 (line in Coconut source)
def transl(t: Transformation) -> Vector:  #94 (line in Coconut source)
    """
    transl :: Transformation v n -> v n
    -- how it moves the origin
    """  #98 (line in Coconut source)
    return _coconut_tail_call_of(V2)(t.dx, t.dy)  #99 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(transl)  #94 (line in Coconut source)


@_coconut_tco  #102 (line in Coconut source)
def dropTransl(t: Transformation) -> Transformation:  #102 (line in Coconut source)
    """
    dropTransl :: Transformation v n -> Transformation v n
    """  #105 (line in Coconut source)
    return _coconut_tail_call_of(t._replace)(dx=0, dy=0)  #106 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dropTransl)  #102 (line in Coconut source)


@_coconut_tco  #109 (line in Coconut source)
def apply(t: Transformation, v: Vector) -> Vector:  #109 (line in Coconut source)
    """
    apply :: Transformation v n -> v n -> v n
    -- to a vector, which isn't anywhere, so that moving it does nothing
    """  #113 (line in Coconut source)
    return _coconut_tail_call_of(V2)(t.xx * v.x + t.xy * v.y, t.yx * v.x + t.yy * v.y)  #114 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(apply)  #109 (line in Coconut source)


@_coconut_tco  #117 (line in Coconut source)
def papply(t: Transformation, p: Point) -> Point:  #117 (line in Coconut source)
    """
    papply :: Transformation v n -> Point v n -> Point v n
    """  #120 (line in Coconut source)
    return _coconut_tail_call_of(Point)(V2(t.xx * p.unP.x + t.xy * p.unP.y + t.dx, t.yx * p.unP.x + t.yy * p.unP.y + t.dy))  #121 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(papply)  #117 (line in Coconut source)


def onBasis(t: Transformation) -> (_coconut.typing.Tuple[T.List[Vector], Vector]):  #124 (line in Coconut source)
    """
    onBasis :: Transformation v n -> ([v n], v n)
    -- where it takes V2(1, 0) and V2(0, 1), and how it moves the origin
    """  #128 (line in Coconut source)
    return ([V2(t.xx, t.yx), V2(t.xy, t.yy)], transl(t))  #129 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(onBasis)  #124 (line in Coconut source)


def matrixHomRep(t: Transformation) -> T.List[T.List[float]]:  #132 (line in Coconut source)
    """
    matrixHomRep :: Transformation v n -> [[n]]
    """  #135 (line in Coconut source)
    return [[t.xx, t.yx], [t.xy, t.yy], [t.dx, t.dy]]  #136 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(matrixHomRep)  #132 (line in Coconut source)


def isReflection(t: Transformation) -> bool:  #139 (line in Coconut source)
    """
    isReflection :: Transformation v n -> Bool
    -- if it turns things over
    """  #143 (line in Coconut source)
    return determinant(t) < 0  #144 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isReflection)  #139 (line in Coconut source)


@_coconut_tco  #147 (line in Coconut source)
def avgScale(t: Transformation) -> float:  #147 (line in Coconut source)
    """
    avgScale :: Transformation v n -> n
    -- how much larger it makes things on average: the square root of how much
    --  it does their areas
    """  #152 (line in Coconut source)
    return _coconut_tail_call_of(_math.sqrt)(abs(determinant(t)))  #153 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(avgScale)  #147 (line in Coconut source)


if TYPE_CHECKING:  #156 (line in Coconut source)
    _coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #156 (line in Coconut source)
    @_coconut_tco  #156 (line in Coconut source)
    def transform(t: Transformation, x: _coconut_typevar_A_1) -> _coconut_typevar_A_1:  #156 (line in Coconut source)
        """
    transform :: Transformable t => Transformation v n -> t -> t
    """  #156 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #156 (line in Coconut source)
else:  #156 (line in Coconut source)
    @_coconut_tco  #156 (line in Coconut source)
    @_coconut_match_params('0 t, x', {"t": 'Transformation'})  #159 (line in Coconut source)
    def transform(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #156 (line in Coconut source)
        """
    transform :: Transformable t => Transformation v n -> t -> t
    """  #156 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #156 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #156 (line in Coconut source)

        if TYPE_CHECKING:  #156 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #156 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #156 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #156 (line in Coconut source)
        if not _coconut_match_check_0:  #161 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #161 (line in Coconut source)
            if TYPE_CHECKING:  #161 (line in Coconut source)
                _coconut_match_set_name_t = _coconut_sentinel  #161 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_sentinel  #161 (line in Coconut source)
                t = _coconut_sentinel  #161 (line in Coconut source)
                v = _coconut_sentinel  #161 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("t" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("v" in _coconut_match_kwargs)):  #161 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("t")  #161 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("v")  #161 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_1, V2):  #161 (line in Coconut source)
                    _coconut_match_set_name_t = _coconut_match_temp_0  #161 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_match_temp_1  #161 (line in Coconut source)
                    if not _coconut_match_kwargs:  #161 (line in Coconut source)
                        _coconut_match_check_0 = True  #161 (line in Coconut source)
            if _coconut_match_check_0:  #161 (line in Coconut source)
                t = _coconut_match_set_name_t  #161 (line in Coconut source)
                v = _coconut_match_set_name_v  #161 (line in Coconut source)

                return _coconut_tail_call_of(T.cast)(T.Any, apply(t, v))  #161 (line in Coconut source)

        if not _coconut_match_check_0:  #162 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #162 (line in Coconut source)
            if TYPE_CHECKING:  #162 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #162 (line in Coconut source)
                _coconut_match_set_name_t = _coconut_sentinel  #162 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_sentinel  #162 (line in Coconut source)
                t = _coconut_sentinel  #162 (line in Coconut source)
                p = _coconut_sentinel  #162 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("t" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("p" in _coconut_match_kwargs)):  #162 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("t")  #162 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("p")  #162 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_3, Point):  #162 (line in Coconut source)
                    _coconut_match_set_name_t = _coconut_match_temp_2  #162 (line in Coconut source)
                    _coconut_match_set_name_p = _coconut_match_temp_3  #162 (line in Coconut source)
                    if not _coconut_match_kwargs:  #162 (line in Coconut source)
                        _coconut_match_check_0 = True  #162 (line in Coconut source)
            if _coconut_match_check_0:  #162 (line in Coconut source)
                t = _coconut_match_set_name_t  #162 (line in Coconut source)
                p = _coconut_match_set_name_p  #162 (line in Coconut source)

                return _coconut_tail_call_of(T.cast)(T.Any, papply(t, p))  #162 (line in Coconut source)

        if not _coconut_match_check_0:  #163 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #163 (line in Coconut source)
            if TYPE_CHECKING:  #163 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #163 (line in Coconut source)
                _coconut_match_set_name_t = _coconut_sentinel  #163 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #163 (line in Coconut source)
                t = _coconut_sentinel  #163 (line in Coconut source)
                x = _coconut_sentinel  #163 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("t" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #163 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("t")  #163 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #163 (line in Coconut source)
                _coconut_match_set_name_t = _coconut_match_temp_4  #163 (line in Coconut source)
                if (defines)(_coconut_match_temp_5, "__transform__"):  #163 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_5  #163 (line in Coconut source)
                    if not _coconut_match_kwargs:  #163 (line in Coconut source)
                        _coconut_match_check_0 = True  #163 (line in Coconut source)
            if _coconut_match_check_0:  #163 (line in Coconut source)
                t = _coconut_match_set_name_t  #163 (line in Coconut source)
                x = _coconut_match_set_name_x  #163 (line in Coconut source)

                return _coconut_tail_call_of(method(x, "__transform__"))(t)  #163 (line in Coconut source)

        if not _coconut_match_check_0:  #164 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #164 (line in Coconut source)
            if TYPE_CHECKING:  #164 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #164 (line in Coconut source)
                _coconut_match_set_name_t = _coconut_sentinel  #164 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_sentinel  #164 (line in Coconut source)
                t = _coconut_sentinel  #164 (line in Coconut source)
                xs = _coconut_sentinel  #164 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("t" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("xs" in _coconut_match_kwargs)):  #164 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("t")  #164 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("xs")  #164 (line in Coconut source)
                _coconut_match_set_name_t = _coconut_match_temp_6  #164 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_7, (list, set, frozenset)):  #164 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_7  #164 (line in Coconut source)
                    if not _coconut_match_kwargs:  #164 (line in Coconut source)
                        _coconut_match_check_0 = True  #164 (line in Coconut source)
            if _coconut_match_check_0:  #164 (line in Coconut source)
                t = _coconut_match_set_name_t  #164 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #164 (line in Coconut source)

                return _coconut_tail_call_of(rebuild)(xs, (transform(t, x) for x in xs))  #164 (line in Coconut source)

        if not _coconut_match_check_0:  #165 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #165 (line in Coconut source)
            if TYPE_CHECKING:  #165 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #165 (line in Coconut source)
                _coconut_match_set_name_t = _coconut_sentinel  #165 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_sentinel  #165 (line in Coconut source)
                t = _coconut_sentinel  #165 (line in Coconut source)
                xs = _coconut_sentinel  #165 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("t" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("xs" in _coconut_match_kwargs)):  #165 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("t")  #165 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("xs")  #165 (line in Coconut source)
                _coconut_match_set_name_t = _coconut_match_temp_8  #165 (line in Coconut source)
                if (_is_plain_tuple)(_coconut_match_temp_9):  #165 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_9  #165 (line in Coconut source)
                    if not _coconut_match_kwargs:  #165 (line in Coconut source)
                        _coconut_match_check_0 = True  #165 (line in Coconut source)
            if _coconut_match_check_0:  #165 (line in Coconut source)
                t = _coconut_match_set_name_t  #165 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #165 (line in Coconut source)

                return _coconut_tail_call_of(T.cast)(T.Any, tuple((transform(t, x) for x in xs)))  #165 (line in Coconut source)

        if not _coconut_match_check_0:  #166 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #166 (line in Coconut source)
            if TYPE_CHECKING:  #166 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #166 (line in Coconut source)
                _coconut_match_set_name_t = _coconut_sentinel  #166 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_sentinel  #166 (line in Coconut source)
                t = _coconut_sentinel  #166 (line in Coconut source)
                xs = _coconut_sentinel  #166 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("t" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("xs" in _coconut_match_kwargs)):  #166 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("t")  #166 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("xs")  #166 (line in Coconut source)
                _coconut_match_set_name_t = _coconut_match_temp_10  #166 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_11, T.Mapping):  #166 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_11  #166 (line in Coconut source)
                    if not _coconut_match_kwargs:  #166 (line in Coconut source)
                        _coconut_match_check_0 = True  #166 (line in Coconut source)
            if _coconut_match_check_0:  #166 (line in Coconut source)
                t = _coconut_match_set_name_t  #166 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #166 (line in Coconut source)

                return _coconut_tail_call_of(T.cast)(T.Any, rebuild(xs, ((k, transform(t, x)) for k, x in xs.items())))  #166 (line in Coconut source)

        if not _coconut_match_check_0:  #167 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #167 (line in Coconut source)
            if TYPE_CHECKING:  #167 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #167 (line in Coconut source)
                _coconut_match_set_name_t = _coconut_sentinel  #167 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #167 (line in Coconut source)
                t = _coconut_sentinel  #167 (line in Coconut source)
                func = _coconut_sentinel  #167 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("t" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #167 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("t")  #167 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #167 (line in Coconut source)
                _coconut_match_set_name_t = _coconut_match_temp_12  #167 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_13  #167 (line in Coconut source)
                if not _coconut_match_kwargs:  #167 (line in Coconut source)
                    _coconut_match_check_0 = True  #167 (line in Coconut source)
            if _coconut_match_check_0:  #167 (line in Coconut source)
                t = _coconut_match_set_name_t  #167 (line in Coconut source)
                func = _coconut_match_set_name_func  #167 (line in Coconut source)
                if callable(func):  #167 (line in Coconut source)

                    return _coconut_tail_call_of(T.cast)(T.Any, lambda x: transform(t, func(transform(inv(t), x))))  #167 (line in Coconut source)
                else:  #167 (line in Coconut source)
                    _coconut_match_check_0 = False  #167 (line in Coconut source)

        if not _coconut_match_check_0:  #168 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #168 (line in Coconut source)
            if TYPE_CHECKING:  #168 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #168 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #168 (line in Coconut source)
                x = _coconut_sentinel  #168 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #168 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #168 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_14  #168 (line in Coconut source)
                if not _coconut_match_kwargs:  #168 (line in Coconut source)
                    _coconut_match_check_0 = True  #168 (line in Coconut source)
            if _coconut_match_check_0:  #168 (line in Coconut source)
                x = _coconut_match_set_name_x  #168 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("Transformable", x)  #168 (line in Coconut source)



        if _coconut_match_check_0 is False:  #156 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def transform[A]:', _coconut_match_args, _coconut_match_kwargs)  #156 (line in Coconut source)




_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #171 (line in Coconut source)
if TYPE_CHECKING:  #171 (line in Coconut source)
    class _coconut_data_fields_TransInv(_coconut.typing.Tuple['_coconut_typevar_A_2'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_2]):  #171 (line in Coconut source)
        __match_args__ = ('unTransInv',)  #171 (line in Coconut source)
        def __new__(cls, unTransInv: '_coconut_typevar_A_2'):  #171 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #171 (line in Coconut source)
        @_coconut.property  #171 (line in Coconut source)
        def unTransInv(self) -> '_coconut_typevar_A_2':  #171 (line in Coconut source)
            raise _coconut.NotImplementedError()  #171 (line in Coconut source)
else:  #171 (line in Coconut source)
    class _coconut_data_fields_TransInv(_coconut.typing.NamedTuple("TransInv", [("unTransInv", '_coconut_typevar_A_2')]), _coconut.typing.Generic[_coconut_typevar_A_2]):  #171 (line in Coconut source)
        __slots__ = ()  #171 (line in Coconut source)
class TransInv(_coconut_data_fields_TransInv[_coconut_typevar_A_2], _coconut.typing.Generic[_coconut_typevar_A_2]):  #171 (line in Coconut source)
    """
    newtype TransInv t = TransInv t
    -- something that isn't changed by being moved
    """  #175 (line in Coconut source)

    __slots__ = ()  #171 (line in Coconut source)
    _coconut_is_data = True  #171 (line in Coconut source)
    __match_args__ = ('unTransInv',)  #171 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #171 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #171 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #171 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #171 (line in Coconut source)
    def __eq__(self, other):  #171 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #171 (line in Coconut source)
    def __hash__(self):  #171 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #171 (line in Coconut source)
    if not TYPE_CHECKING:  #171 (line in Coconut source)
        unTransInv: _coconut_typevar_A_2  #171 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #171 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #171 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #171 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #171 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #171 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (unTransInv,) = _coconut.data_field_getters(1)  #171 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #171 (line in Coconut source)

    def __transform__(self, t: Transformation) -> TransInv[_coconut_typevar_A_2]:  #177 (line in Coconut source)
        return TransInv(transform(dropTransl(t), self.unTransInv))  #177 (line in Coconut source)


    def __moveOriginTo__(self, _: Point) -> TransInv[_coconut_typevar_A_2]:  #179 (line in Coconut source)
        return self  #179 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('unTransInv',))  #179 (line in Coconut source)

def translation(v: Vector) -> Transformation:  #182 (line in Coconut source)
    """
    translation :: v n -> Transformation v n
    """  #185 (line in Coconut source)
    return Transformation(1, 0, 0, 1, v.x, v.y)  #186 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(translation)  #182 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #189 (line in Coconut source)

@_coconut_tco  #189 (line in Coconut source)
def translate(v: Vector, x: _coconut_typevar_A_3) -> _coconut_typevar_A_3:  #189 (line in Coconut source)
    """
    translate :: Transformable t => v n -> t -> t
    """  #192 (line in Coconut source)
    return _coconut_tail_call_of(transform)(translation(v), x)  #193 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(translate)  #189 (line in Coconut source)


def scaling(s: float) -> Transformation:  #196 (line in Coconut source)
    """
    scaling :: n -> Transformation v n
    """  #199 (line in Coconut source)
    return Transformation(s, 0, 0, s, 0, 0)  #200 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scaling)  #196 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #203 (line in Coconut source)

@_coconut_tco  #203 (line in Coconut source)
def scale(s: float, x: _coconut_typevar_A_4) -> _coconut_typevar_A_4:  #203 (line in Coconut source)
    """
    scale :: Transformable a => n -> a -> a
    -- by the same amount in every direction
    """  #207 (line in Coconut source)
    if s == 0:  #208 (line in Coconut source)
        raise ValueError("scale: can't scale by zero")  #209 (line in Coconut source)
    return _coconut_tail_call_of(transform)(scaling(s), x)  #210 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scale)  #203 (line in Coconut source)


@_coconut_tco  #213 (line in Coconut source)
def conjugate(t: Transformation, u: Transformation) -> Transformation:  #213 (line in Coconut source)
    """
    conjugate :: Transformation v n -> Transformation v n -> Transformation v n
    -- does t, then u, and then undoes t
    """  #217 (line in Coconut source)
    return _coconut_tail_call_of(inv(t).__mappend__(u).__mappend__)(t)  #218 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(conjugate)  #213 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #221 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #221 (line in Coconut source)

def underT(func: _coconut.typing.Callable[[_coconut_typevar_A_5], _coconut_typevar_B_0], t: Transformation) -> _coconut.typing.Callable[[_coconut_typevar_A_5], _coconut_typevar_B_0]:  #221 (line in Coconut source)
    """
    underT :: (a -> b) -> Transformation v n -> a -> b
    -- what func does if everything has been transformed first, undone after it
    """  #225 (line in Coconut source)
    return lambda x: transform(inv(t), func(transform(t, x)))  #226 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(underT)  #221 (line in Coconut source)


__all__ = [  #229 (line in Coconut source)
    "Vector",  #230 (line in Coconut source)
    "Transformation",  #231 (line in Coconut source)
    "identity",  #232 (line in Coconut source)
    "fromLinear",  #233 (line in Coconut source)
    "determinant",  #234 (line in Coconut source)
    "inv",  #235 (line in Coconut source)
    "transp",  #236 (line in Coconut source)
    "transl",  #237 (line in Coconut source)
    "dropTransl",  #238 (line in Coconut source)
    "apply",  #239 (line in Coconut source)
    "papply",  #240 (line in Coconut source)
    "onBasis",  #241 (line in Coconut source)
    "matrixHomRep",  #242 (line in Coconut source)
    "isReflection",  #243 (line in Coconut source)
    "avgScale",  #244 (line in Coconut source)
    "transform",  #245 (line in Coconut source)
    "TransInv",  #246 (line in Coconut source)
    "translation",  #247 (line in Coconut source)
    "translate",  #248 (line in Coconut source)
    "scaling",  #249 (line in Coconut source)
    "scale",  #250 (line in Coconut source)
    "conjugate",  #251 (line in Coconut source)
    "underT"]  #252 (line in Coconut source)
