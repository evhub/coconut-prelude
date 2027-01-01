#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x2c4b62d8

# Compiled with Coconut version 3.4.0-post_dev142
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
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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



if TYPE_CHECKING:  #16 (line in Coconut source)
    import typing as T  #16 (line in Coconut source)
else:  #16 (line in Coconut source)
    try:  #16 (line in Coconut source)
        T = _coconut.typing  #16 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #16 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #16 (line in Coconut source)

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
class Transformation(_coconut.NamedTuple("Transformation", [("xx", 'float'), ("xy", 'float'), ("yx", 'float'), ("yy", 'float'), ("dx", 'float'), ("dy", 'float')])):  #29 (line in Coconut source)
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
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #29 (line in Coconut source)
    def __hash__(self):  #29 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #29 (line in Coconut source)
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
        t.yy / d,  #82 (line in Coconut source)
        -t.xy / d,  #83 (line in Coconut source)
        -t.yx / d,  #84 (line in Coconut source)
        t.xx / d,  #85 (line in Coconut source)
        (t.xy * t.dy - t.yy * t.dx) / d,  #86 (line in Coconut source)
        (t.yx * t.dx - t.xx * t.dy) / d)  #87 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(inv)  #73 (line in Coconut source)


def transp(t: Transformation) -> Transformation:  #91 (line in Coconut source)
    """
    transp :: Transformation v n -> v n :-: v n
    -- the transpose of its linear part
    """  #95 (line in Coconut source)
    return Transformation(t.xx, t.yx, t.xy, t.yy, 0, 0)  #96 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(transp)  #91 (line in Coconut source)


@_coconut_tco  #99 (line in Coconut source)
def transl(t: Transformation) -> Vector:  #99 (line in Coconut source)
    """
    transl :: Transformation v n -> v n
    -- how it moves the origin
    """  #103 (line in Coconut source)
    return _coconut_tail_call_of(V2)(t.dx, t.dy)  #104 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(transl)  #99 (line in Coconut source)


@_coconut_tco  #107 (line in Coconut source)
def dropTransl(t: Transformation) -> Transformation:  #107 (line in Coconut source)
    """
    dropTransl :: Transformation v n -> Transformation v n
    """  #110 (line in Coconut source)
    return _coconut_tail_call_of(t._replace)(dx=0, dy=0)  #111 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dropTransl)  #107 (line in Coconut source)


@_coconut_tco  #114 (line in Coconut source)
def apply(t: Transformation, v: Vector) -> Vector:  #114 (line in Coconut source)
    """
    apply :: Transformation v n -> v n -> v n
    -- to a vector, which isn't anywhere, so that moving it does nothing
    """  #118 (line in Coconut source)
    return _coconut_tail_call_of(V2)(t.xx * v.x + t.xy * v.y, t.yx * v.x + t.yy * v.y)  #119 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(apply)  #114 (line in Coconut source)


@_coconut_tco  #122 (line in Coconut source)
def papply(t: Transformation, p: Point) -> Point:  #122 (line in Coconut source)
    """
    papply :: Transformation v n -> Point v n -> Point v n
    """  #125 (line in Coconut source)
    return _coconut_tail_call_of(Point)(  #126 (line in Coconut source)
        V2(  #127 (line in Coconut source)
            t.xx * p.unP.x + t.xy * p.unP.y + t.dx,  #128 (line in Coconut source)
            t.yx * p.unP.x + t.yy * p.unP.y + t.dy))  #129 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(papply)  #122 (line in Coconut source)


def onBasis(t: Transformation) -> (_coconut.typing.Tuple[T.List[Vector], Vector]):  #134 (line in Coconut source)
    """
    onBasis :: Transformation v n -> ([v n], v n)
    -- where it takes V2(1, 0) and V2(0, 1), and how it moves the origin
    """  #138 (line in Coconut source)
    return ([V2(t.xx, t.yx), V2(t.xy, t.yy)], transl(t))  #139 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(onBasis)  #134 (line in Coconut source)


def matrixHomRep(t: Transformation) -> T.List[T.List[float]]:  #142 (line in Coconut source)
    """
    matrixHomRep :: Transformation v n -> [[n]]
    """  #145 (line in Coconut source)
    return [[t.xx, t.yx], [t.xy, t.yy], [t.dx, t.dy]]  #146 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(matrixHomRep)  #142 (line in Coconut source)


