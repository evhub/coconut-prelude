#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xc1603046

# Compiled with Coconut version 3.4.0-post_dev35
# This file was compiled from ../../../prelude-source/Graphics/Rasterific/Types.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Graphics.Rasterific.Types: lines, curves, and the paths that they make.

A shape is anything that toPrimitives takes: a primitive (a Line, a Bezier, or a
CubicBezier), a Path, or a list of shapes. Haskell's LinePrim, BezierPrim, and
CubicBezierPrim, which only put those three in one type, aren't needed here.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev35', '39', True)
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



if TYPE_CHECKING:  #9 (line in Coconut source)
    import typing as T  #9 (line in Coconut source)
else:  #9 (line in Coconut source)
    try:  #9 (line in Coconut source)
        T = _coconut.typing  #9 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #9 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #9 (line in Coconut source)

from prelude.base.classes import fmap  #11 (line in Coconut source)
from prelude.base.foldable import traverse  #12 (line in Coconut source)
from prelude.Linear.V2 import V2  #13 (line in Coconut source)
from prelude.util import deriving  #14 (line in Coconut source)

#: type Point = V2 Float
if TYPE_CHECKING:  #17 (line in Coconut source)
    Point = _coconut.TypeAliasType("Point", 'V2[float]')  # type: _coconut.typing.TypeAlias  #17 (line in Coconut source)
else:  #17 (line in Coconut source)
    Point = _coconut_type_alias('Point', 'V2[float]', _coconut.globals())  #17 (line in Coconut source)

#: type Vector = V2 Float
if TYPE_CHECKING:  #19 (line in Coconut source)
    Vector = _coconut.TypeAliasType("Vector", 'V2[float]')  # type: _coconut.typing.TypeAlias  #19 (line in Coconut source)
else:  #19 (line in Coconut source)
    Vector = _coconut_type_alias('Vector', 'V2[float]', _coconut.globals())  #19 (line in Coconut source)



class _coconut_union_Primitive(_coconut.union_base):  #22 (line in Coconut source)
    """
    data Primitive = LinePrim !Line | BezierPrim !Bezier | CubicBezierPrim !CubicBezier
    -- a line, or a curve that goes through its first and last points and
    --  bends towards the others
    """  #27 (line in Coconut source)
    __slots__ = ()  #22 (line in Coconut source)
    if TYPE_CHECKING:  #22 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Line], _coconut.typing.Type[Bezier], _coconut.typing.Type[CubicBezier]], ...]]'  #22 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Primitive]]'  #22 (line in Coconut source)
    else:  #22 (line in Coconut source)
        _coconut_union_variants = ('Line', 'Bezier', 'CubicBezier')  #22 (line in Coconut source)

    def __toPrimitives__(self: Primitive) -> T.List[Primitive]:  # pyright: ignore[reportGeneralTypeIssues]  #33 (line in Coconut source)
        return [self,]  #33 (line in Coconut source)


    def __points__(self: Primitive) -> T.List[Point]:  # pyright: ignore[reportGeneralTypeIssues]  #35 (line in Coconut source)
        return list(tuple(self))  #35 (line in Coconut source)


    @_coconut_tco  #37 (line in Coconut source)
    def __withPoints__(self: Primitive, points: _coconut.typing.Sequence[Point]) -> Primitive:  # pyright: ignore[reportGeneralTypeIssues]  #37 (line in Coconut source)
        return _coconut_tail_call_of(type(self))(*points)  #37 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #22 (line in Coconut source)
_coconut.class_named(_coconut_py_str('Primitive'))(_coconut_union_Primitive)  #22 (line in Coconut source)
class Line(_coconut_union_Primitive, _coconut.typing.NamedTuple("Line", [("lineX0", 'Point'), ("lineX1", 'Point')]), _coconut.union_variant):  #28 (line in Coconut source)
    __slots__ = ()  #28 (line in Coconut source)
    _coconut_is_data = True  #28 (line in Coconut source)
    __match_args__ = ('lineX0', 'lineX1')  #28 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #28 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #28 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #28 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #28 (line in Coconut source)
    def __eq__(self, other):  #28 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #28 (line in Coconut source)
    def __hash__(self):  #28 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #28 (line in Coconut source)
    if not TYPE_CHECKING:  #28 (line in Coconut source)
        lineX0: Point  #28 (line in Coconut source)
        lineX1: Point  #28 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #28 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #28 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #28 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #28 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #28 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (lineX0, lineX1,) = _coconut.data_field_getters(2)  #28 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #28 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('lineX0', 'lineX1'))  #28 (line in Coconut source)
class Bezier(_coconut_union_Primitive, _coconut.typing.NamedTuple("Bezier", [("bezierX0", 'Point'), ("bezierX1", 'Point'), ("bezierX2", 'Point')]), _coconut.union_variant):  #29 (line in Coconut source)
    __slots__ = ()  #29 (line in Coconut source)
    _coconut_is_data = True  #29 (line in Coconut source)
    __match_args__ = ('bezierX0', 'bezierX1', 'bezierX2')  #29 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #29 (line in Coconut source)
    def __eq__(self, other):  #29 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #29 (line in Coconut source)
    def __hash__(self):  #29 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #29 (line in Coconut source)
    if not TYPE_CHECKING:  #29 (line in Coconut source)
        bezierX0: Point  #29 (line in Coconut source)
        bezierX1: Point  #29 (line in Coconut source)
        bezierX2: Point  #29 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #29 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #29 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #29 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #29 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #29 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (bezierX0, bezierX1, bezierX2,) = _coconut.data_field_getters(3)  #29 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #29 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('bezierX0', 'bezierX1', 'bezierX2'))  #29 (line in Coconut source)
class CubicBezier(_coconut_union_Primitive, _coconut.typing.NamedTuple("CubicBezier", [("cBezierX0", 'Point'), ("cBezierX1", 'Point'), ("cBezierX2", 'Point'), ("cBezierX3", 'Point')]), _coconut.union_variant):  #30 (line in Coconut source)
    __slots__ = ()  #30 (line in Coconut source)
    _coconut_is_data = True  #30 (line in Coconut source)
    __match_args__ = ('cBezierX0', 'cBezierX1', 'cBezierX2', 'cBezierX3')  #30 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #30 (line in Coconut source)
    def __eq__(self, other):  #30 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #30 (line in Coconut source)
    def __hash__(self):  #30 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #30 (line in Coconut source)
    if not TYPE_CHECKING:  #30 (line in Coconut source)
        cBezierX0: Point  #30 (line in Coconut source)
        cBezierX1: Point  #30 (line in Coconut source)
        cBezierX2: Point  #30 (line in Coconut source)
        cBezierX3: Point  #30 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #30 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #30 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #30 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #30 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #30 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (cBezierX0, cBezierX1, cBezierX2, cBezierX3,) = _coconut.data_field_getters(4)  #30 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #30 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('cBezierX0', 'cBezierX1', 'cBezierX2', 'cBezierX3'))  #30 (line in Coconut source)

if TYPE_CHECKING:  #22 (line in Coconut source)
    Primitive = Line | Bezier | CubicBezier  #22 (line in Coconut source)
else:  #22 (line in Coconut source)
    _coconut_union_Primitive.__union_variants__ = (Line, Bezier, CubicBezier)  #22 (line in Coconut source)
    _coconut_union_Primitive.__union__ = _coconut_union_Primitive  #22 (line in Coconut source)
    Primitive = _coconut_union_Primitive  #22 (line in Coconut source)

class _coconut_union_PathCommand(_coconut.union_base):  #40 (line in Coconut source)
    """
    data PathCommand
        = PathLineTo Point
        | PathQuadraticBezierCurveTo Point Point
        | PathCubicBezierCurveTo Point Point Point
    -- what a path does from where it is
    """  #47 (line in Coconut source)
    __slots__ = ()  #40 (line in Coconut source)
    if TYPE_CHECKING:  #40 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[PathLineTo], _coconut.typing.Type[PathQuadraticBezierCurveTo], _coconut.typing.Type[PathCubicBezierCurveTo]], ...]]'  #40 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_PathCommand]]'  #40 (line in Coconut source)
    else:  #40 (line in Coconut source)
        _coconut_union_variants = ('PathLineTo', 'PathQuadraticBezierCurveTo', 'PathCubicBezierCurveTo')  #40 (line in Coconut source)

    def __points__(self: PathCommand) -> T.List[Point]:  # pyright: ignore[reportGeneralTypeIssues]  #53 (line in Coconut source)
        return list(tuple(self))  #53 (line in Coconut source)


    @_coconut_tco  #55 (line in Coconut source)
    def __withPoints__(self: PathCommand, points: _coconut.typing.Sequence[Point]) -> PathCommand:  # pyright: ignore[reportGeneralTypeIssues]  #55 (line in Coconut source)
        return _coconut_tail_call_of(type(self))(*points)  #55 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #40 (line in Coconut source)
_coconut.class_named(_coconut_py_str('PathCommand'))(_coconut_union_PathCommand)  #40 (line in Coconut source)
class PathLineTo(_coconut_union_PathCommand, _coconut.typing.NamedTuple("PathLineTo", [("to", 'Point')]), _coconut.union_variant):  #48 (line in Coconut source)
    __slots__ = ()  #48 (line in Coconut source)
    _coconut_is_data = True  #48 (line in Coconut source)
    __match_args__ = ('to',)  #48 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #48 (line in Coconut source)
    def __eq__(self, other):  #48 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #48 (line in Coconut source)
    def __hash__(self):  #48 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #48 (line in Coconut source)
    if not TYPE_CHECKING:  #48 (line in Coconut source)
        to: Point  #48 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #48 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #48 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #48 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #48 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #48 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (to,) = _coconut.data_field_getters(1)  #48 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #48 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('to',))  #48 (line in Coconut source)
