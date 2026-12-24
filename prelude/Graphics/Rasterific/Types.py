#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x6f7ebd8e

# Compiled with Coconut version 3.4.0-post_dev37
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
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev37', '39', True)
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



if TYPE_CHECKING:  #9 (line in Coconut source)
    import typing as T  #9 (line in Coconut source)
else:  #9 (line in Coconut source)
    try:  #9 (line in Coconut source)
        T = _coconut.typing  #9 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #9 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #9 (line in Coconut source)

from prelude.base.classes import fmap  #11 (line in Coconut source)
from prelude.base.deriving import Bounded  #12 (line in Coconut source)
from prelude.base.deriving import deriving  #12 (line in Coconut source)
from prelude.base.deriving import Enum  #12 (line in Coconut source)
from prelude.base.foldable import traverse  #13 (line in Coconut source)
from prelude.Linear.V2 import V2  #14 (line in Coconut source)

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

@deriving(Enum, Bounded)  #95 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('FillMethod'))  #96 (line in Coconut source)
class _coconut_union_FillMethod(_coconut.union_base):  #96 (line in Coconut source)
    """
    data FillMethod = FillWinding | FillEvenOdd
    -- what's inside of a shape that crosses itself: everything that it goes
    --  around, or what's crossed into an odd number of times
    """  #101 (line in Coconut source)
    __slots__ = ()  #96 (line in Coconut source)
    if TYPE_CHECKING:  #96 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[FillWinding], _coconut.typing.Type[FillEvenOdd]], ...]]'  #96 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_FillMethod]]'  #96 (line in Coconut source)
    else:  #96 (line in Coconut source)
        _coconut_union_variants = ('FillWinding', 'FillEvenOdd')  #96 (line in Coconut source)
class FillWinding(_coconut_union_FillMethod, _coconut.collections.namedtuple("FillWinding", ()), _coconut.union_variant):  #102 (line in Coconut source)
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

class FillEvenOdd(_coconut_union_FillMethod, _coconut.collections.namedtuple("FillEvenOdd", ()), _coconut.union_variant):  #103 (line in Coconut source)
    __slots__ = ()  #103 (line in Coconut source)
    _coconut_is_data = True  #103 (line in Coconut source)
    __match_args__ = ()  #103 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #103 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #103 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #103 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #103 (line in Coconut source)
    def __eq__(self, other):  #103 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #103 (line in Coconut source)
    def __hash__(self):  #103 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #103 (line in Coconut source)
    if not TYPE_CHECKING:  #103 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #103 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #103 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #103 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #103 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #103 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #103 (line in Coconut source)



if TYPE_CHECKING:  #96 (line in Coconut source)
    FillMethod = FillWinding | FillEvenOdd  #96 (line in Coconut source)
else:  #96 (line in Coconut source)
    _coconut_union_FillMethod.__union_variants__ = (FillWinding, FillEvenOdd)  #96 (line in Coconut source)
    _coconut_union_FillMethod.__union__ = _coconut_union_FillMethod  #96 (line in Coconut source)
    FillMethod = _coconut_union_FillMethod  #96 (line in Coconut source)

@deriving(Enum, Bounded)  #106 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('Sampler'))  #107 (line in Coconut source)
class _coconut_union_Sampler(_coconut.union_base):  #107 (line in Coconut source)
    """
    data SamplerRepeat = SamplerPad | SamplerRepeat | SamplerReflect
    -- what's outside of a texture: its edge, the texture again, or its reflection
    """  #111 (line in Coconut source)
    __slots__ = ()  #107 (line in Coconut source)
    if TYPE_CHECKING:  #107 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[SamplerPad], _coconut.typing.Type[SamplerRepeat], _coconut.typing.Type[SamplerReflect]], ...]]'  #107 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Sampler]]'  #107 (line in Coconut source)
    else:  #107 (line in Coconut source)
        _coconut_union_variants = ('SamplerPad', 'SamplerRepeat', 'SamplerReflect')  #107 (line in Coconut source)
class SamplerPad(_coconut_union_Sampler, _coconut.collections.namedtuple("SamplerPad", ()), _coconut.union_variant):  #112 (line in Coconut source)
    __slots__ = ()  #112 (line in Coconut source)
    _coconut_is_data = True  #112 (line in Coconut source)
    __match_args__ = ()  #112 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #112 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #112 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #112 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #112 (line in Coconut source)
    def __eq__(self, other):  #112 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #112 (line in Coconut source)
    def __hash__(self):  #112 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #112 (line in Coconut source)
    if not TYPE_CHECKING:  #112 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #112 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #112 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #112 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #112 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #112 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #112 (line in Coconut source)

class SamplerRepeat(_coconut_union_Sampler, _coconut.collections.namedtuple("SamplerRepeat", ()), _coconut.union_variant):  #113 (line in Coconut source)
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

class SamplerReflect(_coconut_union_Sampler, _coconut.collections.namedtuple("SamplerReflect", ()), _coconut.union_variant):  #114 (line in Coconut source)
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



#: type DashPattern = [Float]
#: -- the lengths of dashes and the gaps between them, by turns
if TYPE_CHECKING:  #107 (line in Coconut source)
    Sampler = SamplerPad | SamplerRepeat | SamplerReflect  #107 (line in Coconut source)
else:  #107 (line in Coconut source)
    _coconut_union_Sampler.__union_variants__ = (SamplerPad, SamplerRepeat, SamplerReflect)  #107 (line in Coconut source)
    _coconut_union_Sampler.__union__ = _coconut_union_Sampler  #107 (line in Coconut source)
    Sampler = _coconut_union_Sampler  #107 (line in Coconut source)

if TYPE_CHECKING:  #119 (line in Coconut source)
    DashPattern = _coconut.TypeAliasType("DashPattern", '_coconut.typing.Sequence[float]')  # type: _coconut.typing.TypeAlias  #119 (line in Coconut source)
else:  #119 (line in Coconut source)
    DashPattern = _coconut_type_alias('DashPattern', '_coconut.typing.Sequence[float]', _coconut.globals())  #119 (line in Coconut source)

#: type StrokeWidth = Float
if TYPE_CHECKING:  #121 (line in Coconut source)
    StrokeWidth = _coconut.TypeAliasType("StrokeWidth", 'float')  # type: _coconut.typing.TypeAlias  #121 (line in Coconut source)
else:  #121 (line in Coconut source)
    StrokeWidth = _coconut_type_alias('StrokeWidth', 'float', _coconut.globals())  #121 (line in Coconut source)


# (anything that toPrimitives takes)
if TYPE_CHECKING:  #124 (line in Coconut source)
    Shape = _coconut.TypeAliasType("Shape", 'T.Any')  # type: _coconut.typing.TypeAlias  #124 (line in Coconut source)
