#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x6214c70d

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Data/Geometry/BezierSpline.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Geometry.BezierSpline: Bézier curves, of any degree and dimension.

    curve = BezierSpline([Point2(0, 0), Point2(0, 4), Point2(8, 4), Point2(8, 0)])
    evaluate(curve, Fraction(1, 2))
    # Point2(4, 3)
    split(Fraction(1, 2), curve)[0]
    # BezierSpline((Point2(0, 0), Point2(0, 2), Point2(2, 3), Point2(4, 3)))

What a curve is at a parameter is exact, if the numbers are. Functions with a threshold go
on until they're that close.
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



if TYPE_CHECKING:  #14 (line in Coconut source)
    import typing as T  #14 (line in Coconut source)
else:  #14 (line in Coconut source)
    try:  #14 (line in Coconut source)
        T = _coconut.typing  #14 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #14 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #14 (line in Coconut source)
from math import sqrt  #15 (line in Coconut source)

from prelude.base.types import error  #17 (line in Coconut source)
from prelude.Data.Ext import coreOf  #18 (line in Coconut source)
from prelude.Data.Geometry.Box import Box  #19 (line in Coconut source)
from prelude.Data.Geometry.Box import boundingBoxList  #19 (line in Coconut source)
from prelude.Data.Geometry.Internal import squaredEuclideanDistTo  #20 (line in Coconut source)
from prelude.Data.Geometry.LineSegment import ClosedLineSegment  #21 (line in Coconut source)
from prelude.Data.Geometry.Point import squaredEuclideanDist  #22 (line in Coconut source)
from prelude.Data.Geometry.PolyLine import PolyLine  #23 (line in Coconut source)
from prelude.Data.Geometry.Vector import quotient  #24 (line in Coconut source)
from prelude.Data.Intersection import intersects  #25 (line in Coconut source)