class PathQuadraticBezierCurveTo(_coconut_union_PathCommand, _coconut.typing.NamedTuple("PathQuadraticBezierCurveTo", [("control", 'Point'), ("to", 'Point')]), _coconut.union_variant):  #49 (line in Coconut source)
    __slots__ = ()  #49 (line in Coconut source)
    _coconut_is_data = True  #49 (line in Coconut source)
    __match_args__ = ('control', 'to')  #49 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #49 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #49 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #49 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #49 (line in Coconut source)
    def __eq__(self, other):  #49 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #49 (line in Coconut source)
    def __hash__(self):  #49 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #49 (line in Coconut source)
    if not TYPE_CHECKING:  #49 (line in Coconut source)
        control: Point  #49 (line in Coconut source)
        to: Point  #49 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #49 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #49 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #49 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #49 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #49 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (control, to,) = _coconut.data_field_getters(2)  #49 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #49 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('control', 'to'))  #49 (line in Coconut source)
class PathCubicBezierCurveTo(_coconut_union_PathCommand, _coconut.typing.NamedTuple("PathCubicBezierCurveTo", [("control1", 'Point'), ("control2", 'Point'), ("to", 'Point')]), _coconut.union_variant):  #50 (line in Coconut source)
    __slots__ = ()  #50 (line in Coconut source)
    _coconut_is_data = True  #50 (line in Coconut source)
    __match_args__ = ('control1', 'control2', 'to')  #50 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #50 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #50 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #50 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #50 (line in Coconut source)
    def __eq__(self, other):  #50 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #50 (line in Coconut source)
    def __hash__(self):  #50 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #50 (line in Coconut source)
    if not TYPE_CHECKING:  #50 (line in Coconut source)
        control1: Point  #50 (line in Coconut source)
        control2: Point  #50 (line in Coconut source)
        to: Point  #50 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #50 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #50 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #50 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #50 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #50 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (control1, control2, to,) = _coconut.data_field_getters(3)  #50 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #50 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('control1', 'control2', 'to'))  #50 (line in Coconut source)

if TYPE_CHECKING:  #40 (line in Coconut source)
    PathCommand = PathLineTo | PathQuadraticBezierCurveTo | PathCubicBezierCurveTo  #40 (line in Coconut source)
else:  #40 (line in Coconut source)
    _coconut_union_PathCommand.__union_variants__ = (PathLineTo, PathQuadraticBezierCurveTo, PathCubicBezierCurveTo)  #40 (line in Coconut source)
    _coconut_union_PathCommand.__union__ = _coconut_union_PathCommand  #40 (line in Coconut source)
    PathCommand = _coconut_union_PathCommand  #40 (line in Coconut source)

class Path(_coconut.typing.NamedTuple("Path", [("pathOriginPoint", 'Point'), ("pathClose", 'bool'), ("pathCommand", '_coconut.typing.Sequence[PathCommand]')])):  #58 (line in Coconut source)
    """data Path = Path {_pathOriginPoint :: Point, _pathClose :: Bool, _pathCommand :: [PathCommand]}"""  #59 (line in Coconut source)

    __slots__ = ()  #58 (line in Coconut source)
    _coconut_is_data = True  #58 (line in Coconut source)
    __match_args__ = ('pathOriginPoint', 'pathClose', 'pathCommand')  #58 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #58 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #58 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #58 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #58 (line in Coconut source)
    def __eq__(self, other):  #58 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #58 (line in Coconut source)
    def __hash__(self):  #58 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #58 (line in Coconut source)
    if not TYPE_CHECKING:  #58 (line in Coconut source)
        pathOriginPoint: Point  #58 (line in Coconut source)
        pathClose: bool  #58 (line in Coconut source)
        pathCommand: _coconut.typing.Sequence[PathCommand]  #58 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #58 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #58 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #58 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #58 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #58 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (pathOriginPoint, pathClose, pathCommand,) = _coconut.data_field_getters(3)  #58 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #58 (line in Coconut source)

    @_coconut_tco  #61 (line in Coconut source)
    def __toPrimitives__(self) -> T.List[Primitive]:  #61 (line in Coconut source)
        return _coconut_tail_call_of(pathToPrimitives)(self)  #61 (line in Coconut source)


    def __points__(self) -> T.List[Point]:  #63 (line in Coconut source)
        return [self.pathOriginPoint, *(point for command in self.pathCommand for point in tuple(command))]  #64 (line in Coconut source)


    def __withPoints__(self, points: _coconut.typing.Sequence[Point]) -> Path:  #66 (line in Coconut source)
# (each command takes as many of the points as it has)
        ends = (list)(scan((_coconut.operator.add), (len(tuple(command)) for command in self.pathCommand), 1))  #68 (line in Coconut source)
        commands = [  #69 (line in Coconut source)
            type(command)(*points[start:end]) for command, start, end in zip(self.pathCommand, ends, ends[1:])]  #70 (line in Coconut source)
        return Path(points[0], self.pathClose, commands)  #72 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('pathOriginPoint', 'pathClose', 'pathCommand'))  #72 (line in Coconut source)

class _coconut_union_Cap(_coconut.union_base):  #75 (line in Coconut source)
    """
    data Cap = CapStraight Float | CapRound
    -- how a line ends. A CapStraight goes on for that many times half of the
    --  line's width
    """  #80 (line in Coconut source)
    __slots__ = ()  #75 (line in Coconut source)
    if TYPE_CHECKING:  #75 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[CapStraight], _coconut.typing.Type[CapRound]], ...]]'  #75 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Cap]]'  #75 (line in Coconut source)
    else:  #75 (line in Coconut source)
        _coconut_union_variants = ('CapStraight', 'CapRound')  #75 (line in Coconut source)
_coconut.class_named(_coconut_py_str('Cap'))(_coconut_union_Cap)  #75 (line in Coconut source)
class CapStraight(_coconut_union_Cap, _coconut.typing.NamedTuple("CapStraight", [("length", 'float')]), _coconut.union_variant):  #81 (line in Coconut source)
    __slots__ = ()  #81 (line in Coconut source)
    _coconut_is_data = True  #81 (line in Coconut source)
    __match_args__ = ('length',)  #81 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #81 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #81 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #81 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #81 (line in Coconut source)
    def __eq__(self, other):  #81 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #81 (line in Coconut source)
    def __hash__(self):  #81 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #81 (line in Coconut source)
    if not TYPE_CHECKING:  #81 (line in Coconut source)
        length: float  #81 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #81 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #81 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #81 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #81 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #81 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (length,) = _coconut.data_field_getters(1)  #81 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #81 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('length',))  #81 (line in Coconut source)
class CapRound(_coconut_union_Cap, _coconut.collections.namedtuple("CapRound", ()), _coconut.union_variant):  #82 (line in Coconut source)
    __slots__ = ()  #82 (line in Coconut source)
    _coconut_is_data = True  #82 (line in Coconut source)
    __match_args__ = ()  #82 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #82 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #82 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #82 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #82 (line in Coconut source)
    def __eq__(self, other):  #82 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #82 (line in Coconut source)
    def __hash__(self):  #82 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #82 (line in Coconut source)
    if not TYPE_CHECKING:  #82 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #82 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #82 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #82 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #82 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #82 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #82 (line in Coconut source)



if TYPE_CHECKING:  #75 (line in Coconut source)
    Cap = CapStraight | CapRound  #75 (line in Coconut source)
else:  #75 (line in Coconut source)
    _coconut_union_Cap.__union_variants__ = (CapStraight, CapRound)  #75 (line in Coconut source)
    _coconut_union_Cap.__union__ = _coconut_union_Cap  #75 (line in Coconut source)
    Cap = _coconut_union_Cap  #75 (line in Coconut source)

class _coconut_union_Join(_coconut.union_base):  #85 (line in Coconut source)
    """
    data Join = JoinRound | JoinMiter Float
    -- what's at a corner. A JoinMiter is a point, unless it would be too long:
    --  JoinMiter 0 always is one, and JoinMiter 1 never is
    """  #90 (line in Coconut source)
    __slots__ = ()  #85 (line in Coconut source)
    if TYPE_CHECKING:  #85 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[JoinRound], _coconut.typing.Type[JoinMiter]], ...]]'  #85 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Join]]'  #85 (line in Coconut source)
    else:  #85 (line in Coconut source)
        _coconut_union_variants = ('JoinRound', 'JoinMiter')  #85 (line in Coconut source)
_coconut.class_named(_coconut_py_str('Join'))(_coconut_union_Join)  #85 (line in Coconut source)
class JoinRound(_coconut_union_Join, _coconut.collections.namedtuple("JoinRound", ()), _coconut.union_variant):  #91 (line in Coconut source)
    __slots__ = ()  #91 (line in Coconut source)
    _coconut_is_data = True  #91 (line in Coconut source)
    __match_args__ = ()  #91 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #91 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #91 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #91 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #91 (line in Coconut source)
    def __eq__(self, other):  #91 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #91 (line in Coconut source)
    def __hash__(self):  #91 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #91 (line in Coconut source)
    if not TYPE_CHECKING:  #91 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #91 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #91 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #91 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #91 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #91 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #91 (line in Coconut source)