def isReflection(t: Transformation) -> bool:  #149 (line in Coconut source)
    """
    isReflection :: Transformation v n -> Bool
    -- if it turns things over
    """  #153 (line in Coconut source)
    return determinant(t) < 0  #154 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isReflection)  #149 (line in Coconut source)


@_coconut_tco  #157 (line in Coconut source)
def avgScale(t: Transformation) -> float:  #157 (line in Coconut source)
    """
    avgScale :: Transformation v n -> n
    -- how much larger it makes things on average: the square root of how much
    --  it does their areas
    """  #162 (line in Coconut source)
    return _coconut_tail_call_of(_math.sqrt)(abs(determinant(t)))  #163 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(avgScale)  #157 (line in Coconut source)


if TYPE_CHECKING:  #166 (line in Coconut source)
    _coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #166 (line in Coconut source)
    @_coconut_tco  #166 (line in Coconut source)
    def transform(t: Transformation, x: _coconut_typevar_A_1) -> _coconut_typevar_A_1:  #166 (line in Coconut source)
        """
    transform :: Transformable t => Transformation v n -> t -> t
    """  #166 (line in Coconut source)

        _coconut_case_instance_0 = _coconut.instance_of(V2, _coconut.typing.cast(V2, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #171 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_0):  #171 (line in Coconut source)
            v = x  #171 (line in Coconut source)
            return T.cast(T.Any, apply(t, v))  #171 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(Point, _coconut.typing.cast(Point, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #172 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_1):  #172 (line in Coconut source)
            p = x  #172 (line in Coconut source)
            return T.cast(T.Any, papply(t, p))  #172 (line in Coconut source)
        if _coconut.bool():  #173 (line in Coconut source)
            _coconut_case_x_0 = _coconut_sentinel  #173 (line in Coconut source)
            return method(_coconut_case_x_0, "__transform__")(t)  #173 (line in Coconut source)
        if _coconut.bool():  #174 (line in Coconut source)
            _coconut_case_xs_0 = _coconut_sentinel  #174 (line in Coconut source)
            return rebuild(  #174 (line in Coconut source)
                _coconut_case_xs_0, (transform(t, x) for x in _coconut_case_xs_0))  #175 (line in Coconut source)
        if _coconut.bool():  #177 (line in Coconut source)
            _coconut_case_xs_1 = _coconut_sentinel  #177 (line in Coconut source)
            return T.cast(T.Any, tuple((transform(t, x) for x in _coconut_case_xs_1)))  #177 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(T.Mapping, _coconut.typing.cast(T.Mapping, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #178 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_2):  #179 (line in Coconut source)
            _coconut_case_xs_2 = _coconut_sentinel  #178 (line in Coconut source)
            return T.cast(  #178 (line in Coconut source)
                T.Any, rebuild(_coconut_case_xs_2, ((k, transform(t, x)) for k, x in _coconut_case_xs_2.items())))  #179 (line in Coconut source)
        func = _coconut_sentinel  #181 (line in Coconut source)
        if callable(func):  #181 (line in Coconut source)
            return T.cast(  #181 (line in Coconut source)
                T.Any, lambda x: transform(t, func(transform(inv(t), x))))  #182 (line in Coconut source)
        _coconut_case_x_1 = _coconut_sentinel  #184 (line in Coconut source)
        return noInstance("Transformable", _coconut_case_x_1)  #184 (line in Coconut source)


else:  #166 (line in Coconut source)
    @_coconut_tco  #166 (line in Coconut source)
    @_coconut_match_params('0 t, x', {"t": 'Transformation'})  #166 (line in Coconut source)
    def transform(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #166 (line in Coconut source)
        """
    transform :: Transformable t => Transformation v n -> t -> t
    """  #166 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #166 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #166 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #166 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #166 (line in Coconut source)
        if not _coconut_match_check_0:  #171 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #171 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("t" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("v" in _coconut_match_kwargs)):  #171 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("t")  #171 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("v")  #171 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_1, V2 if TYPE_CHECKING or _coconut_type(V2) is _coconut_type else _coconut_checkable(V2)):  #171 (line in Coconut source)
                    _coconut_match_set_name_t = _coconut_match_temp_0  #171 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_match_temp_1  #171 (line in Coconut source)
                    if not _coconut_match_kwargs:  #171 (line in Coconut source)
                        _coconut_match_check_0 = True  #171 (line in Coconut source)
            if _coconut_match_check_0:  #171 (line in Coconut source)
                t = _coconut_match_set_name_t  #171 (line in Coconut source)
                v = _coconut_match_set_name_v  #171 (line in Coconut source)

                return T.cast(T.Any, apply(t, v))  #171 (line in Coconut source)

        if not _coconut_match_check_0:  #172 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #172 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("t" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("p" in _coconut_match_kwargs)):  #172 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("t")  #172 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("p")  #172 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_3, Point if TYPE_CHECKING or _coconut_type(Point) is _coconut_type else _coconut_checkable(Point)):  #172 (line in Coconut source)
                    _coconut_match_set_name_t = _coconut_match_temp_2  #172 (line in Coconut source)
                    _coconut_match_set_name_p = _coconut_match_temp_3  #172 (line in Coconut source)
                    if not _coconut_match_kwargs:  #172 (line in Coconut source)
                        _coconut_match_check_0 = True  #172 (line in Coconut source)
            if _coconut_match_check_0:  #172 (line in Coconut source)
                t = _coconut_match_set_name_t  #172 (line in Coconut source)
                p = _coconut_match_set_name_p  #172 (line in Coconut source)

                return T.cast(T.Any, papply(t, p))  #172 (line in Coconut source)

        if not _coconut_match_check_0:  #173 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #173 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("t" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #173 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("t")  #173 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #173 (line in Coconut source)
                _coconut_match_set_name_t = _coconut_match_temp_4  #173 (line in Coconut source)
                if (defines)(_coconut_match_temp_5, "__transform__"):  #173 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_5  #173 (line in Coconut source)
                    if not _coconut_match_kwargs:  #173 (line in Coconut source)
                        _coconut_match_check_0 = True  #173 (line in Coconut source)
            if _coconut_match_check_0:  #173 (line in Coconut source)
                t = _coconut_match_set_name_t  #173 (line in Coconut source)
                x = _coconut_match_set_name_x  #173 (line in Coconut source)

                return _coconut_tail_call_of(method(x, "__transform__"))(t)  #173 (line in Coconut source)

        if not _coconut_match_check_0:  #174 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #174 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("t" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("xs" in _coconut_match_kwargs)):  #174 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("t")  #174 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("xs")  #174 (line in Coconut source)
                _coconut_match_set_name_t = _coconut_match_temp_6  #174 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_7, (list, set, frozenset)):  #174 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_7  #174 (line in Coconut source)
                    if not _coconut_match_kwargs:  #174 (line in Coconut source)
                        _coconut_match_check_0 = True  #174 (line in Coconut source)
            if _coconut_match_check_0:  #174 (line in Coconut source)
                t = _coconut_match_set_name_t  #174 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #174 (line in Coconut source)

                return _coconut_tail_call_of(rebuild)(  #174 (line in Coconut source)
                    xs, (transform(t, x) for x in xs))  #175 (line in Coconut source)

        if not _coconut_match_check_0:  #177 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #177 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("t" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("xs" in _coconut_match_kwargs)):  #177 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("t")  #177 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("xs")  #177 (line in Coconut source)
                _coconut_match_set_name_t = _coconut_match_temp_8  #177 (line in Coconut source)
                if (_is_plain_tuple)(_coconut_match_temp_9):  #177 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_9  #177 (line in Coconut source)
                    if not _coconut_match_kwargs:  #177 (line in Coconut source)
                        _coconut_match_check_0 = True  #177 (line in Coconut source)
            if _coconut_match_check_0:  #177 (line in Coconut source)
                t = _coconut_match_set_name_t  #177 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #177 (line in Coconut source)

                return T.cast(T.Any, tuple((transform(t, x) for x in xs)))  #177 (line in Coconut source)

        if not _coconut_match_check_0:  #178 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #178 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("t" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("xs" in _coconut_match_kwargs)):  #178 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("t")  #178 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("xs")  #178 (line in Coconut source)
                _coconut_match_set_name_t = _coconut_match_temp_10  #178 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_11, T.Mapping):  #178 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_11  #178 (line in Coconut source)
                    if not _coconut_match_kwargs:  #178 (line in Coconut source)
                        _coconut_match_check_0 = True  #178 (line in Coconut source)
            if _coconut_match_check_0:  #178 (line in Coconut source)
                t = _coconut_match_set_name_t  #178 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #178 (line in Coconut source)

                return T.cast(  #178 (line in Coconut source)
                    T.Any, rebuild(xs, ((k, transform(t, x)) for k, x in xs.items())))  #179 (line in Coconut source)

        if not _coconut_match_check_0:  #181 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #181 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("t" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #181 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("t")  #181 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #181 (line in Coconut source)
                _coconut_match_set_name_t = _coconut_match_temp_12  #181 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_13  #181 (line in Coconut source)
                if not _coconut_match_kwargs:  #181 (line in Coconut source)
                    _coconut_match_check_0 = True  #181 (line in Coconut source)
            if _coconut_match_check_0:  #181 (line in Coconut source)
                t = _coconut_match_set_name_t  #181 (line in Coconut source)
                func = _coconut_match_set_name_func  #181 (line in Coconut source)
                if callable(func):  #181 (line in Coconut source)

                    return T.cast(  #181 (line in Coconut source)
                        T.Any, lambda x: transform(t, func(transform(inv(t), x))))  #182 (line in Coconut source)
                else:  #181 (line in Coconut source)
                    _coconut_match_check_0 = False  #181 (line in Coconut source)

        if not _coconut_match_check_0:  #184 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #184 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #184 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #184 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_14  #184 (line in Coconut source)
                if not _coconut_match_kwargs:  #184 (line in Coconut source)
                    _coconut_match_check_0 = True  #184 (line in Coconut source)
            if _coconut_match_check_0:  #184 (line in Coconut source)
                x = _coconut_match_set_name_x  #184 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("Transformable", x)  #184 (line in Coconut source)



        if _coconut_match_check_0 is False:  #166 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def transform[A]', _coconut_match_args, _coconut_match_kwargs)  #166 (line in Coconut source)




_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #187 (line in Coconut source)
if TYPE_CHECKING:  #187 (line in Coconut source)
    class _coconut_data_fields_TransInv(_coconut.typing.Tuple['_coconut_typevar_A_2'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_2]):  #187 (line in Coconut source)
        __match_args__ = ('unTransInv',)  #187 (line in Coconut source)
        def __new__(cls, unTransInv: '_coconut_typevar_A_2'):  #187 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #187 (line in Coconut source)
        @_coconut.property  #187 (line in Coconut source)
        def unTransInv(self) -> '_coconut_typevar_A_2':  #187 (line in Coconut source)
            raise _coconut.NotImplementedError()  #187 (line in Coconut source)
else:  #187 (line in Coconut source)
    class _coconut_data_fields_TransInv(_coconut.NamedTuple("TransInv", [("unTransInv", '_coconut_typevar_A_2')]), _coconut.typing.Generic[_coconut_typevar_A_2]):  #187 (line in Coconut source)
        __slots__ = ()  #187 (line in Coconut source)
class TransInv(_coconut_data_fields_TransInv[_coconut_typevar_A_2], _coconut.typing.Generic[_coconut_typevar_A_2]):  #187 (line in Coconut source)
    """
    newtype TransInv t = TransInv t
    -- something that isn't changed by being moved
    """  #191 (line in Coconut source)

    __slots__ = ()  #187 (line in Coconut source)
    _coconut_is_data = True  #187 (line in Coconut source)
    __match_args__ = ('unTransInv',)  #187 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #187 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #187 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #187 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #187 (line in Coconut source)
    def __eq__(self, other):  #187 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #187 (line in Coconut source)
    def __hash__(self):  #187 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #187 (line in Coconut source)
    if not TYPE_CHECKING:  #187 (line in Coconut source)
        unTransInv: _coconut_typevar_A_2  #187 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #187 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #187 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #187 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #187 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #187 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #187 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (unTransInv,) = _coconut.data_field_getters(1)  #187 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #187 (line in Coconut source)

    def __transform__(self, t: Transformation) -> TransInv[_coconut_typevar_A_2]:  #193 (line in Coconut source)
        return TransInv(  #193 (line in Coconut source)
            transform(dropTransl(t), self.unTransInv))  #194 (line in Coconut source)


    def __moveOriginTo__(self, _: Point) -> TransInv[_coconut_typevar_A_2]:  #197 (line in Coconut source)
        return self  #197 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('unTransInv',))  #197 (line in Coconut source)

def translation(v: Vector) -> Transformation:  #200 (line in Coconut source)
    """
    translation :: v n -> Transformation v n
    """  #203 (line in Coconut source)
    return Transformation(1, 0, 0, 1, v.x, v.y)  #204 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(translation)  #200 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #207 (line in Coconut source)

@_coconut_tco  #210 (line in Coconut source)
def translate(v: Vector, x: _coconut_typevar_A_3) -> _coconut_typevar_A_3:  #207 (line in Coconut source)
    """
    translate :: Transformable t => v n -> t -> t
    """  #210 (line in Coconut source)
    return _coconut_tail_call_of(transform)(translation(v), x)  #211 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(translate)  #207 (line in Coconut source)


def scaling(s: float) -> Transformation:  #214 (line in Coconut source)
    """
    scaling :: n -> Transformation v n
    """  #217 (line in Coconut source)
    return Transformation(s, 0, 0, s, 0, 0)  #218 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scaling)  #214 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #221 (line in Coconut source)

@_coconut_tco  #225 (line in Coconut source)
def scale(s: float, x: _coconut_typevar_A_4) -> _coconut_typevar_A_4:  #221 (line in Coconut source)
    """
    scale :: Transformable a => n -> a -> a
    -- by the same amount in every direction
    """  #225 (line in Coconut source)
    if s == 0:  #226 (line in Coconut source)
        raise ValueError("scale: can't scale by zero")  #227 (line in Coconut source)
    return _coconut_tail_call_of(transform)(scaling(s), x)  #228 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scale)  #221 (line in Coconut source)


@_coconut_tco  #231 (line in Coconut source)
def conjugate(t: Transformation, u: Transformation) -> Transformation:  #231 (line in Coconut source)
    """
    conjugate :: Transformation v n -> Transformation v n -> Transformation v n
    -- does t, then u, and then undoes t
    """  #235 (line in Coconut source)
    return _coconut_tail_call_of(inv(t).__mappend__(u).__mappend__)(t)  #236 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(conjugate)  #231 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #239 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #239 (line in Coconut source)

def underT(func: _coconut.typing.Callable[[_coconut_typevar_A_5], _coconut_typevar_B_0], t: Transformation) -> _coconut.typing.Callable[[_coconut_typevar_A_5], _coconut_typevar_B_0]:  #239 (line in Coconut source)
    """
    underT :: (a -> b) -> Transformation v n -> a -> b
    -- what func does if everything has been transformed first, undone after it
    """  #243 (line in Coconut source)
    return lambda x: transform(inv(t), func(transform(t, x)))  #244 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(underT)  #239 (line in Coconut source)


__all__ = [  #247 (line in Coconut source)
    "Vector",  #248 (line in Coconut source)
    "Transformation",  #249 (line in Coconut source)
    "identity",  #250 (line in Coconut source)
    "fromLinear",  #251 (line in Coconut source)
    "determinant",  #252 (line in Coconut source)
    "inv",  #253 (line in Coconut source)
    "transp",  #254 (line in Coconut source)
    "transl",  #255 (line in Coconut source)
    "dropTransl",  #256 (line in Coconut source)
    "apply",  #257 (line in Coconut source)
    "papply",  #258 (line in Coconut source)
    "onBasis",  #259 (line in Coconut source)
    "matrixHomRep",  #260 (line in Coconut source)
    "isReflection",  #261 (line in Coconut source)
    "avgScale",  #262 (line in Coconut source)
    "transform",  #263 (line in Coconut source)
    "TransInv",  #264 (line in Coconut source)
    "translation",  #265 (line in Coconut source)
    "translate",  #266 (line in Coconut source)
    "scaling",  #267 (line in Coconut source)
    "scale",  #268 (line in Coconut source)
    "conjugate",  #269 (line in Coconut source)
    "underT"]  #270 (line in Coconut source)