_coconut_typevar_P_0 = _coconut.typing.TypeVar("_coconut_typevar_P_0", infer_variance=True)  #28 (line in Coconut source)
if TYPE_CHECKING:  #28 (line in Coconut source)
    class _coconut_data_fields_BezierSpline(_coconut.typing.Tuple['T.Tuple[_coconut_typevar_P_0, ...]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_P_0]):  #28 (line in Coconut source)
        __match_args__ = ('controlPoints',)  #28 (line in Coconut source)
        def __new__(cls, controlPoints: 'T.Tuple[_coconut_typevar_P_0, ...]'):  #28 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #28 (line in Coconut source)
        @_coconut.property  #28 (line in Coconut source)
        def controlPoints(self) -> 'T.Tuple[_coconut_typevar_P_0, ...]':  #28 (line in Coconut source)
            raise _coconut.NotImplementedError()  #28 (line in Coconut source)
else:  #28 (line in Coconut source)
    class _coconut_data_fields_BezierSpline(_coconut.NamedTuple("BezierSpline", [("controlPoints", 'T.Tuple[_coconut_typevar_P_0, ...]')]), _coconut.typing.Generic[_coconut_typevar_P_0]):  #28 (line in Coconut source)
        __slots__ = ()  #28 (line in Coconut source)
class BezierSpline(_coconut_data_fields_BezierSpline[_coconut_typevar_P_0], _coconut.typing.Generic[_coconut_typevar_P_0]):  #28 (line in Coconut source)
    """
    newtype BezierSpline n d r = BezierSpline { _controlPoints :: LSeq (1 + n) (Point d r) }
    """  #31 (line in Coconut source)

    __slots__ = ()  #28 (line in Coconut source)
    _coconut_is_data = True  #28 (line in Coconut source)
    __match_args__ = ('controlPoints',)  #28 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #28 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #28 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #28 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #28 (line in Coconut source)
    def __eq__(self, other):  #28 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #28 (line in Coconut source)
    def __hash__(self):  #28 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #28 (line in Coconut source)
    if not TYPE_CHECKING:  #28 (line in Coconut source)
        controlPoints: T.Tuple[_coconut_typevar_P_0, ...]  #28 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #28 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #28 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #28 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #28 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #28 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #28 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (controlPoints,) = _coconut.data_field_getters(1)  #28 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #28 (line in Coconut source)

    def __new__(cls, controlPoints: _coconut.typing.Iterable[_coconut_typevar_P_0]) -> BezierSpline[_coconut_typevar_P_0]:  # type: ignore  #33 (line in Coconut source)
        return makedata(cls, tuple(controlPoints))  # type: ignore  #33 (line in Coconut source)


    def __pmap__(self, func: _coconut.typing.Callable[[T.Any], T.Any]) -> BezierSpline[T.Any]:  #37 (line in Coconut source)
        return BezierSpline(  #37 (line in Coconut source)
            map(func, self.controlPoints))  #38 (line in Coconut source)


    def __boundingPoints__(self) -> _coconut.typing.Iterable[T.Any]:  #41 (line in Coconut source)
        return self.controlPoints  #41 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('controlPoints',))  #41 (line in Coconut source)

_HALF = quotient(1, 2)  #44 (line in Coconut source)


def _blended(t: T.Any, points: T.Tuple[T.Any, ...]) -> T.Tuple[T.Any, ...]:  #47 (line in Coconut source)
    return tuple(  #47 (line in Coconut source)
        (p + (q - p) * t for p, q in zip(points, points[1:])))  #48 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_blended)  #47 (line in Coconut source)


def _levels(t: T.Any, b: BezierSpline[T.Any]) -> T.List[T.Tuple[T.Any, ...]]:  #52 (line in Coconut source)
    return [*takewhile(len, iterate(_coconut_partial(_blended, t), b.controlPoints)),]  #53 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_levels)  #52 (line in Coconut source)


def evaluate(b: BezierSpline[T.Any], t: T.Any) -> T.Any:  #57 (line in Coconut source)
    """
    evaluate :: (Arity d, Eq r, Num r) => BezierSpline n d r -> r -> Point d r
    -- a curve's point, where it starts at 0, and ends at 1
    """  #61 (line in Coconut source)
    return _levels(t, b)[-1][0]  #62 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(evaluate)  #57 (line in Coconut source)


def tangent(b: BezierSpline[T.Any]) -> T.Any:  #65 (line in Coconut source)
    """
    tangent :: (Arity d, Num r, 1 <= n) => BezierSpline n d r -> Vector d r
    -- in which direction a curve starts
    """  #69 (line in Coconut source)
    return b.controlPoints[1] - b.controlPoints[0]  #70 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tangent)  #65 (line in Coconut source)


def endPoints(b: BezierSpline[T.Any]) -> (_coconut.typing.Tuple[T.Any, T.Any]):  #73 (line in Coconut source)
    """
    endPoints :: BezierSpline n d r -> (Point d r, Point d r)
    """  #76 (line in Coconut source)
    return (b.controlPoints[0], b.controlPoints[-1])  #77 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(endPoints)  #73 (line in Coconut source)


_coconut_typevar_P_1 = _coconut.typing.TypeVar("_coconut_typevar_P_1", infer_variance=True)  #80 (line in Coconut source)

def reverse(b: BezierSpline[_coconut_typevar_P_1]) -> BezierSpline[_coconut_typevar_P_1]:  #80 (line in Coconut source)
    """
    reverse :: (Arity d, Ord r, Num r) => BezierSpline n d r -> BezierSpline n d r
    """  #83 (line in Coconut source)
    return BezierSpline(b.controlPoints[::-1])  #84 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(reverse)  #80 (line in Coconut source)


def quadToCubic(b: BezierSpline[T.Any]) -> BezierSpline[T.Any]:  #87 (line in Coconut source)
    """
    quadToCubic :: Fractional r => BezierSpline 2 2 r -> BezierSpline 3 2 r
    -- the same curve, with four control points instead of three
    """  #91 (line in Coconut source)
    p, q, r = b.controlPoints  #92 (line in Coconut source)
    return BezierSpline(  #93 (line in Coconut source)
        [p, p + (q - p) * quotient(2, 3), r + (q - r) * quotient(2, 3), r])  #94 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(quadToCubic)  #87 (line in Coconut source)


def splitRaw(  #98 (line in Coconut source)
    t: T.Any,  #99 (line in Coconut source)
    b: BezierSpline[T.Any]) -> (  #100 (line in Coconut source)
    _coconut.typing.Tuple[BezierSpline[T.Any], BezierSpline[T.Any]]):  #101 (line in Coconut source)
    """
    splitRaw :: (KnownNat n, Arity d, Ord r, Num r) => r -> BezierSpline n d r -> (BezierSpline n d r, BezierSpline n d r)
    -- also where a curve would go on before its start, or after its end
    """  #105 (line in Coconut source)
    _coconut_where_levels_0 = _levels(t, b)  #107 (line in Coconut source)


    return (BezierSpline(map(_coconut.operator.itemgetter((0)), _coconut_where_levels_0)), BezierSpline(map(_coconut.operator.itemgetter((-1)), _coconut_where_levels_0[::-1])))  #106 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(splitRaw)  #98 (line in Coconut source)


@_coconut_tco  #110 (line in Coconut source)
def split(  #110 (line in Coconut source)
    t: T.Any,  #111 (line in Coconut source)
    b: BezierSpline[T.Any]) -> (  #112 (line in Coconut source)
    _coconut.typing.Tuple[BezierSpline[T.Any], BezierSpline[T.Any]]):  #113 (line in Coconut source)
    """
    split :: (KnownNat n, Arity d, Ord r, Num r) => r -> BezierSpline n d r -> (BezierSpline n d r, BezierSpline n d r)
    """  #116 (line in Coconut source)
    if 0 <= t <= 1:  #117 (line in Coconut source)
        return _coconut_tail_call_of(splitRaw)(t, b)  #117 (line in Coconut source)
    return _coconut_tail_call_of(error)("split: not between 0 and 1")  #117 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(split)  #110 (line in Coconut source)


def splitMany(ts: _coconut.typing.Iterable[T.Any], b: BezierSpline[T.Any]) -> T.List[BezierSpline[T.Any]]:  #120 (line in Coconut source)
    """
    splitMany :: (KnownNat n, Arity d, Ord r, Fractional r) => [r] -> BezierSpline n d r -> [BezierSpline n d r]
    """  #123 (line in Coconut source)
    _coconut_where_at_0 = [0, *sorted(ts), 1]  #125 (line in Coconut source)


    return [subBezier(t, u, b) for t, u in zip(_coconut_where_at_0, _coconut_where_at_0[1:])]  #124 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(splitMany)  #120 (line in Coconut source)


def subBezier(t: T.Any, u: T.Any, b: BezierSpline[T.Any]) -> BezierSpline[T.Any]:  #128 (line in Coconut source)
    """
    subBezier :: (KnownNat n, Arity d, Ord r, Num r) => r -> r -> BezierSpline n d r -> BezierSpline n d r
    -- the part of a curve from t to u. (In Haskell, u is a parameter of what's left after t)
    """  #132 (line in Coconut source)
    return split(quotient(t, u) if u else 0, split(u, b)[0])[1]  #133 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(subBezier)  #128 (line in Coconut source)


@_coconut_tco  #136 (line in Coconut source)
def extend(t: T.Any, b: BezierSpline[T.Any]) -> BezierSpline[T.Any]:  #136 (line in Coconut source)
    """
    extend :: (KnownNat n, Arity d, Ord r, Num r) => r -> BezierSpline n d r -> BezierSpline n d r
    -- a curve that goes on until t, which is before its start or after its end
    """  #140 (line in Coconut source)
    if 0 < t < 1:  #143 (line in Coconut source)
        return _coconut_tail_call_of(error)("extend: 0 < t < 1")  #142 (line in Coconut source)
    return splitRaw(t, b)[1 if t <= 0 else 0]  #144 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(extend)  #136 (line in Coconut source)


@_coconut_tco  #148 (line in Coconut source)
def extension(t: T.Any, b: BezierSpline[T.Any]) -> BezierSpline[T.Any]:  #148 (line in Coconut source)
    """
    extension :: (KnownNat n, Arity d, Ord r, Num r) => r -> BezierSpline n d r -> BezierSpline n d r
    -- only what extend adds to a curve
    """  #152 (line in Coconut source)
    if 0 < t < 1:  #155 (line in Coconut source)
        return _coconut_tail_call_of(error)("extension: 0 < t < 1")  #154 (line in Coconut source)
    return splitRaw(t, b)[0 if t <= 0 else 1]  #156 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(extension)  #148 (line in Coconut source)


def snapEndpoints(p: T.Any, q: T.Any, b: BezierSpline[T.Any]) -> BezierSpline[T.Any]:  #160 (line in Coconut source)
    """
    snapEndpoints :: (KnownNat n, Arity d, Ord r, Fractional r) => Point d r -> Point d r -> BezierSpline n d r -> BezierSpline n d r
    """  #163 (line in Coconut source)
    return BezierSpline([p, *b.controlPoints[1:-1], q])  #164 (line in Coconut source)


# Extremes.


if not TYPE_CHECKING: _coconut_lazy_annotate_def(snapEndpoints)  #160 (line in Coconut source)


def solveQuadraticEquation(a: T.Any, b: T.Any, c: T.Any) -> T.List[T.Any]:  #170 (line in Coconut source)
    """
    solveQuadraticEquation :: (Ord r, Enum r, Floating r) => r -> r -> r -> [r]
    -- where a * x ** 2 + b * x + c is zero, in order, or nowhere if it's zero everywhere
    """  #174 (line in Coconut source)
    if a == 0:  #175 (line in Coconut source)
        return [quotient(-c, b),] if b != 0 else []  #176 (line in Coconut source)
    d = b * b - 4 * a * c  #177 (line in Coconut source)
    return ([]  #178 (line in Coconut source)
        if d < 0  #180 (line in Coconut source)
        else [quotient(-b, 2 * a),]  #181 (line in Coconut source)
        if d == 0  #182 (line in Coconut source)
        else sorted(((-b + sign * sqrt(d)) / (2 * a) for sign in (-1, 1))))  #183 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(solveQuadraticEquation)  #170 (line in Coconut source)


def locallyExtremalParameters(i: int, b: BezierSpline[T.Any]) -> T.List[T.Any]:  #187 (line in Coconut source)
    """
    locallyExtremalParameters :: (Arity d, Ord r, Enum r, Floating r) => Int -> BezierSpline 3 d r -> [r]
    -- where a cubic curve's i-th coordinate, which is counted from 1, is the lowest or the
    -- highest
    """  #192 (line in Coconut source)
    p, q, r, s = (x._coords()[i - 1] for x in b.controlPoints)  #193 (line in Coconut source)
    found = solveQuadraticEquation(s - 3 * r + 3 * q - p, 2 * (p - 2 * q + r), q - p)  #194 (line in Coconut source)
    return [t for t in found if 0 <= t <= 1]  #195 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(locallyExtremalParameters)  #187 (line in Coconut source)


@_coconut_tco  #198 (line in Coconut source)
def splitMonotone(i: int, b: BezierSpline[T.Any]) -> T.List[BezierSpline[T.Any]]:  #198 (line in Coconut source)
    """
    splitMonotone :: (Arity d, Ord r, Enum r, Floating r) => Int -> BezierSpline 3 d r -> [BezierSpline 3 d r]
    -- parts in which the i-th coordinate only gets greater, or only less
    """  #202 (line in Coconut source)
    return _coconut_tail_call_of(splitMany)([t for t in locallyExtremalParameters(i, b) if 0 < t < 1], b)  #203 (line in Coconut source)


# Approximating.


if not TYPE_CHECKING: _coconut_lazy_annotate_def(splitMonotone)  #198 (line in Coconut source)


def flat(r: T.Any, b: BezierSpline[T.Any]) -> bool:  #209 (line in Coconut source)
    """
    flat :: (KnownNat n, Arity d, Ord r, Fractional r) => r -> BezierSpline n d r -> Bool
    -- whether a curve is at most this far from the line between its ends, for sure
    """  #213 (line in Coconut source)
    line = ClosedLineSegment(*endPoints(b))  #214 (line in Coconut source)
    return endPoints(b)[0] == endPoints(b)[1] and len(set(b.controlPoints)) == 1 or (  #215 (line in Coconut source)
        endPoints(b)[0] != endPoints(b)[1]  #216 (line in Coconut source)
        and all((squaredEuclideanDistTo(p, line) <= r * r for p in b.controlPoints[1:-1])))  #217 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(flat)  #209 (line in Coconut source)


def _flattened(r: T.Any, b: BezierSpline[T.Any]) -> T.List[T.Any]:  #221 (line in Coconut source)
    return ([b.controlPoints[0],]  #222 (line in Coconut source)
        if flat(r, b)  #223 (line in Coconut source)
        else [p for half in split(_HALF, b) for p in _flattened(r, half)])  #224 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_flattened)  #221 (line in Coconut source)


@_coconut_tco  #228 (line in Coconut source)
def approximate(r: T.Any, b: BezierSpline[T.Any]) -> PolyLine[T.Any]:  #228 (line in Coconut source)
    """
    approximate :: (KnownNat n, Arity d, Ord r, Fractional r) => r -> BezierSpline n d r -> PolyLine d () r
    -- lines that are at most this far from a curve
    """  #232 (line in Coconut source)
    return _coconut_tail_call_of(PolyLine)([*_flattened(r, b), b.controlPoints[-1]])  #233 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(approximate)  #228 (line in Coconut source)


@_coconut_tco  #236 (line in Coconut source)
def _box(b: BezierSpline[T.Any]) -> Box:  #236 (line in Coconut source)
    return _coconut_tail_call_of(boundingBoxList)(b.controlPoints)  #236 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_box)  #236 (line in Coconut source)


def _isSmall(threshold: T.Any, b: BezierSpline[T.Any]) -> bool:  #239 (line in Coconut source)
    return (4 * squaredEuclideanDist(*_box(b)) <= threshold * threshold)  #240 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_isSmall)  #239 (line in Coconut source)


class _Nearest(_coconut.NamedTuple("_Nearest", [("distance", 'T.Any'), ("parameter", 'T.Any')])):  #244 (line in Coconut source)
    """
    The square of how far away a curve's point is, and its parameter.
    """  #247 (line in Coconut source)


    __slots__ = ()  #244 (line in Coconut source)
    _coconut_is_data = True  #244 (line in Coconut source)
    __match_args__ = ('distance', 'parameter')  #244 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #244 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #244 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #244 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #244 (line in Coconut source)
    def __eq__(self, other):  #244 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #244 (line in Coconut source)
    def __hash__(self):  #244 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #244 (line in Coconut source)
    if not TYPE_CHECKING:  #244 (line in Coconut source)
        distance: T.Any  #244 (line in Coconut source)
        parameter: T.Any  #244 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #244 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #244 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #244 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #244 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #244 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (distance, parameter,) = _coconut.data_field_getters(2)  #244 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #244 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('distance', 'parameter'))  #244 (line in Coconut source)

@_coconut_tco  #250 (line in Coconut source)
def _nearest(  #250 (line in Coconut source)
    threshold: T.Any,  #251 (line in Coconut source)
    p: T.Any,  #252 (line in Coconut source)
    known: _Nearest,  #253 (line in Coconut source)
    part: (_coconut.typing.Tuple[T.Any, T.Any, BezierSpline[T.Any]])  #254 (line in Coconut source)
    ) -> _Nearest:  #255 (line in Coconut source)
    """The nearest point of a part of a curve, if that's nearer than what's known already."""  #256 (line in Coconut source)
    low, high, b = part  #257 (line in Coconut source)
    if squaredEuclideanDistTo(p, _box(b)) >= known.distance:  #258 (line in Coconut source)
        return known  #259 (line in Coconut source)
    middle = (low + high) * _HALF  #260 (line in Coconut source)
    if _isSmall(threshold, b):  #261 (line in Coconut source)
        return _coconut_tail_call_of(((lambda found: min(known, found, key=((lambda _coconut_obj: _coconut_obj.distance) if TYPE_CHECKING else _coconut.operator.attrgetter("distance"))))))(_Nearest(squaredEuclideanDist(p, evaluate(b, _HALF)), middle))  #262 (line in Coconut source)
    first, second = split(_HALF, b)  #265 (line in Coconut source)
    return reduce(  #266 (line in Coconut source)
        _coconut_partial(_nearest, threshold, p),  #267 (line in Coconut source)
        sorted(  #268 (line in Coconut source)
            [(low, middle, first), (middle, high, second)],  #269 (line in Coconut source)
            key=(lambda half: squaredEuclideanDistTo(p, _box(half[2])))),  #270 (line in Coconut source)
        known)  #272 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_nearest)  #250 (line in Coconut source)


def parameterOf(threshold: T.Any, b: BezierSpline[T.Any], p: T.Any) -> T.Any:  #276 (line in Coconut source)
    """
    parameterOf :: (KnownNat n, Ord r, RealFrac r) => r -> BezierSpline n 2 r -> Point 2 r -> r
    -- the parameter of the point of a curve that's the nearest one to another point
    """  #280 (line in Coconut source)
    q = coreOf(p)  #281 (line in Coconut source)
    ends = [  #282 (line in Coconut source)
        _Nearest(squaredEuclideanDist(q, end), t) for t, end in enumerate(endPoints(b))]  #283 (line in Coconut source)
    return _nearest(threshold, q, min(ends, key=((lambda _coconut_obj: _coconut_obj.distance) if TYPE_CHECKING else _coconut.operator.attrgetter("distance"))), (0, 1, b)).parameter  #285 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parameterOf)  #276 (line in Coconut source)


@_coconut_tco  #288 (line in Coconut source)
def snap(threshold: T.Any, b: BezierSpline[T.Any], p: T.Any) -> T.Any:  #288 (line in Coconut source)
    """
    snap :: (KnownNat n, Ord r, RealFrac r) => r -> BezierSpline n 2 r -> Point 2 r -> Point 2 r
    -- the nearest point of a curve
    """  #292 (line in Coconut source)
    return _coconut_tail_call_of(evaluate)(b, parameterOf(threshold, b, p))  #293 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(snap)  #288 (line in Coconut source)


def splitByPoints(  #296 (line in Coconut source)
    threshold: T.Any,  #297 (line in Coconut source)
    points: _coconut.typing.Iterable[T.Any],  #298 (line in Coconut source)
    b: BezierSpline[T.Any]  #299 (line in Coconut source)
    ) -> T.List[BezierSpline[T.Any]]:  #300 (line in Coconut source)
    """
    splitByPoints :: (KnownNat n, Ord r, RealFrac r) => r -> [Point 2 r] -> BezierSpline n 2 r -> [BezierSpline n 2 r]
    -- where a curve goes through some points, or close to them
    """  #304 (line in Coconut source)
    start, end = endPoints(b)  #305 (line in Coconut source)
    at = sorted(  #306 (line in Coconut source)
        [(parameterOf(threshold, b, p), p) for p in points if p not in (start, end)],  #307 (line in Coconut source)
        key=_coconut.operator.itemgetter((0)))  #308 (line in Coconut source)
    places = [start, *(p for _, p in at), end]  #310 (line in Coconut source)
    return [  #311 (line in Coconut source)
        snapEndpoints(p, q, part)  #312 (line in Coconut source)
        for p, q, part in zip(places, places[1:], splitMany([t for t, _ in at], b))]  #313 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(splitByPoints)  #296 (line in Coconut source)


def _meetings(  #317 (line in Coconut source)
    threshold: T.Any,  #318 (line in Coconut source)
    a: BezierSpline[T.Any],  #319 (line in Coconut source)
    b: BezierSpline[T.Any]  #320 (line in Coconut source)
    ) -> T.List[T.Any]:  #321 (line in Coconut source)
    return ([] if not (intersects)(_box(a), _box(b))  #323 (line in Coconut source)
        else [evaluate(a, _HALF),]  #324 (line in Coconut source)
        if _isSmall(threshold, a) and _isSmall(threshold, b)  #325 (line in Coconut source)
        else [  #326 (line in Coconut source)
            p  #327 (line in Coconut source)
            for c in ([a,] if _isSmall(threshold, a) else split(_HALF, a))  #328 (line in Coconut source)
            for d in ([b,] if _isSmall(threshold, b) else split(_HALF, b))  #329 (line in Coconut source)
            for p in _meetings(threshold, c, d)])  #330 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_meetings)  #317 (line in Coconut source)


def intersectB(  #335 (line in Coconut source)
    threshold: T.Any,  #336 (line in Coconut source)
    a: BezierSpline[T.Any],  #337 (line in Coconut source)
    b: BezierSpline[T.Any]  #338 (line in Coconut source)
    ) -> T.List[T.Any]:  #339 (line in Coconut source)
    """
    intersectB :: (KnownNat n, Ord r, RealFrac r) => r -> BezierSpline n 2 r -> BezierSpline n 2 r -> [Point 2 r]
    -- points that are close to both curves, one for each place where they meet. It only makes
    -- sense for curves that don't go along each other
    """  #344 (line in Coconut source)
    return (  #345 (line in Coconut source)
        [_coconut_obj[0] for _coconut_obj in reduce(_coconut_partial(_grouped, threshold), _meetings(threshold, a, b), _NO_GROUPS)])  #346 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(intersectB)  #335 (line in Coconut source)


_NO_GROUPS: T.Any = []  #351 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #351 (line in Coconut source)


def _grouped(  #354 (line in Coconut source)
    threshold: T.Any,  #355 (line in Coconut source)
    groups: T.List[T.List[T.Any]],  #356 (line in Coconut source)
    p: T.Any  #357 (line in Coconut source)
    ) -> T.List[T.List[T.Any]]:  #358 (line in Coconut source)
    """Groups of points, in each of which every one is close to another one."""  #359 (line in Coconut source)
    near, others = (  #360 (line in Coconut source)
        [g for g in groups if any((closeEnough(threshold, p, q) for q in g)) == isNear]  #361 (line in Coconut source)
        for isNear in (True, False))  #362 (line in Coconut source)
    return [*others, [*(q for g in near for q in g), p]]  #364 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_grouped)  #354 (line in Coconut source)


def closeEnough(threshold: T.Any, p: T.Any, q: T.Any) -> bool:  #367 (line in Coconut source)
    """
    closeEnough :: (Arity d, Ord r, Fractional r) => r -> Point d r -> Point d r -> Bool
    """  #370 (line in Coconut source)
    return squaredEuclideanDist(p, q) < threshold * threshold  #371 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(closeEnough)  #367 (line in Coconut source)


__all__ = [  #374 (line in Coconut source)
    "approximate",  #375 (line in Coconut source)
    "BezierSpline",  #376 (line in Coconut source)
    "closeEnough",  #377 (line in Coconut source)
    "endPoints",  #378 (line in Coconut source)
    "evaluate",  #379 (line in Coconut source)
    "extend",  #380 (line in Coconut source)
    "extension",  #381 (line in Coconut source)
    "flat",  #382 (line in Coconut source)
    "intersectB",  #383 (line in Coconut source)
    "locallyExtremalParameters",  #384 (line in Coconut source)
    "parameterOf",  #385 (line in Coconut source)
    "quadToCubic",  #386 (line in Coconut source)
    "reverse",  #387 (line in Coconut source)
    "snap",  #388 (line in Coconut source)
    "snapEndpoints",  #389 (line in Coconut source)
    "solveQuadraticEquation",  #390 (line in Coconut source)
    "split",  #391 (line in Coconut source)
    "splitByPoints",  #392 (line in Coconut source)
    "splitMany",  #393 (line in Coconut source)
    "splitMonotone",  #394 (line in Coconut source)
    "splitRaw",  #395 (line in Coconut source)
    "subBezier",  #396 (line in Coconut source)
    "tangent"]  #397 (line in Coconut source)