class JoinMiter(_coconut_union_Join, _coconut.typing.NamedTuple("JoinMiter", [("limit", 'float')]), _coconut.union_variant):  #92 (line in Coconut source)
    __slots__ = ()  #92 (line in Coconut source)
    _coconut_is_data = True  #92 (line in Coconut source)
    __match_args__ = ('limit',)  #92 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #92 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #92 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #92 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #92 (line in Coconut source)
    def __eq__(self, other):  #92 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #92 (line in Coconut source)
    def __hash__(self):  #92 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #92 (line in Coconut source)
    if not TYPE_CHECKING:  #92 (line in Coconut source)
        limit: float  #92 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #92 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #92 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #92 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #92 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #92 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (limit,) = _coconut.data_field_getters(1)  #92 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #92 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('limit',))  #92 (line in Coconut source)


if TYPE_CHECKING:  #85 (line in Coconut source)
    Join = JoinRound | JoinMiter  #85 (line in Coconut source)
else:  #85 (line in Coconut source)
    _coconut_union_Join.__union_variants__ = (JoinRound, JoinMiter)  #85 (line in Coconut source)
    _coconut_union_Join.__union__ = _coconut_union_Join  #85 (line in Coconut source)
    Join = _coconut_union_Join  #85 (line in Coconut source)

class _coconut_union_FillMethod(_coconut.union_base):  #95 (line in Coconut source)
    """
    data FillMethod = FillWinding | FillEvenOdd
    -- what's inside of a shape that crosses itself: everything that it goes
    --  around, or what's crossed into an odd number of times
    """  #100 (line in Coconut source)
    __slots__ = ()  #95 (line in Coconut source)
    if TYPE_CHECKING:  #95 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[FillWinding], _coconut.typing.Type[FillEvenOdd]], ...]]'  #95 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_FillMethod]]'  #95 (line in Coconut source)
    else:  #95 (line in Coconut source)
        _coconut_union_variants = ('FillWinding', 'FillEvenOdd')  #95 (line in Coconut source)
_coconut.class_named(_coconut_py_str('FillMethod'))(_coconut_union_FillMethod)  #95 (line in Coconut source)
class FillWinding(_coconut_union_FillMethod, _coconut.collections.namedtuple("FillWinding", ()), _coconut.union_variant):  #101 (line in Coconut source)
    __slots__ = ()  #101 (line in Coconut source)
    _coconut_is_data = True  #101 (line in Coconut source)
    __match_args__ = ()  #101 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #101 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #101 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #101 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #101 (line in Coconut source)
    def __eq__(self, other):  #101 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #101 (line in Coconut source)
    def __hash__(self):  #101 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #101 (line in Coconut source)
    if not TYPE_CHECKING:  #101 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #101 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #101 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #101 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #101 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #101 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #101 (line in Coconut source)

class FillEvenOdd(_coconut_union_FillMethod, _coconut.collections.namedtuple("FillEvenOdd", ()), _coconut.union_variant):  #102 (line in Coconut source)
    __slots__ = ()  #102 (line in Coconut source)
    _coconut_is_data = True  #102 (line in Coconut source)
    __match_args__ = ()  #102 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #102 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #102 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #102 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #102 (line in Coconut source)
    def __eq__(self, other):  #102 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #102 (line in Coconut source)
    def __hash__(self):  #102 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #102 (line in Coconut source)
    if not TYPE_CHECKING:  #102 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #102 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #102 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #102 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #102 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #102 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #102 (line in Coconut source)



if TYPE_CHECKING:  #95 (line in Coconut source)
    FillMethod = FillWinding | FillEvenOdd  #95 (line in Coconut source)
else:  #95 (line in Coconut source)
    _coconut_union_FillMethod.__union_variants__ = (FillWinding, FillEvenOdd)  #95 (line in Coconut source)
    _coconut_union_FillMethod.__union__ = _coconut_union_FillMethod  #95 (line in Coconut source)
    FillMethod = _coconut_union_FillMethod  #95 (line in Coconut source)

deriving("Enum", "Bounded")(FillMethod)  #105 (line in Coconut source)


class _coconut_union_Sampler(_coconut.union_base):  #108 (line in Coconut source)
    """
    data SamplerRepeat = SamplerPad | SamplerRepeat | SamplerReflect
    -- what's outside of a texture: its edge, the texture again, or its reflection
    """  #112 (line in Coconut source)
    __slots__ = ()  #108 (line in Coconut source)
    if TYPE_CHECKING:  #108 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[SamplerPad], _coconut.typing.Type[SamplerRepeat], _coconut.typing.Type[SamplerReflect]], ...]]'  #108 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Sampler]]'  #108 (line in Coconut source)
    else:  #108 (line in Coconut source)
        _coconut_union_variants = ('SamplerPad', 'SamplerRepeat', 'SamplerReflect')  #108 (line in Coconut source)
_coconut.class_named(_coconut_py_str('Sampler'))(_coconut_union_Sampler)  #108 (line in Coconut source)
class SamplerPad(_coconut_union_Sampler, _coconut.collections.namedtuple("SamplerPad", ()), _coconut.union_variant):  #113 (line in Coconut source)
    __slots__ = ()  #113 (line in Coconut source)
    _coconut_is_data = True  #113 (line in Coconut source)
    __match_args__ = ()  #113 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #113 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #113 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #113 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #113 (line in Coconut source)
    def __eq__(self, other):  #113 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #113 (line in Coconut source)
    def __hash__(self):  #113 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #113 (line in Coconut source)
    if not TYPE_CHECKING:  #113 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #113 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #113 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #113 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #113 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #113 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #113 (line in Coconut source)

class SamplerRepeat(_coconut_union_Sampler, _coconut.collections.namedtuple("SamplerRepeat", ()), _coconut.union_variant):  #114 (line in Coconut source)
    __slots__ = ()  #114 (line in Coconut source)
    _coconut_is_data = True  #114 (line in Coconut source)
    __match_args__ = ()  #114 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #114 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #114 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #114 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #114 (line in Coconut source)
    def __eq__(self, other):  #114 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #114 (line in Coconut source)
    def __hash__(self):  #114 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #114 (line in Coconut source)
    if not TYPE_CHECKING:  #114 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #114 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #114 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #114 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #114 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #114 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #114 (line in Coconut source)

class SamplerReflect(_coconut_union_Sampler, _coconut.collections.namedtuple("SamplerReflect", ()), _coconut.union_variant):  #115 (line in Coconut source)
    __slots__ = ()  #115 (line in Coconut source)
    _coconut_is_data = True  #115 (line in Coconut source)
    __match_args__ = ()  #115 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #115 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #115 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #115 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #115 (line in Coconut source)
    def __eq__(self, other):  #115 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #115 (line in Coconut source)
    def __hash__(self):  #115 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #115 (line in Coconut source)
    if not TYPE_CHECKING:  #115 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #115 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #115 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #115 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #115 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #115 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #115 (line in Coconut source)



if TYPE_CHECKING:  #108 (line in Coconut source)
    Sampler = SamplerPad | SamplerRepeat | SamplerReflect  #108 (line in Coconut source)
else:  #108 (line in Coconut source)
    _coconut_union_Sampler.__union_variants__ = (SamplerPad, SamplerRepeat, SamplerReflect)  #108 (line in Coconut source)
    _coconut_union_Sampler.__union__ = _coconut_union_Sampler  #108 (line in Coconut source)
    Sampler = _coconut_union_Sampler  #108 (line in Coconut source)

deriving("Enum", "Bounded")(Sampler)  #118 (line in Coconut source)

#: type DashPattern = [Float]
#: -- the lengths of dashes and the gaps between them, by turns
if TYPE_CHECKING:  #122 (line in Coconut source)
    DashPattern = _coconut.TypeAliasType("DashPattern", '_coconut.typing.Sequence[float]')  # type: _coconut.typing.TypeAlias  #122 (line in Coconut source)
else:  #122 (line in Coconut source)
    DashPattern = _coconut_type_alias('DashPattern', '_coconut.typing.Sequence[float]', _coconut.globals())  #122 (line in Coconut source)

#: type StrokeWidth = Float
if TYPE_CHECKING:  #124 (line in Coconut source)
    StrokeWidth = _coconut.TypeAliasType("StrokeWidth", 'float')  # type: _coconut.typing.TypeAlias  #124 (line in Coconut source)
else:  #124 (line in Coconut source)
    StrokeWidth = _coconut_type_alias('StrokeWidth', 'float', _coconut.globals())  #124 (line in Coconut source)


# (anything that toPrimitives takes)
if TYPE_CHECKING:  #127 (line in Coconut source)
    Shape = _coconut.TypeAliasType("Shape", 'T.Any')  # type: _coconut.typing.TypeAlias  #127 (line in Coconut source)
else:  #127 (line in Coconut source)
    Shape = _coconut_type_alias('Shape', 'T.Any', _coconut.globals())  #127 (line in Coconut source)



if TYPE_CHECKING:  #130 (line in Coconut source)
    @_coconut_tco  #130 (line in Coconut source)
    def toPrimitives(shape: Shape) -> T.List[Primitive]:  #130 (line in Coconut source)
        """
    toPrimitives :: Geometry a => a -> [Primitive]
    """  #130 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #130 (line in Coconut source)