else:  #124 (line in Coconut source)
    Shape = _coconut_type_alias('Shape', 'T.Any', _coconut.globals())  #124 (line in Coconut source)



if TYPE_CHECKING:  #127 (line in Coconut source)
    @_coconut_tco  #127 (line in Coconut source)
    def toPrimitives(shape: Shape) -> T.List[Primitive]:  #127 (line in Coconut source)
        """
    toPrimitives :: Geometry a => a -> [Primitive]
    """  #127 (line in Coconut source)

        if (hasattr)(shape, "__toPrimitives__"):  #132 (line in Coconut source)
            return shape.__toPrimitives__()  #132 (line in Coconut source)
        shapes = _coconut_sentinel  #133 (line in Coconut source)
        return [prim for shape in shapes for prim in toPrimitives(shape)]  #133 (line in Coconut source)


#: listToPrims :: (Geometry a, Foldable f) => f a -> [Primitive]
else:  #127 (line in Coconut source)
    @_coconut_tco  #127 (line in Coconut source)
    @_coconut_match_params('0 shape', {"shape": 'Shape', "return": 'T.List[Primitive]'})  #130 (line in Coconut source)
    def toPrimitives(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #127 (line in Coconut source)
        """
    toPrimitives :: Geometry a => a -> [Primitive]
    """  #127 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #127 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #127 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #127 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #127 (line in Coconut source)
        if not _coconut_match_check_0:  #132 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #132 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("shape" in _coconut_match_kwargs)):  #132 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("shape")  #132 (line in Coconut source)
                _coconut_match_set_name_shape = _coconut_match_temp_0  #132 (line in Coconut source)
                if not _coconut_match_kwargs:  #132 (line in Coconut source)
                    _coconut_match_check_0 = True  #132 (line in Coconut source)
            if _coconut_match_check_0:  #132 (line in Coconut source)
                shape = _coconut_match_set_name_shape  #132 (line in Coconut source)
                if (hasattr)(shape, "__toPrimitives__"):  #132 (line in Coconut source)

                    return _coconut_tail_call_of(shape.__toPrimitives__)()  #132 (line in Coconut source)
                else:  #132 (line in Coconut source)
                    _coconut_match_check_0 = False  #132 (line in Coconut source)

        if not _coconut_match_check_0:  #133 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #133 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("shapes" in _coconut_match_kwargs)):  #133 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("shapes")  #133 (line in Coconut source)
                _coconut_match_set_name_shapes = _coconut_match_temp_1  #133 (line in Coconut source)
                if not _coconut_match_kwargs:  #133 (line in Coconut source)
                    _coconut_match_check_0 = True  #133 (line in Coconut source)
            if _coconut_match_check_0:  #133 (line in Coconut source)
                shapes = _coconut_match_set_name_shapes  #133 (line in Coconut source)

                return [prim for shape in shapes for prim in toPrimitives(shape)]  #133 (line in Coconut source)




        if _coconut_match_check_0 is False:  #127 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def toPrimitives:', _coconut_match_args, _coconut_match_kwargs)  #127 (line in Coconut source)




listToPrims = toPrimitives  #137 (line in Coconut source)


def toPrim(prim: Primitive) -> Primitive:  #140 (line in Coconut source)
    """
    toPrim :: Primitivable a => a -> Primitive
    """  #143 (line in Coconut source)
    return prim  #144 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toPrim)  #140 (line in Coconut source)


def pathToPrimitives(path: Path) -> T.List[Primitive]:  #147 (line in Coconut source)
    """
    pathToPrimitives :: Path -> [Primitive]
    """  #150 (line in Coconut source)
    places = [path.pathOriginPoint, *(command.to for command in path.pathCommand)]  #151 (line in Coconut source)
    drawn = [_from(place, command) for place, command in zip(places, path.pathCommand)]  #152 (line in Coconut source)
    return [*drawn, Line(places[-1], places[0])] if path.pathClose and places[-1] != places[0] else drawn  #153 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pathToPrimitives)  #147 (line in Coconut source)


if TYPE_CHECKING:  #156 (line in Coconut source)
    def _from(place: Point, command: PathCommand) -> Primitive:  #156 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #156 (line in Coconut source)
            if _coconut.isinstance(command, PathLineTo) or _coconut.isinstance(command, PathQuadraticBezierCurveTo) or _coconut.isinstance(command, PathCubicBezierCurveTo):  #156 (line in Coconut source)
                pass  #156 (line in Coconut source)
            else:  #156 (line in Coconut source)
                _coconut.match_must_be_total(command)  #156 (line in Coconut source)
        if _coconut.isinstance(command, PathLineTo):  #158 (line in Coconut source)
            _coconut_case_to_0 = command.to  #158 (line in Coconut source)
            return Line(place, _coconut_case_to_0)  #158 (line in Coconut source)
        if _coconut.isinstance(command, PathQuadraticBezierCurveTo):  #159 (line in Coconut source)
            control = command.control  #159 (line in Coconut source)
            _coconut_case_to_1 = command.to  #159 (line in Coconut source)
            return Bezier(place, control, _coconut_case_to_1)  #159 (line in Coconut source)
        if _coconut.isinstance(command, PathCubicBezierCurveTo):  #160 (line in Coconut source)
            control1 = command.control1  #160 (line in Coconut source)
            control2 = command.control2  #160 (line in Coconut source)
            _coconut_case_to_2 = command.to  #160 (line in Coconut source)
            return CubicBezier(place, control1, control2, _coconut_case_to_2)  #160 (line in Coconut source)


# Points:


        raise _coconut.NotImplementedError  #156 (line in Coconut source)
else:  #156 (line in Coconut source)
    @_coconut_match_params('2 place, command', {"place": 'Point', "command": 'PathCommand', "return": 'Primitive'})  #156 (line in Coconut source)
    def _from(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #156 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #156 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #156 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #156 (line in Coconut source)
        if not _coconut_match_check_1:  #158 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("place" not in _coconut_match_kwargs):  #158 (line in Coconut source)
                _coconut_match_set_name_place = _coconut_match_args[0]  #158 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[1]  #158 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, PathLineTo):  #158 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_temp_2 if _coconut_type(_coconut_match_temp_2) is PathLineTo and _coconut.len(_coconut_match_temp_2) == 1 else _coconut_match_data_fields(_coconut_match_temp_2, PathLineTo, 'PathLineTo', 1)  #158 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #158 (line in Coconut source)
                        _coconut_match_set_name_to = _coconut_match_temp_3[0]  #158 (line in Coconut source)
                        if not _coconut_match_kwargs:  #158 (line in Coconut source)
                            _coconut_match_check_1 = True  #158 (line in Coconut source)
            if _coconut_match_check_1:  #158 (line in Coconut source)
                place = _coconut_match_set_name_place  #158 (line in Coconut source)
                to = _coconut_match_set_name_to  #158 (line in Coconut source)

                return Line(place, to)  #158 (line in Coconut source)

        if not _coconut_match_check_1:  #159 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("place" not in _coconut_match_kwargs):  #159 (line in Coconut source)
                _coconut_match_set_name_place = _coconut_match_args[0]  #159 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1]  #159 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, PathQuadraticBezierCurveTo):  #159 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_temp_4 if _coconut_type(_coconut_match_temp_4) is PathQuadraticBezierCurveTo and _coconut.len(_coconut_match_temp_4) == 2 else _coconut_match_data_fields(_coconut_match_temp_4, PathQuadraticBezierCurveTo, 'PathQuadraticBezierCurveTo', 2)  #159 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #159 (line in Coconut source)
                        _coconut_match_set_name_control = _coconut_match_temp_5[0]  #159 (line in Coconut source)
                        _coconut_match_set_name_to = _coconut_match_temp_5[1]  #159 (line in Coconut source)
                        if not _coconut_match_kwargs:  #159 (line in Coconut source)
                            _coconut_match_check_1 = True  #159 (line in Coconut source)
            if _coconut_match_check_1:  #159 (line in Coconut source)
                place = _coconut_match_set_name_place  #159 (line in Coconut source)
                control = _coconut_match_set_name_control  #159 (line in Coconut source)
                to = _coconut_match_set_name_to  #159 (line in Coconut source)

                return Bezier(place, control, to)  #159 (line in Coconut source)

        if not _coconut_match_check_1:  #160 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("place" not in _coconut_match_kwargs):  #160 (line in Coconut source)
                _coconut_match_set_name_place = _coconut_match_args[0]  #160 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[1]  #160 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, PathCubicBezierCurveTo):  #160 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_temp_6 if _coconut_type(_coconut_match_temp_6) is PathCubicBezierCurveTo and _coconut.len(_coconut_match_temp_6) == 3 else _coconut_match_data_fields(_coconut_match_temp_6, PathCubicBezierCurveTo, 'PathCubicBezierCurveTo', 3)  #160 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #160 (line in Coconut source)
                        _coconut_match_set_name_control1 = _coconut_match_temp_7[0]  #160 (line in Coconut source)
                        _coconut_match_set_name_control2 = _coconut_match_temp_7[1]  #160 (line in Coconut source)
                        _coconut_match_set_name_to = _coconut_match_temp_7[2]  #160 (line in Coconut source)
                        if not _coconut_match_kwargs:  #160 (line in Coconut source)
                            _coconut_match_check_1 = True  #160 (line in Coconut source)
            if _coconut_match_check_1:  #160 (line in Coconut source)
                place = _coconut_match_set_name_place  #160 (line in Coconut source)
                control1 = _coconut_match_set_name_control1  #160 (line in Coconut source)
                control2 = _coconut_match_set_name_control2  #160 (line in Coconut source)
                to = _coconut_match_set_name_to  #160 (line in Coconut source)

                return CubicBezier(place, control1, control2, to)  #160 (line in Coconut source)






        if _coconut_match_check_1 is False:  #156 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _from:', _coconut_match_args, _coconut_match_kwargs)  #156 (line in Coconut source)




if TYPE_CHECKING:  #166 (line in Coconut source)
    _coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #166 (line in Coconut source)
    @_coconut_tco  #166 (line in Coconut source)
    def transform(func: _coconut.typing.Callable[[Point], Point], x: _coconut_typevar_A_0) -> _coconut_typevar_A_0:  #166 (line in Coconut source)
        """
    transform :: Transformable a => (Point -> Point) -> a -> a
    -- applies a function to every point of a shape, or of a list of them
    """  #166 (line in Coconut source)

        _coconut_case_instance_0 = _coconut.instance_of(V2, _coconut.typing.cast(V2, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #172 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_0):  #172 (line in Coconut source)
            _coconut_case_x_0 = x  #172 (line in Coconut source)
            return func(_coconut_case_x_0)  #172 (line in Coconut source)
        if (hasattr)(x, "__withPoints__"):  # type: ignore  #173 (line in Coconut source)
            return x.__withPoints__([func(point) for point in x.__points__()])  # type: ignore  #173 (line in Coconut source)
        xs = _coconut_sentinel  # type: ignore  #174 (line in Coconut source)
        return [transform(func, x) for x in xs]  # type: ignore  #174 (line in Coconut source)


else:  #166 (line in Coconut source)
    @_coconut_tco  #166 (line in Coconut source)
    @_coconut_match_params('0 func, x', {"func": '_coconut.typing.Callable[[Point], Point]'})  #170 (line in Coconut source)
    def transform(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #166 (line in Coconut source)
        """
    transform :: Transformable a => (Point -> Point) -> a -> a
    -- applies a function to every point of a shape, or of a list of them
    """  #166 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #166 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #166 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #166 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #166 (line in Coconut source)
        if not _coconut_match_check_2:  #172 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #172 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #172 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #172 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #172 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_8  #172 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_9, V2):  #172 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_9  #172 (line in Coconut source)
                    if not _coconut_match_kwargs:  #172 (line in Coconut source)
                        _coconut_match_check_2 = True  #172 (line in Coconut source)
            if _coconut_match_check_2:  #172 (line in Coconut source)
                func = _coconut_match_set_name_func  #172 (line in Coconut source)
                x = _coconut_match_set_name_x  #172 (line in Coconut source)

                return _coconut_tail_call_of(func)(x)  #172 (line in Coconut source)

        if not _coconut_match_check_2:  # type: ignore  #173 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  # type: ignore  #173 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  # type: ignore  #173 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  # type: ignore  #173 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  # type: ignore  #173 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_10  # type: ignore  #173 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_11  # type: ignore  #173 (line in Coconut source)
                if not _coconut_match_kwargs:  # type: ignore  #173 (line in Coconut source)
                    _coconut_match_check_2 = True  # type: ignore  #173 (line in Coconut source)
            if _coconut_match_check_2:  # type: ignore  #173 (line in Coconut source)
                func = _coconut_match_set_name_func  # type: ignore  #173 (line in Coconut source)
                x = _coconut_match_set_name_x  # type: ignore  #173 (line in Coconut source)
                if (hasattr)(x, "__withPoints__"):  # type: ignore  #173 (line in Coconut source)

                    return _coconut_tail_call_of(x.__withPoints__)([func(point) for point in x.__points__()])  # type: ignore  #173 (line in Coconut source)
                else:  # type: ignore  #173 (line in Coconut source)
                    _coconut_match_check_2 = False  # type: ignore  #173 (line in Coconut source)

        if not _coconut_match_check_2:  # type: ignore  #174 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  # type: ignore  #174 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("xs" in _coconut_match_kwargs)):  # type: ignore  #174 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  # type: ignore  #174 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("xs")  # type: ignore  #174 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_12  # type: ignore  #174 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_match_temp_13  # type: ignore  #174 (line in Coconut source)
                if not _coconut_match_kwargs:  # type: ignore  #174 (line in Coconut source)
                    _coconut_match_check_2 = True  # type: ignore  #174 (line in Coconut source)
            if _coconut_match_check_2:  # type: ignore  #174 (line in Coconut source)
                func = _coconut_match_set_name_func  # type: ignore  #174 (line in Coconut source)
                xs = _coconut_match_set_name_xs  # type: ignore  #174 (line in Coconut source)

                return [transform(func, x) for x in xs]  # type: ignore  #174 (line in Coconut source)



        if _coconut_match_check_2 is False:  #166 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def transform[A]:', _coconut_match_args, _coconut_match_kwargs)  #166 (line in Coconut source)




if TYPE_CHECKING:  #177 (line in Coconut source)
    @_coconut_tco  #177 (line in Coconut source)
    def transformM(func: _coconut.typing.Callable[[Point], T.Any], x: T.Any) -> T.Any:  #177 (line in Coconut source)
        """
    transformM :: (Transformable a, Monad m) => (Point -> m Point) -> a -> m a
    """  #177 (line in Coconut source)

        _coconut_case_instance_1 = _coconut.instance_of(V2, _coconut.typing.cast(V2, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #182 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_1):  #182 (line in Coconut source)
            _coconut_case_x_1 = x  #182 (line in Coconut source)
            return func(_coconut_case_x_1)  #182 (line in Coconut source)
        _coconut_case_x_2 = x  #183 (line in Coconut source)
        if (hasattr)(_coconut_case_x_2, "__withPoints__"):  #183 (line in Coconut source)
            return fmap(_coconut_case_x_2.__withPoints__, traverse(func, _coconut_case_x_2.__points__()))  #183 (line in Coconut source)
        xs = _coconut_sentinel  #184 (line in Coconut source)
        return traverse(lambda x: transformM(func, x), list(xs))  #184 (line in Coconut source)


else:  #177 (line in Coconut source)
    @_coconut_tco  #177 (line in Coconut source)
    @_coconut_match_params('0 func, x', {"func": '_coconut.typing.Callable[[Point], T.Any]', "x": 'T.Any', "return": 'T.Any'})  #180 (line in Coconut source)
    def transformM(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #177 (line in Coconut source)
        """
    transformM :: (Transformable a, Monad m) => (Point -> m Point) -> a -> m a
    """  #177 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #177 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #177 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #177 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #177 (line in Coconut source)
        if not _coconut_match_check_3:  #182 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #182 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #182 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #182 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #182 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_14  #182 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_15, V2):  #182 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_15  #182 (line in Coconut source)
                    if not _coconut_match_kwargs:  #182 (line in Coconut source)
                        _coconut_match_check_3 = True  #182 (line in Coconut source)
            if _coconut_match_check_3:  #182 (line in Coconut source)
                func = _coconut_match_set_name_func  #182 (line in Coconut source)
                x = _coconut_match_set_name_x  #182 (line in Coconut source)

                return _coconut_tail_call_of(func)(x)  #182 (line in Coconut source)

        if not _coconut_match_check_3:  #183 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #183 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #183 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #183 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #183 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_16  #183 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_17  #183 (line in Coconut source)
                if not _coconut_match_kwargs:  #183 (line in Coconut source)
                    _coconut_match_check_3 = True  #183 (line in Coconut source)
            if _coconut_match_check_3:  #183 (line in Coconut source)
                func = _coconut_match_set_name_func  #183 (line in Coconut source)
                x = _coconut_match_set_name_x  #183 (line in Coconut source)
                if (hasattr)(x, "__withPoints__"):  #183 (line in Coconut source)

                    return _coconut_tail_call_of(fmap)(x.__withPoints__, traverse(func, x.__points__()))  #183 (line in Coconut source)
                else:  #183 (line in Coconut source)
                    _coconut_match_check_3 = False  #183 (line in Coconut source)

        if not _coconut_match_check_3:  #184 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #184 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("xs" in _coconut_match_kwargs)):  #184 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #184 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("xs")  #184 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_18  #184 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_match_temp_19  #184 (line in Coconut source)
                if not _coconut_match_kwargs:  #184 (line in Coconut source)
                    _coconut_match_check_3 = True  #184 (line in Coconut source)
            if _coconut_match_check_3:  #184 (line in Coconut source)
                func = _coconut_match_set_name_func  #184 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #184 (line in Coconut source)

                return _coconut_tail_call_of(traverse)(lambda x: transformM(func, x), list(xs))  #184 (line in Coconut source)



        if _coconut_match_check_3 is False:  #177 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def transformM:', _coconut_match_args, _coconut_match_kwargs)  #177 (line in Coconut source)




if TYPE_CHECKING:  #187 (line in Coconut source)
    @_coconut_tco  #187 (line in Coconut source)
    def pointsOf(x: T.Any) -> T.List[Point]:  #187 (line in Coconut source)
        """
    -- all of the points of a shape, or of a list of them
    """  #187 (line in Coconut source)

        _coconut_case_instance_2 = _coconut.instance_of(V2, _coconut.typing.cast(V2, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #192 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_2):  #192 (line in Coconut source)
            _coconut_case_x_3 = x  #192 (line in Coconut source)
            return [_coconut_case_x_3,]  #192 (line in Coconut source)
        _coconut_case_x_4 = x  #193 (line in Coconut source)
        if (hasattr)(_coconut_case_x_4, "__points__"):  #193 (line in Coconut source)
            return _coconut_case_x_4.__points__()  #193 (line in Coconut source)
        xs = _coconut_sentinel  #194 (line in Coconut source)
        return [point for x in xs for point in pointsOf(x)]  #194 (line in Coconut source)


else:  #187 (line in Coconut source)
    @_coconut_tco  #187 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": 'T.List[Point]'})  #190 (line in Coconut source)
    def pointsOf(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #187 (line in Coconut source)
        """
    -- all of the points of a shape, or of a list of them
    """  #187 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #187 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #187 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #187 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #187 (line in Coconut source)
        if not _coconut_match_check_4:  #192 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #192 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #192 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #192 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_20, V2):  #192 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_20  #192 (line in Coconut source)
                    if not _coconut_match_kwargs:  #192 (line in Coconut source)
                        _coconut_match_check_4 = True  #192 (line in Coconut source)
            if _coconut_match_check_4:  #192 (line in Coconut source)
                x = _coconut_match_set_name_x  #192 (line in Coconut source)

                return [x,]  #192 (line in Coconut source)

        if not _coconut_match_check_4:  #193 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #193 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #193 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #193 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_21  #193 (line in Coconut source)
                if not _coconut_match_kwargs:  #193 (line in Coconut source)
                    _coconut_match_check_4 = True  #193 (line in Coconut source)
            if _coconut_match_check_4:  #193 (line in Coconut source)
                x = _coconut_match_set_name_x  #193 (line in Coconut source)
                if (hasattr)(x, "__points__"):  #193 (line in Coconut source)

                    return _coconut_tail_call_of(x.__points__)()  #193 (line in Coconut source)
                else:  #193 (line in Coconut source)
                    _coconut_match_check_4 = False  #193 (line in Coconut source)

        if not _coconut_match_check_4:  #194 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #194 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("xs" in _coconut_match_kwargs)):  #194 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("xs")  #194 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_match_temp_22  #194 (line in Coconut source)
                if not _coconut_match_kwargs:  #194 (line in Coconut source)
                    _coconut_match_check_4 = True  #194 (line in Coconut source)
            if _coconut_match_check_4:  #194 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #194 (line in Coconut source)

                return [point for x in xs for point in pointsOf(x)]  #194 (line in Coconut source)



        if _coconut_match_check_4 is False:  #187 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def pointsOf:', _coconut_match_args, _coconut_match_kwargs)  #187 (line in Coconut source)




_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #197 (line in Coconut source)

def foldPoints(func: _coconut.typing.Callable[[_coconut_typevar_B_0, Point], _coconut_typevar_B_0], start: _coconut_typevar_B_0, x: T.Any) -> _coconut_typevar_B_0:  #197 (line in Coconut source)
    """
    foldPoints :: PointFoldable a => (b -> Point -> b) -> b -> a -> b
    """  #200 (line in Coconut source)
    return reduce(func, pointsOf(x), start)  #201 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldPoints)  #197 (line in Coconut source)


def firstPointOf(prim: Primitive) -> Point:  #204 (line in Coconut source)
    """
    firstPointOf :: Primitive -> Point
    """  #207 (line in Coconut source)
    return tuple(prim)[0]  #208 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(firstPointOf)  #204 (line in Coconut source)


def lastPointOf(prim: Primitive) -> Point:  #211 (line in Coconut source)
    """
    lastPointOf :: Primitive -> Point
    """  #214 (line in Coconut source)
    return tuple(prim)[-1]  #215 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lastPointOf)  #211 (line in Coconut source)


def firstTangeantOf(prim: Primitive) -> Vector:  #218 (line in Coconut source)
    """
    firstTangeantOf :: Primitive -> Vector
    -- the direction that it starts in
    """  #222 (line in Coconut source)
    points = tuple(prim)  #223 (line in Coconut source)
    first = points[1] - points[0]  #224 (line in Coconut source)
    return first if len(points) == 2 or first.x**2 + first.y**2 > 1e-6 else points[2] - points[1]  #225 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(firstTangeantOf)  #218 (line in Coconut source)


def lastTangeantOf(prim: Primitive) -> Vector:  #228 (line in Coconut source)
    """
    lastTangeantOf :: Primitive -> Vector
    """  #231 (line in Coconut source)
    points = tuple(prim)  #232 (line in Coconut source)
    return points[-1] - points[-2]  #233 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lastTangeantOf)  #228 (line in Coconut source)


def lineFromPath(points: _coconut.typing.Sequence[Point]) -> T.List[Primitive]:  #236 (line in Coconut source)
    """
    lineFromPath :: [Point] -> [Line]
    -- the lines between points
    """  #240 (line in Coconut source)
    return [Line(p, q) for p, q in zip(points, points[1:])]  #241 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lineFromPath)  #236 (line in Coconut source)


def bezierFromPath(points: _coconut.typing.Sequence[Point]) -> T.List[Primitive]:  #244 (line in Coconut source)
    """
    bezierFromPath :: [Point] -> [Bezier]
    -- curves through every second point
    """  #248 (line in Coconut source)
    return [Bezier(*points[i:i + 3]) for i in range(0, len(points) - 2, 2)]  #249 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bezierFromPath)  #244 (line in Coconut source)


def cubicBezierFromPath(points: _coconut.typing.Sequence[Point]) -> T.List[Primitive]:  #252 (line in Coconut source)
    """
    cubicBezierFromPath :: [Point] -> [CubicBezier]
    -- curves through every third point
    """  #256 (line in Coconut source)
    return [CubicBezier(*points[i:i + 4]) for i in range(0, len(points) - 3, 3)]  #257 (line in Coconut source)


# Bounds:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cubicBezierFromPath)  #252 (line in Coconut source)


class PlaneBound(_coconut.typing.NamedTuple("PlaneBound", [("planeMinBound", 'Point'), ("planeMaxBound", 'Point')])):  #263 (line in Coconut source)
    """
    data PlaneBound = PlaneBound {_planeMinBound, _planeMaxBound :: !Point}
    -- the smallest rectangle around something. A Monoid
    """  #267 (line in Coconut source)

    __slots__ = ()  #263 (line in Coconut source)
    _coconut_is_data = True  #263 (line in Coconut source)
    __match_args__ = ('planeMinBound', 'planeMaxBound')  #263 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #263 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #263 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #263 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #263 (line in Coconut source)
    def __eq__(self, other):  #263 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #263 (line in Coconut source)
    def __hash__(self):  #263 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #263 (line in Coconut source)
    if not TYPE_CHECKING:  #263 (line in Coconut source)
        planeMinBound: Point  #263 (line in Coconut source)
        planeMaxBound: Point  #263 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #263 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #263 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #263 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #263 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #263 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (planeMinBound, planeMaxBound,) = _coconut.data_field_getters(2)  #263 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #263 (line in Coconut source)

    def __mappend__(self, other: PlaneBound) -> PlaneBound:  #269 (line in Coconut source)
        _coconut_match_to_0 = self, other  #270 (line in Coconut source)
        _coconut_match_check_5 = False  #270 (line in Coconut source)
        if TYPE_CHECKING:  #270 (line in Coconut source)
            _coconut_match_set_name_low1 = _coconut_sentinel  #270 (line in Coconut source)
            _coconut_match_set_name_high1 = _coconut_sentinel  #270 (line in Coconut source)
            _coconut_match_set_name_low2 = _coconut_sentinel  #270 (line in Coconut source)
            _coconut_match_set_name_high2 = _coconut_sentinel  #270 (line in Coconut source)
            low1 = _coconut_sentinel  #270 (line in Coconut source)
            high1 = _coconut_sentinel  #270 (line in Coconut source)
            low2 = _coconut_sentinel  #270 (line in Coconut source)
            high2 = _coconut_sentinel  #270 (line in Coconut source)
        if (not TYPE_CHECKING and (_coconut.isinstance(_coconut_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_to_0, _coconut.list)) or _coconut.isinstance(_coconut_match_to_0, _coconut.abc.Iterable)):  #270 (line in Coconut source)
            _coconut_match_temp_23 = _coconut.tuple(_coconut_match_to_0)  #270 (line in Coconut source)
            if _coconut.len(_coconut_match_temp_23) == 2:  #270 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_temp_23[0]  #270 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_temp_23[1]  #270 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_24, PlaneBound)) and (_coconut.isinstance(_coconut_match_temp_25, PlaneBound)):  #270 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_fields(_coconut_match_temp_24, PlaneBound, 'PlaneBound', 2)  # type: _coconut_matched_fields  #270 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_fields(_coconut_match_temp_25, PlaneBound, 'PlaneBound', 2)  # type: _coconut_matched_fields  #270 (line in Coconut source)
                    if (_coconut_match_temp_26 is not None) and (_coconut_match_temp_27 is not None):  #270 (line in Coconut source)
                        _coconut_match_set_name_low1 = _coconut_match_temp_26[0]  #270 (line in Coconut source)
                        _coconut_match_set_name_high1 = _coconut_match_temp_26[1]  #270 (line in Coconut source)
                        _coconut_match_set_name_low2 = _coconut_match_temp_27[0]  #270 (line in Coconut source)
                        _coconut_match_set_name_high2 = _coconut_match_temp_27[1]  #270 (line in Coconut source)
                        _coconut_match_check_5 = True  #270 (line in Coconut source)
        if _coconut_match_check_5:  #270 (line in Coconut source)
            low1 = _coconut_match_set_name_low1  #270 (line in Coconut source)
            high1 = _coconut_match_set_name_high1  #270 (line in Coconut source)
            low2 = _coconut_match_set_name_low2  #270 (line in Coconut source)
            high2 = _coconut_match_set_name_high2  #270 (line in Coconut source)
        if _coconut_match_check_5 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_to_0, _coconut.list)) and (not _coconut.isinstance(_coconut_match_to_0, _coconut.abc.Sequence) or _coconut.isinstance(_coconut_match_to_0, _coconut.str_like_types))):  #270 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'PlaneBound(low1, high1), PlaneBound(low2, high2) = self, other\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #270 (line in Coconut source)
        if _coconut_match_check_5 is False:  #270 (line in Coconut source)
            raise _coconut_MatchError('PlaneBound(low1, high1), PlaneBound(low2, high2) = self, other', _coconut_match_to_0)  #270 (line in Coconut source)

        return PlaneBound(  #271 (line in Coconut source)
            V2(min(low1.x, low2.x), min(low1.y, low2.y)),  #272 (line in Coconut source)
            V2(max(high1.x, high2.x), max(high1.y, high2.y)))  #273 (line in Coconut source)


    @classmethod  #276 (line in Coconut source)
    def __mempty__(cls) -> PlaneBound:  #277 (line in Coconut source)
        return PlaneBound(V2(float("inf"), float("inf")), V2(float("-inf"), float("-inf")))  #277 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('planeMinBound', 'planeMaxBound'))  #277 (line in Coconut source)

def boundWidth(bound: PlaneBound) -> float:  #280 (line in Coconut source)
    """
    boundWidth :: PlaneBound -> Float
    """  #283 (line in Coconut source)
    return bound.planeMaxBound.x - bound.planeMinBound.x  #284 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(boundWidth)  #280 (line in Coconut source)


def boundHeight(bound: PlaneBound) -> float:  #287 (line in Coconut source)
    """
    boundHeight :: PlaneBound -> Float
    """  #290 (line in Coconut source)
    return bound.planeMaxBound.y - bound.planeMinBound.y  #291 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(boundHeight)  #287 (line in Coconut source)


@_coconut_tco  #294 (line in Coconut source)
def boundLowerLeftCorner(bound: PlaneBound) -> Point:  #294 (line in Coconut source)
    """
    boundLowerLeftCorner :: PlaneBound -> Point
    """  #297 (line in Coconut source)
    return _coconut_tail_call_of(V2)(bound.planeMinBound.x, bound.planeMaxBound.y)  #298 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(boundLowerLeftCorner)  #294 (line in Coconut source)


if TYPE_CHECKING:  #301 (line in Coconut source)
    @_coconut_tco  #301 (line in Coconut source)
    def planeBounds(x: T.Any) -> PlaneBound:  #301 (line in Coconut source)
        """
    planeBounds :: PlaneBoundable a => a -> PlaneBound
    -- of a point, a primitive, or anything that has a list of those
    """  #301 (line in Coconut source)

        _coconut_case_instance_3 = _coconut.instance_of(V2, _coconut.typing.cast(V2, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #307 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_3):  #307 (line in Coconut source)
            _coconut_case_x_5 = x  #307 (line in Coconut source)
            return PlaneBound(_coconut_case_x_5, _coconut_case_x_5)  #307 (line in Coconut source)
        _coconut_case_x_6 = x  #308 (line in Coconut source)
        if (hasattr)(_coconut_case_x_6, "__planeBounds__"):  #308 (line in Coconut source)
            return _coconut_case_x_6.__planeBounds__()  #308 (line in Coconut source)
        if _coconut.isinstance(x, Bezier):  #309 (line in Coconut source)
            p = x.bezierX0  #309 (line in Coconut source)
            q = x.bezierX1  #309 (line in Coconut source)
            r = x.bezierX2  #309 (line in Coconut source)
            return planeBounds(CubicBezier(p, p + (q - p) * (2 / 3), r + (q - r) * (2 / 3), r))  #309 (line in Coconut source)
        _coconut_case_item_0 = x  #310 (line in Coconut source)
        if _coconut.bool():  #310 (line in Coconut source)
            curve = points = _coconut_sentinel  #310 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, CubicBezier)  #310 (line in Coconut source)
            ends = [points[0], points[-1]]  #311 (line in Coconut source)
            extremes = [t for i in (0, 1) for t in _extremes(*(tuple(point)[i] for point in points))]  #312 (line in Coconut source)
            return planeBounds(ends + [_at(curve, t) for t in extremes])  #313 (line in Coconut source)
        _coconut_case_x_7 = _coconut_sentinel  #314 (line in Coconut source)
        if (hasattr)(_coconut_case_x_7, "__toPrimitives__") and not (isinstance)(_coconut_case_x_7, Primitive):  #314 (line in Coconut source)
            return planeBounds(_coconut_case_x_7.__toPrimitives__())  #314 (line in Coconut source)
        xs = _coconut_sentinel  #315 (line in Coconut source)
        return reduce(lambda one, other: one.__mappend__(other), map(planeBounds, xs), PlaneBound.__mempty__())  #315 (line in Coconut source)


else:  #301 (line in Coconut source)
    @_coconut_tco  #301 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": 'PlaneBound'})  #305 (line in Coconut source)
    def planeBounds(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #301 (line in Coconut source)
        """
    planeBounds :: PlaneBoundable a => a -> PlaneBound
    -- of a point, a primitive, or anything that has a list of those
    """  #301 (line in Coconut source)
        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #301 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #301 (line in Coconut source)
        while True:  #301 (line in Coconut source)

            _coconut_match_check_6 = False  # type: _coconut.bool  #301 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #301 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #301 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #301 (line in Coconut source)
            if not _coconut_match_check_6:  #307 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #307 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #307 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #307 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_28, V2):  #307 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_28  #307 (line in Coconut source)
                        if not _coconut_match_kwargs:  #307 (line in Coconut source)
                            _coconut_match_check_6 = True  #307 (line in Coconut source)
                if _coconut_match_check_6:  #307 (line in Coconut source)
                    x = _coconut_match_set_name_x  #307 (line in Coconut source)

                    return PlaneBound(x, x)  #307 (line in Coconut source)

            if not _coconut_match_check_6:  #308 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #308 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #308 (line in Coconut source)
                    _coconut_match_temp_29 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #308 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_29  #308 (line in Coconut source)
                    if not _coconut_match_kwargs:  #308 (line in Coconut source)
                        _coconut_match_check_6 = True  #308 (line in Coconut source)
                if _coconut_match_check_6:  #308 (line in Coconut source)
                    x = _coconut_match_set_name_x  #308 (line in Coconut source)
                    if (hasattr)(x, "__planeBounds__"):  #308 (line in Coconut source)

                        return _coconut_tail_call_of(x.__planeBounds__)()  #308 (line in Coconut source)
                    else:  #308 (line in Coconut source)
                        _coconut_match_check_6 = False  #308 (line in Coconut source)

            if not _coconut_match_check_6:  #309 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #309 (line in Coconut source)
                if _coconut_match_args_len == 1:  #309 (line in Coconut source)
                    _coconut_match_temp_30 = _coconut_match_args[0]  #309 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_30, Bezier):  #309 (line in Coconut source)
                        _coconut_match_temp_31 = _coconut_match_temp_30 if _coconut_type(_coconut_match_temp_30) is Bezier and _coconut.len(_coconut_match_temp_30) == 3 else _coconut_match_data_fields(_coconut_match_temp_30, Bezier, 'Bezier', 3)  #309 (line in Coconut source)
                        if _coconut_match_temp_31 is not None:  #309 (line in Coconut source)
                            _coconut_match_set_name_p = _coconut_match_temp_31[0]  #309 (line in Coconut source)
                            _coconut_match_set_name_q = _coconut_match_temp_31[1]  #309 (line in Coconut source)
                            _coconut_match_set_name_r = _coconut_match_temp_31[2]  #309 (line in Coconut source)
                            if not _coconut_match_kwargs:  #309 (line in Coconut source)
                                _coconut_match_check_6 = True  #309 (line in Coconut source)
                if _coconut_match_check_6:  #309 (line in Coconut source)
                    p = _coconut_match_set_name_p  #309 (line in Coconut source)
                    q = _coconut_match_set_name_q  #309 (line in Coconut source)
                    r = _coconut_match_set_name_r  #309 (line in Coconut source)

                    try:  #309 (line in Coconut source)
                        _coconut_tre_check_0 = planeBounds is _coconut_recursive_func_0  #309 (line in Coconut source)
                    except _coconut.NameError:  #309 (line in Coconut source)
                        _coconut_tre_check_0 = False  #309 (line in Coconut source)
                    if _coconut_tre_check_0:  #309 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(CubicBezier(p, p + (q - p) * (2 / 3), r + (q - r) * (2 / 3), r))  #309 (line in Coconut source)
                        continue  #309 (line in Coconut source)
                    else:  #309 (line in Coconut source)
                        return _coconut_tail_call_of(planeBounds)(CubicBezier(p, p + (q - p) * (2 / 3), r + (q - r) * (2 / 3), r))  #309 (line in Coconut source)


            if not _coconut_match_check_6:  #310 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #310 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("curve" in _coconut_match_kwargs)):  #310 (line in Coconut source)
                    _coconut_match_temp_32 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("curve")  #310 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_32, CubicBezier):  #310 (line in Coconut source)
                        _coconut_match_set_name_curve = _coconut_match_temp_32  #310 (line in Coconut source)
                        _coconut_match_temp_33 = _coconut_match_data_fields(_coconut_match_temp_32, CubicBezier, 'CubicBezier', 0, star=True)  #310 (line in Coconut source)
                        if _coconut_match_temp_33 is not None:  #310 (line in Coconut source)
                            _coconut_match_set_name_points = _coconut_match_temp_33[0:]  #310 (line in Coconut source)
                            if not _coconut_match_kwargs:  #310 (line in Coconut source)
                                _coconut_match_check_6 = True  #310 (line in Coconut source)
                if _coconut_match_check_6:  #310 (line in Coconut source)
                    curve = _coconut_match_set_name_curve  #310 (line in Coconut source)
                    points = _coconut_match_set_name_points  #310 (line in Coconut source)

                    ends = [points[0], points[-1]]  #311 (line in Coconut source)
                    extremes = [t for i in (0, 1) for t in _extremes(*(tuple(point)[i] for point in points))]  #312 (line in Coconut source)
                    return _coconut_tail_call_of(planeBounds)(ends + [_at(curve, t) for t in extremes])  #313 (line in Coconut source)

            if not _coconut_match_check_6:  #314 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #314 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #314 (line in Coconut source)
                    _coconut_match_temp_34 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #314 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_34  #314 (line in Coconut source)
                    if not _coconut_match_kwargs:  #314 (line in Coconut source)
                        _coconut_match_check_6 = True  #314 (line in Coconut source)
                if _coconut_match_check_6:  #314 (line in Coconut source)
                    x = _coconut_match_set_name_x  #314 (line in Coconut source)
                    if (hasattr)(x, "__toPrimitives__") and not (isinstance)(x, Primitive):  #314 (line in Coconut source)

                        return _coconut_tail_call_of(planeBounds)(x.__toPrimitives__())  #314 (line in Coconut source)
                    else:  #314 (line in Coconut source)
                        _coconut_match_check_6 = False  #314 (line in Coconut source)

            if not _coconut_match_check_6:  #315 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #315 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("xs" in _coconut_match_kwargs)):  #315 (line in Coconut source)
                    _coconut_match_temp_35 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("xs")  #315 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_35  #315 (line in Coconut source)
                    if not _coconut_match_kwargs:  #315 (line in Coconut source)
                        _coconut_match_check_6 = True  #315 (line in Coconut source)
                if _coconut_match_check_6:  #315 (line in Coconut source)
                    xs = _coconut_match_set_name_xs  #315 (line in Coconut source)

                    return reduce(lambda one, other: one.__mappend__(other), map(planeBounds, xs), PlaneBound.__mempty__())  #315 (line in Coconut source)



            if _coconut_match_check_6 is False:  #301 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def planeBounds:', _coconut_match_args, _coconut_match_kwargs)  #301 (line in Coconut source)
            return None  #301 (line in Coconut source)

    _coconut_recursive_func_0 = planeBounds  #301 (line in Coconut source)



def _at(curve: CubicBezier, t: float) -> Point:  #318 (line in Coconut source)
    _coconut_match_to_1 = curve  #319 (line in Coconut source)
    _coconut_match_check_7 = False  #319 (line in Coconut source)
    if TYPE_CHECKING:  #319 (line in Coconut source)
        _coconut_match_set_name_p = _coconut_sentinel  #319 (line in Coconut source)
        _coconut_match_set_name_q = _coconut_sentinel  #319 (line in Coconut source)
        _coconut_match_set_name_r = _coconut_sentinel  #319 (line in Coconut source)
        _coconut_match_set_name_s = _coconut_sentinel  #319 (line in Coconut source)
        p = _coconut_sentinel  #319 (line in Coconut source)
        q = _coconut_sentinel  #319 (line in Coconut source)
        r = _coconut_sentinel  #319 (line in Coconut source)
        s = _coconut_sentinel  #319 (line in Coconut source)
    if _coconut.isinstance(_coconut_match_to_1, CubicBezier):  #319 (line in Coconut source)
        _coconut_match_temp_36 = _coconut_match_to_1 if _coconut_type(_coconut_match_to_1) is CubicBezier and _coconut.len(_coconut_match_to_1) == 4 else _coconut_match_data_fields(_coconut_match_to_1, CubicBezier, 'CubicBezier', 4)  #319 (line in Coconut source)
        if _coconut_match_temp_36 is not None:  #319 (line in Coconut source)
            _coconut_match_set_name_p = _coconut_match_temp_36[0]  #319 (line in Coconut source)
            _coconut_match_set_name_q = _coconut_match_temp_36[1]  #319 (line in Coconut source)
            _coconut_match_set_name_r = _coconut_match_temp_36[2]  #319 (line in Coconut source)
            _coconut_match_set_name_s = _coconut_match_temp_36[3]  #319 (line in Coconut source)
            _coconut_match_check_7 = True  #319 (line in Coconut source)
    if _coconut_match_check_7:  #319 (line in Coconut source)
        p = _coconut_match_set_name_p  #319 (line in Coconut source)
        q = _coconut_match_set_name_q  #319 (line in Coconut source)
        r = _coconut_match_set_name_r  #319 (line in Coconut source)
        s = _coconut_match_set_name_s  #319 (line in Coconut source)
    if _coconut_match_check_7 is False:  #319 (line in Coconut source)
        raise _coconut_MatchError('CubicBezier(p, q, r, s) = curve', _coconut_match_to_1)  #319 (line in Coconut source)
    elif TYPE_CHECKING:  #319 (line in Coconut source)
        try: assert _coconut.isinstance(curve, CubicBezier)  #319 (line in Coconut source)
        finally: pass  #319 (line in Coconut source)

    return p * (1 - t)**3 + q * (3 * t * (1 - t)**2) + r * (3 * t**2 * (1 - t)) + s * t**3  #320 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_at)  #318 (line in Coconut source)


def _extremes(p: float, q: float, r: float, s: float) -> T.List[float]:  #323 (line in Coconut source)
    """When a coordinate of a curve turns around."""  #324 (line in Coconut source)
    a, b, c = s - 3 * r + 3 * q - p, 2 * (r - 2 * q + p), q - p  #325 (line in Coconut source)
    under = b**2 - 4 * a * c  #326 (line in Coconut source)
    roots = (  #327 (line in Coconut source)
        [] if under < 0  #328 (line in Coconut source)
        else ([-c / b,] if b else []) if abs(a) < 1e-9  #329 (line in Coconut source)
        else [(-b + sign * under**0.5) / (2 * a) for sign in (-1, 1)])  #330 (line in Coconut source)
    return [t for t in roots if 0 < t < 1]  #332 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_extremes)  #323 (line in Coconut source)


__all__ = [  #335 (line in Coconut source)
    "Point",  #336 (line in Coconut source)
    "Vector",  #337 (line in Coconut source)
    "Primitive",  #338 (line in Coconut source)
    "Line",  #339 (line in Coconut source)
    "Bezier",  #340 (line in Coconut source)
    "CubicBezier",  #341 (line in Coconut source)
    "PathCommand",  #342 (line in Coconut source)
    "PathLineTo",  #343 (line in Coconut source)
    "PathQuadraticBezierCurveTo",  #344 (line in Coconut source)
    "PathCubicBezierCurveTo",  #345 (line in Coconut source)
    "Path",  #346 (line in Coconut source)
    "Cap",  #347 (line in Coconut source)
    "CapStraight",  #348 (line in Coconut source)
    "CapRound",  #349 (line in Coconut source)
    "Join",  #350 (line in Coconut source)
    "JoinRound",  #351 (line in Coconut source)
    "JoinMiter",  #352 (line in Coconut source)
    "FillMethod",  #353 (line in Coconut source)
    "FillWinding",  #354 (line in Coconut source)
    "FillEvenOdd",  #355 (line in Coconut source)
    "Sampler",  #356 (line in Coconut source)
    "SamplerPad",  #357 (line in Coconut source)
    "SamplerRepeat",  #358 (line in Coconut source)
    "SamplerReflect",  #359 (line in Coconut source)
    "DashPattern",  #360 (line in Coconut source)
    "StrokeWidth",  #361 (line in Coconut source)
    "Shape",  #362 (line in Coconut source)
    "toPrimitives",  #363 (line in Coconut source)
    "listToPrims",  #364 (line in Coconut source)
    "toPrim",  #365 (line in Coconut source)
    "pathToPrimitives",  #366 (line in Coconut source)
    "transform",  #367 (line in Coconut source)
    "transformM",  #368 (line in Coconut source)
    "pointsOf",  #369 (line in Coconut source)
    "foldPoints",  #370 (line in Coconut source)
    "firstPointOf",  #371 (line in Coconut source)
    "lastPointOf",  #372 (line in Coconut source)
    "firstTangeantOf",  #373 (line in Coconut source)
    "lastTangeantOf",  #374 (line in Coconut source)
    "lineFromPath",  #375 (line in Coconut source)
    "bezierFromPath",  #376 (line in Coconut source)
    "cubicBezierFromPath",  #377 (line in Coconut source)
    "PlaneBound",  #378 (line in Coconut source)
    "boundWidth",  #379 (line in Coconut source)
    "boundHeight",  #380 (line in Coconut source)
    "boundLowerLeftCorner",  #381 (line in Coconut source)
    "planeBounds"]  #382 (line in Coconut source)