else:  #130 (line in Coconut source)
    @_coconut_tco  #130 (line in Coconut source)
    @_coconut_match_params('0 shape', {"shape": 'Shape', "return": 'T.List[Primitive]'})  #133 (line in Coconut source)
    def toPrimitives(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #130 (line in Coconut source)
        """
    toPrimitives :: Geometry a => a -> [Primitive]
    """  #130 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #130 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #130 (line in Coconut source)

        if TYPE_CHECKING:  #130 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #130 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #130 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #130 (line in Coconut source)
        if not _coconut_match_check_0:  #135 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #135 (line in Coconut source)
            if TYPE_CHECKING:  #135 (line in Coconut source)
                _coconut_match_set_name_shape = _coconut_sentinel  #135 (line in Coconut source)
                shape = _coconut_sentinel  #135 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("shape" in _coconut_match_kwargs)):  #135 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("shape")  #135 (line in Coconut source)
                _coconut_match_set_name_shape = _coconut_match_temp_0  #135 (line in Coconut source)
                if not _coconut_match_kwargs:  #135 (line in Coconut source)
                    _coconut_match_check_0 = True  #135 (line in Coconut source)
            if _coconut_match_check_0:  #135 (line in Coconut source)
                shape = _coconut_match_set_name_shape  #135 (line in Coconut source)
                if (hasattr)(shape, "__toPrimitives__"):  #135 (line in Coconut source)

                    return _coconut_tail_call_of(shape.__toPrimitives__)()  #135 (line in Coconut source)
                else:  #135 (line in Coconut source)
                    _coconut_match_check_0 = False  #135 (line in Coconut source)

        if not _coconut_match_check_0:  #136 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #136 (line in Coconut source)
            if TYPE_CHECKING:  #136 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #136 (line in Coconut source)
                _coconut_match_set_name_shapes = _coconut_sentinel  #136 (line in Coconut source)
                shapes = _coconut_sentinel  #136 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("shapes" in _coconut_match_kwargs)):  #136 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("shapes")  #136 (line in Coconut source)
                _coconut_match_set_name_shapes = _coconut_match_temp_1  #136 (line in Coconut source)
                if not _coconut_match_kwargs:  #136 (line in Coconut source)
                    _coconut_match_check_0 = True  #136 (line in Coconut source)
            if _coconut_match_check_0:  #136 (line in Coconut source)
                shapes = _coconut_match_set_name_shapes  #136 (line in Coconut source)

                return [prim for shape in shapes for prim in toPrimitives(shape)]  #136 (line in Coconut source)


#: listToPrims :: (Geometry a, Foldable f) => f a -> [Primitive]

        if _coconut_match_check_0 is False:  #130 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def toPrimitives:', _coconut_match_args, _coconut_match_kwargs)  #130 (line in Coconut source)




listToPrims = toPrimitives  #140 (line in Coconut source)


def toPrim(prim: Primitive) -> Primitive:  #143 (line in Coconut source)
    """
    toPrim :: Primitivable a => a -> Primitive
    """  #146 (line in Coconut source)
    return prim  #147 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toPrim)  #143 (line in Coconut source)


def pathToPrimitives(path: Path) -> T.List[Primitive]:  #150 (line in Coconut source)
    """
    pathToPrimitives :: Path -> [Primitive]
    """  #153 (line in Coconut source)
    places = [path.pathOriginPoint, *(command.to for command in path.pathCommand)]  #154 (line in Coconut source)
    drawn = [_from(place, command) for place, command in zip(places, path.pathCommand)]  #155 (line in Coconut source)
    return [*drawn, Line(places[-1], places[0])] if path.pathClose and places[-1] != places[0] else drawn  #156 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pathToPrimitives)  #150 (line in Coconut source)


if TYPE_CHECKING:  #159 (line in Coconut source)
    def _from(place: Point, command: PathCommand) -> Primitive:  #159 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #159 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_0(place: Point, command: PathCommand) -> None:  #159 (line in Coconut source)
        if _coconut.isinstance(command, PathLineTo) or _coconut.isinstance(command, PathQuadraticBezierCurveTo) or _coconut.isinstance(command, PathCubicBezierCurveTo):  #159 (line in Coconut source)
            pass  #159 (line in Coconut source)
        else:  #159 (line in Coconut source)
            _coconut.match_must_be_total(command)  #159 (line in Coconut source)

else:  #159 (line in Coconut source)
    @_coconut_match_params('2 place, command', {"place": 'Point', "command": 'PathCommand', "return": 'Primitive'})  #159 (line in Coconut source)
    def _from(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #159 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #159 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #159 (line in Coconut source)

        if TYPE_CHECKING:  #159 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #159 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #159 (line in Coconut source)
        if not _coconut_match_check_1:  #161 (line in Coconut source)
            if TYPE_CHECKING:  #161 (line in Coconut source)
                _coconut_match_set_name_place = _coconut_sentinel  #161 (line in Coconut source)
                _coconut_match_set_name_to = _coconut_sentinel  #161 (line in Coconut source)
                place = _coconut_sentinel  #161 (line in Coconut source)
                to = _coconut_sentinel  #161 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("place" not in _coconut_match_kwargs):  #161 (line in Coconut source)
                _coconut_match_set_name_place = _coconut_match_args[0]  #161 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[1]  #161 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, PathLineTo):  #161 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_temp_2 if _coconut_type(_coconut_match_temp_2) is PathLineTo and _coconut.len(_coconut_match_temp_2) == 1 else _coconut_match_data_fields(_coconut_match_temp_2, PathLineTo, 'PathLineTo', 1)  #161 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #161 (line in Coconut source)
                        _coconut_match_set_name_to = _coconut_match_temp_3[0]  #161 (line in Coconut source)
                        if not _coconut_match_kwargs:  #161 (line in Coconut source)
                            _coconut_match_check_1 = True  #161 (line in Coconut source)
            if _coconut_match_check_1:  #161 (line in Coconut source)
                place = _coconut_match_set_name_place  #161 (line in Coconut source)
                to = _coconut_match_set_name_to  #161 (line in Coconut source)

                return Line(place, to)  #161 (line in Coconut source)

        if not _coconut_match_check_1:  #162 (line in Coconut source)
            if TYPE_CHECKING:  #162 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #162 (line in Coconut source)
                _coconut_match_set_name_place = _coconut_sentinel  #162 (line in Coconut source)
                _coconut_match_set_name_control = _coconut_sentinel  #162 (line in Coconut source)
                _coconut_match_set_name_to = _coconut_sentinel  #162 (line in Coconut source)
                place = _coconut_sentinel  #162 (line in Coconut source)
                control = _coconut_sentinel  #162 (line in Coconut source)
                to = _coconut_sentinel  #162 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("place" not in _coconut_match_kwargs):  #162 (line in Coconut source)
                _coconut_match_set_name_place = _coconut_match_args[0]  #162 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1]  #162 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, PathQuadraticBezierCurveTo):  #162 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_temp_4 if _coconut_type(_coconut_match_temp_4) is PathQuadraticBezierCurveTo and _coconut.len(_coconut_match_temp_4) == 2 else _coconut_match_data_fields(_coconut_match_temp_4, PathQuadraticBezierCurveTo, 'PathQuadraticBezierCurveTo', 2)  #162 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #162 (line in Coconut source)
                        _coconut_match_set_name_control = _coconut_match_temp_5[0]  #162 (line in Coconut source)
                        _coconut_match_set_name_to = _coconut_match_temp_5[1]  #162 (line in Coconut source)
                        if not _coconut_match_kwargs:  #162 (line in Coconut source)
                            _coconut_match_check_1 = True  #162 (line in Coconut source)
            if _coconut_match_check_1:  #162 (line in Coconut source)
                place = _coconut_match_set_name_place  #162 (line in Coconut source)
                control = _coconut_match_set_name_control  #162 (line in Coconut source)
                to = _coconut_match_set_name_to  #162 (line in Coconut source)

                return Bezier(place, control, to)  #162 (line in Coconut source)

        if not _coconut_match_check_1:  #163 (line in Coconut source)
            if TYPE_CHECKING:  #163 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #163 (line in Coconut source)
                _coconut_match_set_name_place = _coconut_sentinel  #163 (line in Coconut source)
                _coconut_match_set_name_control1 = _coconut_sentinel  #163 (line in Coconut source)
                _coconut_match_set_name_control2 = _coconut_sentinel  #163 (line in Coconut source)
                _coconut_match_set_name_to = _coconut_sentinel  #163 (line in Coconut source)
                place = _coconut_sentinel  #163 (line in Coconut source)
                control1 = _coconut_sentinel  #163 (line in Coconut source)
                control2 = _coconut_sentinel  #163 (line in Coconut source)
                to = _coconut_sentinel  #163 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("place" not in _coconut_match_kwargs):  #163 (line in Coconut source)
                _coconut_match_set_name_place = _coconut_match_args[0]  #163 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[1]  #163 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, PathCubicBezierCurveTo):  #163 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_temp_6 if _coconut_type(_coconut_match_temp_6) is PathCubicBezierCurveTo and _coconut.len(_coconut_match_temp_6) == 3 else _coconut_match_data_fields(_coconut_match_temp_6, PathCubicBezierCurveTo, 'PathCubicBezierCurveTo', 3)  #163 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #163 (line in Coconut source)
                        _coconut_match_set_name_control1 = _coconut_match_temp_7[0]  #163 (line in Coconut source)
                        _coconut_match_set_name_control2 = _coconut_match_temp_7[1]  #163 (line in Coconut source)
                        _coconut_match_set_name_to = _coconut_match_temp_7[2]  #163 (line in Coconut source)
                        if not _coconut_match_kwargs:  #163 (line in Coconut source)
                            _coconut_match_check_1 = True  #163 (line in Coconut source)
            if _coconut_match_check_1:  #163 (line in Coconut source)
                place = _coconut_match_set_name_place  #163 (line in Coconut source)
                control1 = _coconut_match_set_name_control1  #163 (line in Coconut source)
                control2 = _coconut_match_set_name_control2  #163 (line in Coconut source)
                to = _coconut_match_set_name_to  #163 (line in Coconut source)

                return CubicBezier(place, control1, control2, to)  #163 (line in Coconut source)


# Points:



        if _coconut_match_check_1 is False:  #159 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _from:', _coconut_match_args, _coconut_match_kwargs)  #159 (line in Coconut source)




if TYPE_CHECKING:  #169 (line in Coconut source)
    _coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #169 (line in Coconut source)
    @_coconut_tco  #169 (line in Coconut source)
    def transform(func: _coconut.typing.Callable[[Point], Point], x: _coconut_typevar_A_0) -> _coconut_typevar_A_0:  #169 (line in Coconut source)
        """
    transform :: Transformable a => (Point -> Point) -> a -> a
    -- applies a function to every point of a shape, or of a list of them
    """  #169 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #169 (line in Coconut source)
else:  #169 (line in Coconut source)
    @_coconut_tco  #169 (line in Coconut source)
    @_coconut_match_params('0 func, x', {"func": '_coconut.typing.Callable[[Point], Point]'})  #173 (line in Coconut source)
    def transform(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #169 (line in Coconut source)
        """
    transform :: Transformable a => (Point -> Point) -> a -> a
    -- applies a function to every point of a shape, or of a list of them
    """  #169 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #169 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #169 (line in Coconut source)

        if TYPE_CHECKING:  #169 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #169 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #169 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #169 (line in Coconut source)
        if not _coconut_match_check_2:  #175 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #175 (line in Coconut source)
            if TYPE_CHECKING:  #175 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #175 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #175 (line in Coconut source)
                func = _coconut_sentinel  #175 (line in Coconut source)
                x = _coconut_sentinel  #175 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #175 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #175 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #175 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_8  #175 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_9, V2):  #175 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_9  #175 (line in Coconut source)
                    if not _coconut_match_kwargs:  #175 (line in Coconut source)
                        _coconut_match_check_2 = True  #175 (line in Coconut source)
            if _coconut_match_check_2:  #175 (line in Coconut source)
                func = _coconut_match_set_name_func  #175 (line in Coconut source)
                x = _coconut_match_set_name_x  #175 (line in Coconut source)

                return _coconut_tail_call_of(func)(x)  #175 (line in Coconut source)

        if not _coconut_match_check_2:  #176 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #176 (line in Coconut source)
            if TYPE_CHECKING:  #176 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #176 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #176 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #176 (line in Coconut source)
                func = _coconut_sentinel  #176 (line in Coconut source)
                x = _coconut_sentinel  #176 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #176 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #176 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #176 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_10  #176 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_11  #176 (line in Coconut source)
                if not _coconut_match_kwargs:  #176 (line in Coconut source)
                    _coconut_match_check_2 = True  #176 (line in Coconut source)
            if _coconut_match_check_2:  #176 (line in Coconut source)
                func = _coconut_match_set_name_func  #176 (line in Coconut source)
                x = _coconut_match_set_name_x  #176 (line in Coconut source)
                if (hasattr)(x, "__withPoints__"):  #176 (line in Coconut source)

                    return _coconut_tail_call_of(x.__withPoints__)([func(point) for point in x.__points__()])  #176 (line in Coconut source)
                else:  #176 (line in Coconut source)
                    _coconut_match_check_2 = False  #176 (line in Coconut source)

        if not _coconut_match_check_2:  #177 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #177 (line in Coconut source)
            if TYPE_CHECKING:  #177 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #177 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #177 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_sentinel  #177 (line in Coconut source)
                func = _coconut_sentinel  #177 (line in Coconut source)
                xs = _coconut_sentinel  #177 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("xs" in _coconut_match_kwargs)):  #177 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #177 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("xs")  #177 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_12  #177 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_match_temp_13  #177 (line in Coconut source)
                if not _coconut_match_kwargs:  #177 (line in Coconut source)
                    _coconut_match_check_2 = True  #177 (line in Coconut source)
            if _coconut_match_check_2:  #177 (line in Coconut source)
                func = _coconut_match_set_name_func  #177 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #177 (line in Coconut source)

                return [transform(func, x) for x in xs]  #177 (line in Coconut source)



        if _coconut_match_check_2 is False:  #169 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def transform[A]:', _coconut_match_args, _coconut_match_kwargs)  #169 (line in Coconut source)




if TYPE_CHECKING:  #180 (line in Coconut source)
    @_coconut_tco  #180 (line in Coconut source)
    def transformM(func: _coconut.typing.Callable[[Point], T.Any], x: T.Any) -> T.Any:  #180 (line in Coconut source)
        """
    transformM :: (Transformable a, Monad m) => (Point -> m Point) -> a -> m a
    """  #180 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #180 (line in Coconut source)
else:  #180 (line in Coconut source)
    @_coconut_tco  #180 (line in Coconut source)
    @_coconut_match_params('0 func, x', {"func": '_coconut.typing.Callable[[Point], T.Any]', "x": 'T.Any', "return": 'T.Any'})  #183 (line in Coconut source)
    def transformM(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #180 (line in Coconut source)
        """
    transformM :: (Transformable a, Monad m) => (Point -> m Point) -> a -> m a
    """  #180 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #180 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #180 (line in Coconut source)

        if TYPE_CHECKING:  #180 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #180 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #180 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #180 (line in Coconut source)
        if not _coconut_match_check_3:  #185 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #185 (line in Coconut source)
            if TYPE_CHECKING:  #185 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #185 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #185 (line in Coconut source)
                func = _coconut_sentinel  #185 (line in Coconut source)
                x = _coconut_sentinel  #185 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #185 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #185 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #185 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_14  #185 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_15, V2):  #185 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_15  #185 (line in Coconut source)
                    if not _coconut_match_kwargs:  #185 (line in Coconut source)
                        _coconut_match_check_3 = True  #185 (line in Coconut source)
            if _coconut_match_check_3:  #185 (line in Coconut source)
                func = _coconut_match_set_name_func  #185 (line in Coconut source)
                x = _coconut_match_set_name_x  #185 (line in Coconut source)

                return _coconut_tail_call_of(func)(x)  #185 (line in Coconut source)

        if not _coconut_match_check_3:  #186 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #186 (line in Coconut source)
            if TYPE_CHECKING:  #186 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #186 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #186 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #186 (line in Coconut source)
                func = _coconut_sentinel  #186 (line in Coconut source)
                x = _coconut_sentinel  #186 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #186 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #186 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #186 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_16  #186 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_17  #186 (line in Coconut source)
                if not _coconut_match_kwargs:  #186 (line in Coconut source)
                    _coconut_match_check_3 = True  #186 (line in Coconut source)
            if _coconut_match_check_3:  #186 (line in Coconut source)
                func = _coconut_match_set_name_func  #186 (line in Coconut source)
                x = _coconut_match_set_name_x  #186 (line in Coconut source)
                if (hasattr)(x, "__withPoints__"):  #186 (line in Coconut source)

                    return _coconut_tail_call_of(fmap)(x.__withPoints__, traverse(func, x.__points__()))  #186 (line in Coconut source)
                else:  #186 (line in Coconut source)
                    _coconut_match_check_3 = False  #186 (line in Coconut source)

        if not _coconut_match_check_3:  #187 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #187 (line in Coconut source)
            if TYPE_CHECKING:  #187 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #187 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #187 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_sentinel  #187 (line in Coconut source)
                func = _coconut_sentinel  #187 (line in Coconut source)
                xs = _coconut_sentinel  #187 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("xs" in _coconut_match_kwargs)):  #187 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #187 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("xs")  #187 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_18  #187 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_match_temp_19  #187 (line in Coconut source)
                if not _coconut_match_kwargs:  #187 (line in Coconut source)
                    _coconut_match_check_3 = True  #187 (line in Coconut source)
            if _coconut_match_check_3:  #187 (line in Coconut source)
                func = _coconut_match_set_name_func  #187 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #187 (line in Coconut source)

                return _coconut_tail_call_of(traverse)(lambda x: transformM(func, x), list(xs))  #187 (line in Coconut source)



        if _coconut_match_check_3 is False:  #180 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def transformM:', _coconut_match_args, _coconut_match_kwargs)  #180 (line in Coconut source)




if TYPE_CHECKING:  #190 (line in Coconut source)
    @_coconut_tco  #190 (line in Coconut source)
    def pointsOf(x: T.Any) -> T.List[Point]:  #190 (line in Coconut source)
        """
    -- all of the points of a shape, or of a list of them
    """  #190 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #190 (line in Coconut source)
else:  #190 (line in Coconut source)
    @_coconut_tco  #190 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": 'T.List[Point]'})  #193 (line in Coconut source)
    def pointsOf(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #190 (line in Coconut source)
        """
    -- all of the points of a shape, or of a list of them
    """  #190 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #190 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #190 (line in Coconut source)

        if TYPE_CHECKING:  #190 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #190 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #190 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #190 (line in Coconut source)
        if not _coconut_match_check_4:  #195 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #195 (line in Coconut source)
            if TYPE_CHECKING:  #195 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #195 (line in Coconut source)
                x = _coconut_sentinel  #195 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #195 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #195 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_20, V2):  #195 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_20  #195 (line in Coconut source)
                    if not _coconut_match_kwargs:  #195 (line in Coconut source)
                        _coconut_match_check_4 = True  #195 (line in Coconut source)
            if _coconut_match_check_4:  #195 (line in Coconut source)
                x = _coconut_match_set_name_x  #195 (line in Coconut source)

                return [x,]  #195 (line in Coconut source)

        if not _coconut_match_check_4:  #196 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #196 (line in Coconut source)
            if TYPE_CHECKING:  #196 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #196 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #196 (line in Coconut source)
                x = _coconut_sentinel  #196 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #196 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #196 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_21  #196 (line in Coconut source)
                if not _coconut_match_kwargs:  #196 (line in Coconut source)
                    _coconut_match_check_4 = True  #196 (line in Coconut source)
            if _coconut_match_check_4:  #196 (line in Coconut source)
                x = _coconut_match_set_name_x  #196 (line in Coconut source)
                if (hasattr)(x, "__points__"):  #196 (line in Coconut source)

                    return _coconut_tail_call_of(x.__points__)()  #196 (line in Coconut source)
                else:  #196 (line in Coconut source)
                    _coconut_match_check_4 = False  #196 (line in Coconut source)

        if not _coconut_match_check_4:  #197 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #197 (line in Coconut source)
            if TYPE_CHECKING:  #197 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #197 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_sentinel  #197 (line in Coconut source)
                xs = _coconut_sentinel  #197 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("xs" in _coconut_match_kwargs)):  #197 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("xs")  #197 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_match_temp_22  #197 (line in Coconut source)
                if not _coconut_match_kwargs:  #197 (line in Coconut source)
                    _coconut_match_check_4 = True  #197 (line in Coconut source)
            if _coconut_match_check_4:  #197 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #197 (line in Coconut source)

                return [point for x in xs for point in pointsOf(x)]  #197 (line in Coconut source)



        if _coconut_match_check_4 is False:  #190 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def pointsOf:', _coconut_match_args, _coconut_match_kwargs)  #190 (line in Coconut source)




_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #200 (line in Coconut source)

def foldPoints(func: _coconut.typing.Callable[[_coconut_typevar_B_0, Point], _coconut_typevar_B_0], start: _coconut_typevar_B_0, x: T.Any) -> _coconut_typevar_B_0:  #200 (line in Coconut source)
    """
    foldPoints :: PointFoldable a => (b -> Point -> b) -> b -> a -> b
    """  #203 (line in Coconut source)
    return reduce(func, pointsOf(x), start)  #204 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldPoints)  #200 (line in Coconut source)


def firstPointOf(prim: Primitive) -> Point:  #207 (line in Coconut source)
    """
    firstPointOf :: Primitive -> Point
    """  #210 (line in Coconut source)
    return tuple(prim)[0]  #211 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(firstPointOf)  #207 (line in Coconut source)


def lastPointOf(prim: Primitive) -> Point:  #214 (line in Coconut source)
    """
    lastPointOf :: Primitive -> Point
    """  #217 (line in Coconut source)
    return tuple(prim)[-1]  #218 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lastPointOf)  #214 (line in Coconut source)


def firstTangeantOf(prim: Primitive) -> Vector:  #221 (line in Coconut source)
    """
    firstTangeantOf :: Primitive -> Vector
    -- the direction that it starts in
    """  #225 (line in Coconut source)
    points = tuple(prim)  #226 (line in Coconut source)
    first = points[1] - points[0]  #227 (line in Coconut source)
    return first if len(points) == 2 or first.x**2 + first.y**2 > 1e-6 else points[2] - points[1]  #228 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(firstTangeantOf)  #221 (line in Coconut source)


def lastTangeantOf(prim: Primitive) -> Vector:  #231 (line in Coconut source)
    """
    lastTangeantOf :: Primitive -> Vector
    """  #234 (line in Coconut source)
    points = tuple(prim)  #235 (line in Coconut source)
    return points[-1] - points[-2]  #236 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lastTangeantOf)  #231 (line in Coconut source)


def lineFromPath(points: _coconut.typing.Sequence[Point]) -> T.List[Primitive]:  #239 (line in Coconut source)
    """
    lineFromPath :: [Point] -> [Line]
    -- the lines between points
    """  #243 (line in Coconut source)
    return [Line(p, q) for p, q in zip(points, points[1:])]  #244 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lineFromPath)  #239 (line in Coconut source)


def bezierFromPath(points: _coconut.typing.Sequence[Point]) -> T.List[Primitive]:  #247 (line in Coconut source)
    """
    bezierFromPath :: [Point] -> [Bezier]
    -- curves through every second point
    """  #251 (line in Coconut source)
    return [Bezier(*points[i:i + 3]) for i in range(0, len(points) - 2, 2)]  #252 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bezierFromPath)  #247 (line in Coconut source)


def cubicBezierFromPath(points: _coconut.typing.Sequence[Point]) -> T.List[Primitive]:  #255 (line in Coconut source)
    """
    cubicBezierFromPath :: [Point] -> [CubicBezier]
    -- curves through every third point
    """  #259 (line in Coconut source)
    return [CubicBezier(*points[i:i + 4]) for i in range(0, len(points) - 3, 3)]  #260 (line in Coconut source)


# Bounds:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cubicBezierFromPath)  #255 (line in Coconut source)


class PlaneBound(_coconut.typing.NamedTuple("PlaneBound", [("planeMinBound", 'Point'), ("planeMaxBound", 'Point')])):  #266 (line in Coconut source)
    """
    data PlaneBound = PlaneBound {_planeMinBound, _planeMaxBound :: !Point}
    -- the smallest rectangle around something. A Monoid
    """  #270 (line in Coconut source)

    __slots__ = ()  #266 (line in Coconut source)
    _coconut_is_data = True  #266 (line in Coconut source)
    __match_args__ = ('planeMinBound', 'planeMaxBound')  #266 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #266 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #266 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #266 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #266 (line in Coconut source)
    def __eq__(self, other):  #266 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #266 (line in Coconut source)
    def __hash__(self):  #266 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #266 (line in Coconut source)
    if not TYPE_CHECKING:  #266 (line in Coconut source)
        planeMinBound: Point  #266 (line in Coconut source)
        planeMaxBound: Point  #266 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #266 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #266 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #266 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #266 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #266 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (planeMinBound, planeMaxBound,) = _coconut.data_field_getters(2)  #266 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #266 (line in Coconut source)

    def __mappend__(self, other: PlaneBound) -> PlaneBound:  #272 (line in Coconut source)
        _coconut_match_to_0 = self, other  #273 (line in Coconut source)
        _coconut_match_check_5 = False  #273 (line in Coconut source)
        if TYPE_CHECKING:  #273 (line in Coconut source)
            _coconut_match_set_name_low1 = _coconut_sentinel  #273 (line in Coconut source)
            _coconut_match_set_name_high1 = _coconut_sentinel  #273 (line in Coconut source)
            _coconut_match_set_name_low2 = _coconut_sentinel  #273 (line in Coconut source)
            _coconut_match_set_name_high2 = _coconut_sentinel  #273 (line in Coconut source)
            low1 = _coconut_sentinel  #273 (line in Coconut source)
            high1 = _coconut_sentinel  #273 (line in Coconut source)
            low2 = _coconut_sentinel  #273 (line in Coconut source)
            high2 = _coconut_sentinel  #273 (line in Coconut source)
        if (not TYPE_CHECKING and (_coconut.isinstance(_coconut_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_to_0, _coconut.list)) or _coconut.isinstance(_coconut_match_to_0, _coconut.abc.Iterable)):  #273 (line in Coconut source)
            _coconut_match_temp_23 = _coconut.tuple(_coconut_match_to_0)  #273 (line in Coconut source)
            if _coconut.len(_coconut_match_temp_23) == 2:  #273 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_temp_23[0]  #273 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_temp_23[1]  #273 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_24, PlaneBound)) and (_coconut.isinstance(_coconut_match_temp_25, PlaneBound)):  #273 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_fields(_coconut_match_temp_24, PlaneBound, 'PlaneBound', 2)  # type: _coconut_matched_fields  #273 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_fields(_coconut_match_temp_25, PlaneBound, 'PlaneBound', 2)  # type: _coconut_matched_fields  #273 (line in Coconut source)
                    if (_coconut_match_temp_26 is not None) and (_coconut_match_temp_27 is not None):  #273 (line in Coconut source)
                        _coconut_match_set_name_low1 = _coconut_match_temp_26[0]  #273 (line in Coconut source)
                        _coconut_match_set_name_high1 = _coconut_match_temp_26[1]  #273 (line in Coconut source)
                        _coconut_match_set_name_low2 = _coconut_match_temp_27[0]  #273 (line in Coconut source)
                        _coconut_match_set_name_high2 = _coconut_match_temp_27[1]  #273 (line in Coconut source)
                        _coconut_match_check_5 = True  #273 (line in Coconut source)
        if _coconut_match_check_5:  #273 (line in Coconut source)
            low1 = _coconut_match_set_name_low1  #273 (line in Coconut source)
            high1 = _coconut_match_set_name_high1  #273 (line in Coconut source)
            low2 = _coconut_match_set_name_low2  #273 (line in Coconut source)
            high2 = _coconut_match_set_name_high2  #273 (line in Coconut source)
        if _coconut_match_check_5 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_to_0, _coconut.list)) and (not _coconut.isinstance(_coconut_match_to_0, _coconut.abc.Sequence) or _coconut.isinstance(_coconut_match_to_0, _coconut.str_like_types))):  #273 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'PlaneBound(low1, high1), PlaneBound(low2, high2) = self, other\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #273 (line in Coconut source)
        if _coconut_match_check_5 is False:  #273 (line in Coconut source)
            raise _coconut_MatchError('PlaneBound(low1, high1), PlaneBound(low2, high2) = self, other', _coconut_match_to_0)  #273 (line in Coconut source)

        return PlaneBound(  #274 (line in Coconut source)
            V2(min(low1.x, low2.x), min(low1.y, low2.y)),  #275 (line in Coconut source)
            V2(max(high1.x, high2.x), max(high1.y, high2.y)))  #276 (line in Coconut source)


    @classmethod  #279 (line in Coconut source)
    def __mempty__(cls) -> PlaneBound:  #280 (line in Coconut source)
        return PlaneBound(V2(float("inf"), float("inf")), V2(float("-inf"), float("-inf")))  #280 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('planeMinBound', 'planeMaxBound'))  #280 (line in Coconut source)

def boundWidth(bound: PlaneBound) -> float:  #283 (line in Coconut source)
    """
    boundWidth :: PlaneBound -> Float
    """  #286 (line in Coconut source)
    return bound.planeMaxBound.x - bound.planeMinBound.x  #287 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(boundWidth)  #283 (line in Coconut source)


def boundHeight(bound: PlaneBound) -> float:  #290 (line in Coconut source)
    """
    boundHeight :: PlaneBound -> Float
    """  #293 (line in Coconut source)
    return bound.planeMaxBound.y - bound.planeMinBound.y  #294 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(boundHeight)  #290 (line in Coconut source)


@_coconut_tco  #297 (line in Coconut source)
def boundLowerLeftCorner(bound: PlaneBound) -> Point:  #297 (line in Coconut source)
    """
    boundLowerLeftCorner :: PlaneBound -> Point
    """  #300 (line in Coconut source)
    return _coconut_tail_call_of(V2)(bound.planeMinBound.x, bound.planeMaxBound.y)  #301 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(boundLowerLeftCorner)  #297 (line in Coconut source)


if TYPE_CHECKING:  #304 (line in Coconut source)
    @_coconut_tco  #304 (line in Coconut source)
    def planeBounds(x: T.Any) -> PlaneBound:  #304 (line in Coconut source)
        """
    planeBounds :: PlaneBoundable a => a -> PlaneBound
    -- of a point, a primitive, or anything that has a list of those
    """  #304 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #304 (line in Coconut source)
else:  #304 (line in Coconut source)
    @_coconut_tco  #304 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": 'PlaneBound'})  #308 (line in Coconut source)
    def planeBounds(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #304 (line in Coconut source)
        """
    planeBounds :: PlaneBoundable a => a -> PlaneBound
    -- of a point, a primitive, or anything that has a list of those
    """  #304 (line in Coconut source)
        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #304 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #304 (line in Coconut source)
        while True:  #304 (line in Coconut source)

            _coconut_match_check_6 = False  # type: _coconut.bool  #304 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #304 (line in Coconut source)

            if TYPE_CHECKING:  #304 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #304 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #304 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #304 (line in Coconut source)
            if not _coconut_match_check_6:  #310 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #310 (line in Coconut source)
                if TYPE_CHECKING:  #310 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #310 (line in Coconut source)
                    x = _coconut_sentinel  #310 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #310 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #310 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_28, V2):  #310 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_28  #310 (line in Coconut source)
                        if not _coconut_match_kwargs:  #310 (line in Coconut source)
                            _coconut_match_check_6 = True  #310 (line in Coconut source)
                if _coconut_match_check_6:  #310 (line in Coconut source)
                    x = _coconut_match_set_name_x  #310 (line in Coconut source)

                    return PlaneBound(x, x)  #310 (line in Coconut source)

            if not _coconut_match_check_6:  #311 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #311 (line in Coconut source)
                if TYPE_CHECKING:  #311 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #311 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #311 (line in Coconut source)
                    x = _coconut_sentinel  #311 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #311 (line in Coconut source)
                    _coconut_match_temp_29 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #311 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_29  #311 (line in Coconut source)
                    if not _coconut_match_kwargs:  #311 (line in Coconut source)
                        _coconut_match_check_6 = True  #311 (line in Coconut source)
                if _coconut_match_check_6:  #311 (line in Coconut source)
                    x = _coconut_match_set_name_x  #311 (line in Coconut source)
                    if (hasattr)(x, "__planeBounds__"):  #311 (line in Coconut source)

                        return _coconut_tail_call_of(x.__planeBounds__)()  #311 (line in Coconut source)
                    else:  #311 (line in Coconut source)
                        _coconut_match_check_6 = False  #311 (line in Coconut source)

            if not _coconut_match_check_6:  #312 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #312 (line in Coconut source)
                if TYPE_CHECKING:  #312 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #312 (line in Coconut source)
                    _coconut_match_set_name_p = _coconut_sentinel  #312 (line in Coconut source)
                    _coconut_match_set_name_q = _coconut_sentinel  #312 (line in Coconut source)
                    _coconut_match_set_name_r = _coconut_sentinel  #312 (line in Coconut source)
                    p = _coconut_sentinel  #312 (line in Coconut source)
                    q = _coconut_sentinel  #312 (line in Coconut source)
                    r = _coconut_sentinel  #312 (line in Coconut source)
                if _coconut_match_args_len == 1:  #312 (line in Coconut source)
                    _coconut_match_temp_30 = _coconut_match_args[0]  #312 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_30, Bezier):  #312 (line in Coconut source)
                        _coconut_match_temp_31 = _coconut_match_temp_30 if _coconut_type(_coconut_match_temp_30) is Bezier and _coconut.len(_coconut_match_temp_30) == 3 else _coconut_match_data_fields(_coconut_match_temp_30, Bezier, 'Bezier', 3)  #312 (line in Coconut source)
                        if _coconut_match_temp_31 is not None:  #312 (line in Coconut source)
                            _coconut_match_set_name_p = _coconut_match_temp_31[0]  #312 (line in Coconut source)
                            _coconut_match_set_name_q = _coconut_match_temp_31[1]  #312 (line in Coconut source)
                            _coconut_match_set_name_r = _coconut_match_temp_31[2]  #312 (line in Coconut source)
                            if not _coconut_match_kwargs:  #312 (line in Coconut source)
                                _coconut_match_check_6 = True  #312 (line in Coconut source)
                if _coconut_match_check_6:  #312 (line in Coconut source)
                    p = _coconut_match_set_name_p  #312 (line in Coconut source)
                    q = _coconut_match_set_name_q  #312 (line in Coconut source)
                    r = _coconut_match_set_name_r  #312 (line in Coconut source)

                    try:  #312 (line in Coconut source)
                        _coconut_tre_check_0 = planeBounds is _coconut_recursive_func_0  #312 (line in Coconut source)
                    except _coconut.NameError:  #312 (line in Coconut source)
                        _coconut_tre_check_0 = False  #312 (line in Coconut source)
                    if _coconut_tre_check_0:  #312 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(CubicBezier(p, p + (q - p) * (2 / 3), r + (q - r) * (2 / 3), r))  #312 (line in Coconut source)
                        continue  #312 (line in Coconut source)
                    else:  #312 (line in Coconut source)
                        return _coconut_tail_call_of(planeBounds)(CubicBezier(p, p + (q - p) * (2 / 3), r + (q - r) * (2 / 3), r))  #312 (line in Coconut source)


            if not _coconut_match_check_6:  #313 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #313 (line in Coconut source)
                if TYPE_CHECKING:  #313 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #313 (line in Coconut source)
                    _coconut_match_set_name_curve = _coconut_sentinel  #313 (line in Coconut source)
                    _coconut_match_set_name_points = _coconut_sentinel  #313 (line in Coconut source)
                    curve = _coconut_sentinel  #313 (line in Coconut source)
                    points = _coconut_sentinel  #313 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("curve" in _coconut_match_kwargs)):  #313 (line in Coconut source)
                    _coconut_match_temp_32 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("curve")  #313 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_32, CubicBezier):  #313 (line in Coconut source)
                        _coconut_match_set_name_curve = _coconut_match_temp_32  #313 (line in Coconut source)
                        _coconut_match_temp_33 = _coconut_match_data_fields(_coconut_match_temp_32, CubicBezier, 'CubicBezier', 0, star=True)  #313 (line in Coconut source)
                        if _coconut_match_temp_33 is not None:  #313 (line in Coconut source)
                            _coconut_match_set_name_points = _coconut_match_temp_33[0:]  #313 (line in Coconut source)
                            if not _coconut_match_kwargs:  #313 (line in Coconut source)
                                _coconut_match_check_6 = True  #313 (line in Coconut source)
                if _coconut_match_check_6:  #313 (line in Coconut source)
                    curve = _coconut_match_set_name_curve  #313 (line in Coconut source)
                    points = _coconut_match_set_name_points  #313 (line in Coconut source)

                    ends = [points[0], points[-1]]  #314 (line in Coconut source)
                    extremes = [t for i in (0, 1) for t in _extremes(*(tuple(point)[i] for point in points))]  #315 (line in Coconut source)
                    return _coconut_tail_call_of(planeBounds)(ends + [_at(curve, t) for t in extremes])  #316 (line in Coconut source)

            if not _coconut_match_check_6:  #317 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #317 (line in Coconut source)
                if TYPE_CHECKING:  #317 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #317 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #317 (line in Coconut source)
                    x = _coconut_sentinel  #317 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #317 (line in Coconut source)
                    _coconut_match_temp_34 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #317 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_34  #317 (line in Coconut source)
                    if not _coconut_match_kwargs:  #317 (line in Coconut source)
                        _coconut_match_check_6 = True  #317 (line in Coconut source)
                if _coconut_match_check_6:  #317 (line in Coconut source)
                    x = _coconut_match_set_name_x  #317 (line in Coconut source)
                    if (hasattr)(x, "__toPrimitives__") and not (isinstance)(x, Primitive):  #317 (line in Coconut source)

                        return _coconut_tail_call_of(planeBounds)(x.__toPrimitives__())  #317 (line in Coconut source)
                    else:  #317 (line in Coconut source)
                        _coconut_match_check_6 = False  #317 (line in Coconut source)

            if not _coconut_match_check_6:  #318 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #318 (line in Coconut source)
                if TYPE_CHECKING:  #318 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #318 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_sentinel  #318 (line in Coconut source)
                    xs = _coconut_sentinel  #318 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("xs" in _coconut_match_kwargs)):  #318 (line in Coconut source)
                    _coconut_match_temp_35 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("xs")  #318 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_35  #318 (line in Coconut source)
                    if not _coconut_match_kwargs:  #318 (line in Coconut source)
                        _coconut_match_check_6 = True  #318 (line in Coconut source)
                if _coconut_match_check_6:  #318 (line in Coconut source)
                    xs = _coconut_match_set_name_xs  #318 (line in Coconut source)

                    return reduce(lambda one, other: one.__mappend__(other), map(planeBounds, xs), PlaneBound.__mempty__())  #318 (line in Coconut source)



            if _coconut_match_check_6 is False:  #304 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def planeBounds:', _coconut_match_args, _coconut_match_kwargs)  #304 (line in Coconut source)
            return None  #304 (line in Coconut source)

    _coconut_recursive_func_0 = planeBounds  #304 (line in Coconut source)



def _at(curve: CubicBezier, t: float) -> Point:  #321 (line in Coconut source)
    _coconut_match_to_1 = curve  #322 (line in Coconut source)
    _coconut_match_check_7 = False  #322 (line in Coconut source)
    if TYPE_CHECKING:  #322 (line in Coconut source)
        _coconut_match_set_name_p = _coconut_sentinel  #322 (line in Coconut source)
        _coconut_match_set_name_q = _coconut_sentinel  #322 (line in Coconut source)
        _coconut_match_set_name_r = _coconut_sentinel  #322 (line in Coconut source)
        _coconut_match_set_name_s = _coconut_sentinel  #322 (line in Coconut source)
        p = _coconut_sentinel  #322 (line in Coconut source)
        q = _coconut_sentinel  #322 (line in Coconut source)
        r = _coconut_sentinel  #322 (line in Coconut source)
        s = _coconut_sentinel  #322 (line in Coconut source)
    if _coconut.isinstance(_coconut_match_to_1, CubicBezier):  #322 (line in Coconut source)
        _coconut_match_temp_36 = _coconut_match_to_1 if _coconut_type(_coconut_match_to_1) is CubicBezier and _coconut.len(_coconut_match_to_1) == 4 else _coconut_match_data_fields(_coconut_match_to_1, CubicBezier, 'CubicBezier', 4)  #322 (line in Coconut source)
        if _coconut_match_temp_36 is not None:  #322 (line in Coconut source)
            _coconut_match_set_name_p = _coconut_match_temp_36[0]  #322 (line in Coconut source)
            _coconut_match_set_name_q = _coconut_match_temp_36[1]  #322 (line in Coconut source)
            _coconut_match_set_name_r = _coconut_match_temp_36[2]  #322 (line in Coconut source)
            _coconut_match_set_name_s = _coconut_match_temp_36[3]  #322 (line in Coconut source)
            _coconut_match_check_7 = True  #322 (line in Coconut source)
    if _coconut_match_check_7:  #322 (line in Coconut source)
        p = _coconut_match_set_name_p  #322 (line in Coconut source)
        q = _coconut_match_set_name_q  #322 (line in Coconut source)
        r = _coconut_match_set_name_r  #322 (line in Coconut source)
        s = _coconut_match_set_name_s  #322 (line in Coconut source)
    if _coconut_match_check_7 is False:  #322 (line in Coconut source)
        raise _coconut_MatchError('CubicBezier(p, q, r, s) = curve', _coconut_match_to_1)  #322 (line in Coconut source)
    elif TYPE_CHECKING:  #322 (line in Coconut source)
        try: assert _coconut.isinstance(curve, CubicBezier)  #322 (line in Coconut source)
        finally: pass  #322 (line in Coconut source)

    return p * (1 - t)**3 + q * (3 * t * (1 - t)**2) + r * (3 * t**2 * (1 - t)) + s * t**3  #323 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_at)  #321 (line in Coconut source)


def _extremes(p: float, q: float, r: float, s: float) -> T.List[float]:  #326 (line in Coconut source)
    """When a coordinate of a curve turns around."""  #327 (line in Coconut source)
    a, b, c = s - 3 * r + 3 * q - p, 2 * (r - 2 * q + p), q - p  #328 (line in Coconut source)
    under = b**2 - 4 * a * c  #329 (line in Coconut source)
    roots = (  #330 (line in Coconut source)
        [] if under < 0  #331 (line in Coconut source)
        else ([-c / b,] if b else []) if abs(a) < 1e-9  #332 (line in Coconut source)
        else [(-b + sign * under**0.5) / (2 * a) for sign in (-1, 1)])  #333 (line in Coconut source)
    return [t for t in roots if 0 < t < 1]  #335 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_extremes)  #326 (line in Coconut source)


__all__ = [  #338 (line in Coconut source)
    "Point",  #339 (line in Coconut source)
    "Vector",  #340 (line in Coconut source)
    "Primitive",  #341 (line in Coconut source)
    "Line",  #342 (line in Coconut source)
    "Bezier",  #343 (line in Coconut source)
    "CubicBezier",  #344 (line in Coconut source)
    "PathCommand",  #345 (line in Coconut source)
    "PathLineTo",  #346 (line in Coconut source)
    "PathQuadraticBezierCurveTo",  #347 (line in Coconut source)
    "PathCubicBezierCurveTo",  #348 (line in Coconut source)
    "Path",  #349 (line in Coconut source)
    "Cap",  #350 (line in Coconut source)
    "CapStraight",  #351 (line in Coconut source)
    "CapRound",  #352 (line in Coconut source)
    "Join",  #353 (line in Coconut source)
    "JoinRound",  #354 (line in Coconut source)
    "JoinMiter",  #355 (line in Coconut source)
    "FillMethod",  #356 (line in Coconut source)
    "FillWinding",  #357 (line in Coconut source)
    "FillEvenOdd",  #358 (line in Coconut source)
    "Sampler",  #359 (line in Coconut source)
    "SamplerPad",  #360 (line in Coconut source)
    "SamplerRepeat",  #361 (line in Coconut source)
    "SamplerReflect",  #362 (line in Coconut source)
    "DashPattern",  #363 (line in Coconut source)
    "StrokeWidth",  #364 (line in Coconut source)
    "Shape",  #365 (line in Coconut source)
    "toPrimitives",  #366 (line in Coconut source)
    "listToPrims",  #367 (line in Coconut source)
    "toPrim",  #368 (line in Coconut source)
    "pathToPrimitives",  #369 (line in Coconut source)
    "transform",  #370 (line in Coconut source)
    "transformM",  #371 (line in Coconut source)
    "pointsOf",  #372 (line in Coconut source)
    "foldPoints",  #373 (line in Coconut source)
    "firstPointOf",  #374 (line in Coconut source)
    "lastPointOf",  #375 (line in Coconut source)
    "firstTangeantOf",  #376 (line in Coconut source)
    "lastTangeantOf",  #377 (line in Coconut source)
    "lineFromPath",  #378 (line in Coconut source)
    "bezierFromPath",  #379 (line in Coconut source)
    "cubicBezierFromPath",  #380 (line in Coconut source)
    "PlaneBound",  #381 (line in Coconut source)
    "boundWidth",  #382 (line in Coconut source)
    "boundHeight",  #383 (line in Coconut source)
    "boundLowerLeftCorner",  #384 (line in Coconut source)
    "planeBounds"]  #385 (line in Coconut source)
