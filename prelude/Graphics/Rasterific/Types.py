#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xb29d454b

# Compiled with Coconut version 3.4.0-post_dev39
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
    _coconut_header_info = ('3.4.0-post_dev39', '39', True)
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

    def __toPrimitives__(self: Primitive) -> T.List[Primitive]:  # pyright: ignore[reportGeneralTypeIssues]  #38 (line in Coconut source)
        return [self,]  #38 (line in Coconut source)


    def __points__(self: Primitive) -> T.List[Point]:  # pyright: ignore[reportGeneralTypeIssues]  #40 (line in Coconut source)
        return list(tuple(self))  #40 (line in Coconut source)


    @_coconut_tco  #42 (line in Coconut source)
    def __withPoints__(self: Primitive, points: _coconut.typing.Sequence[Point]) -> Primitive:  # pyright: ignore[reportGeneralTypeIssues]  #42 (line in Coconut source)
        return _coconut_tail_call_of(type(self))(*points)  #42 (line in Coconut source)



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

class _coconut_union_PathCommand(_coconut.union_base):  #45 (line in Coconut source)
    """
    data PathCommand
        = PathLineTo Point
        | PathQuadraticBezierCurveTo Point Point
        | PathCubicBezierCurveTo Point Point Point
    -- what a path does from where it is
    """  #52 (line in Coconut source)
    __slots__ = ()  #45 (line in Coconut source)
    if TYPE_CHECKING:  #45 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[PathLineTo], _coconut.typing.Type[PathQuadraticBezierCurveTo], _coconut.typing.Type[PathCubicBezierCurveTo]], ...]]'  #45 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_PathCommand]]'  #45 (line in Coconut source)
    else:  #45 (line in Coconut source)
        _coconut_union_variants = ('PathLineTo', 'PathQuadraticBezierCurveTo', 'PathCubicBezierCurveTo')  #45 (line in Coconut source)

    def __points__(self: PathCommand) -> T.List[Point]:  # pyright: ignore[reportGeneralTypeIssues]  #58 (line in Coconut source)
        return list(tuple(self))  #58 (line in Coconut source)


    @_coconut_tco  #60 (line in Coconut source)
    def __withPoints__(self: PathCommand, points: _coconut.typing.Sequence[Point]) -> PathCommand:  # pyright: ignore[reportGeneralTypeIssues]  #60 (line in Coconut source)
        return _coconut_tail_call_of(type(self))(*points)  #60 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #45 (line in Coconut source)
_coconut.class_named(_coconut_py_str('PathCommand'))(_coconut_union_PathCommand)  #45 (line in Coconut source)
class PathLineTo(_coconut_union_PathCommand, _coconut.typing.NamedTuple("PathLineTo", [("to", 'Point')]), _coconut.union_variant):  #53 (line in Coconut source)
    __slots__ = ()  #53 (line in Coconut source)
    _coconut_is_data = True  #53 (line in Coconut source)
    __match_args__ = ('to',)  #53 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #53 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #53 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #53 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #53 (line in Coconut source)
    def __eq__(self, other):  #53 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #53 (line in Coconut source)
    def __hash__(self):  #53 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #53 (line in Coconut source)
    if not TYPE_CHECKING:  #53 (line in Coconut source)
        to: Point  #53 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #53 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #53 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #53 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #53 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #53 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (to,) = _coconut.data_field_getters(1)  #53 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #53 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('to',))  #53 (line in Coconut source)
class PathQuadraticBezierCurveTo(_coconut_union_PathCommand, _coconut.typing.NamedTuple("PathQuadraticBezierCurveTo", [("control", 'Point'), ("to", 'Point')]), _coconut.union_variant):  #54 (line in Coconut source)
    __slots__ = ()  #54 (line in Coconut source)
    _coconut_is_data = True  #54 (line in Coconut source)
    __match_args__ = ('control', 'to')  #54 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #54 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #54 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #54 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #54 (line in Coconut source)
    def __eq__(self, other):  #54 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #54 (line in Coconut source)
    def __hash__(self):  #54 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #54 (line in Coconut source)
    if not TYPE_CHECKING:  #54 (line in Coconut source)
        control: Point  #54 (line in Coconut source)
        to: Point  #54 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #54 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #54 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #54 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #54 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #54 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (control, to,) = _coconut.data_field_getters(2)  #54 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #54 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('control', 'to'))  #54 (line in Coconut source)
class PathCubicBezierCurveTo(_coconut_union_PathCommand, _coconut.typing.NamedTuple("PathCubicBezierCurveTo", [("control1", 'Point'), ("control2", 'Point'), ("to", 'Point')]), _coconut.union_variant):  #55 (line in Coconut source)
    __slots__ = ()  #55 (line in Coconut source)
    _coconut_is_data = True  #55 (line in Coconut source)
    __match_args__ = ('control1', 'control2', 'to')  #55 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #55 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #55 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #55 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #55 (line in Coconut source)
    def __eq__(self, other):  #55 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #55 (line in Coconut source)
    def __hash__(self):  #55 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #55 (line in Coconut source)
    if not TYPE_CHECKING:  #55 (line in Coconut source)
        control1: Point  #55 (line in Coconut source)
        control2: Point  #55 (line in Coconut source)
        to: Point  #55 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #55 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #55 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #55 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #55 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #55 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (control1, control2, to,) = _coconut.data_field_getters(3)  #55 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #55 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('control1', 'control2', 'to'))  #55 (line in Coconut source)

if TYPE_CHECKING:  #45 (line in Coconut source)
    PathCommand = PathLineTo | PathQuadraticBezierCurveTo | PathCubicBezierCurveTo  #45 (line in Coconut source)
else:  #45 (line in Coconut source)
    _coconut_union_PathCommand.__union_variants__ = (PathLineTo, PathQuadraticBezierCurveTo, PathCubicBezierCurveTo)  #45 (line in Coconut source)
    _coconut_union_PathCommand.__union__ = _coconut_union_PathCommand  #45 (line in Coconut source)
    PathCommand = _coconut_union_PathCommand  #45 (line in Coconut source)

class Path(_coconut.typing.NamedTuple("Path", [("pathOriginPoint", 'Point'), ("pathClose", 'bool'), ("pathCommand", '_coconut.typing.Sequence[PathCommand]')])):  #63 (line in Coconut source)
    """data Path = Path {_pathOriginPoint :: Point, _pathClose :: Bool, _pathCommand :: [PathCommand]}"""  #64 (line in Coconut source)

    __slots__ = ()  #63 (line in Coconut source)
    _coconut_is_data = True  #63 (line in Coconut source)
    __match_args__ = ('pathOriginPoint', 'pathClose', 'pathCommand')  #63 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #63 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #63 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #63 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #63 (line in Coconut source)
    def __eq__(self, other):  #63 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #63 (line in Coconut source)
    def __hash__(self):  #63 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #63 (line in Coconut source)
    if not TYPE_CHECKING:  #63 (line in Coconut source)
        pathOriginPoint: Point  #63 (line in Coconut source)
        pathClose: bool  #63 (line in Coconut source)
        pathCommand: _coconut.typing.Sequence[PathCommand]  #63 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #63 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #63 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #63 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #63 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #63 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (pathOriginPoint, pathClose, pathCommand,) = _coconut.data_field_getters(3)  #63 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #63 (line in Coconut source)

    @_coconut_tco  #66 (line in Coconut source)
    def __toPrimitives__(self) -> T.List[Primitive]:  #66 (line in Coconut source)
        return _coconut_tail_call_of(pathToPrimitives)(self)  #66 (line in Coconut source)


    def __points__(self) -> T.List[Point]:  #68 (line in Coconut source)
        return [  #69 (line in Coconut source)
            self.pathOriginPoint,  #70 (line in Coconut source)
            *(point for command in self.pathCommand for point in tuple(command))]  #71 (line in Coconut source)


    def __withPoints__(self, points: _coconut.typing.Sequence[Point]) -> Path:  #74 (line in Coconut source)
# (each command takes as many of the points as it has)
        ends = (  #76 (line in Coconut source)
            (list)(scan((_coconut.operator.add), (len(tuple(command)) for command in self.pathCommand), 1)))  #77 (line in Coconut source)
        commands = [  #79 (line in Coconut source)
            type(command)(*points[start:end])  #80 (line in Coconut source)
            for command, start, end in zip(self.pathCommand, ends, ends[1:])]  #81 (line in Coconut source)
        return Path(points[0], self.pathClose, commands)  #83 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('pathOriginPoint', 'pathClose', 'pathCommand'))  #83 (line in Coconut source)

class _coconut_union_Cap(_coconut.union_base):  #86 (line in Coconut source)
    """
    data Cap = CapStraight Float | CapRound
    -- how a line ends. A CapStraight goes on for that many times half of the
    --  line's width
    """  #91 (line in Coconut source)
    __slots__ = ()  #86 (line in Coconut source)
    if TYPE_CHECKING:  #86 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[CapStraight], _coconut.typing.Type[CapRound]], ...]]'  #86 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Cap]]'  #86 (line in Coconut source)
    else:  #86 (line in Coconut source)
        _coconut_union_variants = ('CapStraight', 'CapRound')  #86 (line in Coconut source)
_coconut.class_named(_coconut_py_str('Cap'))(_coconut_union_Cap)  #86 (line in Coconut source)
class CapStraight(_coconut_union_Cap, _coconut.typing.NamedTuple("CapStraight", [("length", 'float')]), _coconut.union_variant):  #92 (line in Coconut source)
    __slots__ = ()  #92 (line in Coconut source)
    _coconut_is_data = True  #92 (line in Coconut source)
    __match_args__ = ('length',)  #92 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #92 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #92 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #92 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #92 (line in Coconut source)
    def __eq__(self, other):  #92 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #92 (line in Coconut source)
    def __hash__(self):  #92 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #92 (line in Coconut source)
    if not TYPE_CHECKING:  #92 (line in Coconut source)
        length: float  #92 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #92 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #92 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #92 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #92 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #92 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (length,) = _coconut.data_field_getters(1)  #92 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #92 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('length',))  #92 (line in Coconut source)
class CapRound(_coconut_union_Cap, _coconut.collections.namedtuple("CapRound", ()), _coconut.union_variant):  #93 (line in Coconut source)
    __slots__ = ()  #93 (line in Coconut source)
    _coconut_is_data = True  #93 (line in Coconut source)
    __match_args__ = ()  #93 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #93 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #93 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #93 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #93 (line in Coconut source)
    def __eq__(self, other):  #93 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #93 (line in Coconut source)
    def __hash__(self):  #93 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #93 (line in Coconut source)
    if not TYPE_CHECKING:  #93 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #93 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #93 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #93 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #93 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #93 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #93 (line in Coconut source)



if TYPE_CHECKING:  #86 (line in Coconut source)
    Cap = CapStraight | CapRound  #86 (line in Coconut source)
else:  #86 (line in Coconut source)
    _coconut_union_Cap.__union_variants__ = (CapStraight, CapRound)  #86 (line in Coconut source)
    _coconut_union_Cap.__union__ = _coconut_union_Cap  #86 (line in Coconut source)
    Cap = _coconut_union_Cap  #86 (line in Coconut source)

class _coconut_union_Join(_coconut.union_base):  #96 (line in Coconut source)
    """
    data Join = JoinRound | JoinMiter Float
    -- what's at a corner. A JoinMiter is a point, unless it would be too long:
    --  JoinMiter 0 always is one, and JoinMiter 1 never is
    """  #101 (line in Coconut source)
    __slots__ = ()  #96 (line in Coconut source)
    if TYPE_CHECKING:  #96 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[JoinRound], _coconut.typing.Type[JoinMiter]], ...]]'  #96 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Join]]'  #96 (line in Coconut source)
    else:  #96 (line in Coconut source)
        _coconut_union_variants = ('JoinRound', 'JoinMiter')  #96 (line in Coconut source)
_coconut.class_named(_coconut_py_str('Join'))(_coconut_union_Join)  #96 (line in Coconut source)
class JoinRound(_coconut_union_Join, _coconut.collections.namedtuple("JoinRound", ()), _coconut.union_variant):  #102 (line in Coconut source)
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

class JoinMiter(_coconut_union_Join, _coconut.typing.NamedTuple("JoinMiter", [("limit", 'float')]), _coconut.union_variant):  #103 (line in Coconut source)
    __slots__ = ()  #103 (line in Coconut source)
    _coconut_is_data = True  #103 (line in Coconut source)
    __match_args__ = ('limit',)  #103 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #103 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #103 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #103 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #103 (line in Coconut source)
    def __eq__(self, other):  #103 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #103 (line in Coconut source)
    def __hash__(self):  #103 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #103 (line in Coconut source)
    if not TYPE_CHECKING:  #103 (line in Coconut source)
        limit: float  #103 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #103 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #103 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #103 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #103 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #103 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (limit,) = _coconut.data_field_getters(1)  #103 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #103 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('limit',))  #103 (line in Coconut source)


if TYPE_CHECKING:  #96 (line in Coconut source)
    Join = JoinRound | JoinMiter  #96 (line in Coconut source)
else:  #96 (line in Coconut source)
    _coconut_union_Join.__union_variants__ = (JoinRound, JoinMiter)  #96 (line in Coconut source)
    _coconut_union_Join.__union__ = _coconut_union_Join  #96 (line in Coconut source)
    Join = _coconut_union_Join  #96 (line in Coconut source)

@deriving(Enum, Bounded)  #106 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('FillMethod'))  #107 (line in Coconut source)
class _coconut_union_FillMethod(_coconut.union_base):  #107 (line in Coconut source)
    """
    data FillMethod = FillWinding | FillEvenOdd
    -- what's inside of a shape that crosses itself: everything that it goes
    --  around, or what's crossed into an odd number of times
    """  #112 (line in Coconut source)
    __slots__ = ()  #107 (line in Coconut source)
    if TYPE_CHECKING:  #107 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[FillWinding], _coconut.typing.Type[FillEvenOdd]], ...]]'  #107 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_FillMethod]]'  #107 (line in Coconut source)
    else:  #107 (line in Coconut source)
        _coconut_union_variants = ('FillWinding', 'FillEvenOdd')  #107 (line in Coconut source)
class FillWinding(_coconut_union_FillMethod, _coconut.collections.namedtuple("FillWinding", ()), _coconut.union_variant):  #113 (line in Coconut source)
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

class FillEvenOdd(_coconut_union_FillMethod, _coconut.collections.namedtuple("FillEvenOdd", ()), _coconut.union_variant):  #114 (line in Coconut source)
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



if TYPE_CHECKING:  #107 (line in Coconut source)
    FillMethod = FillWinding | FillEvenOdd  #107 (line in Coconut source)
else:  #107 (line in Coconut source)
    _coconut_union_FillMethod.__union_variants__ = (FillWinding, FillEvenOdd)  #107 (line in Coconut source)
    _coconut_union_FillMethod.__union__ = _coconut_union_FillMethod  #107 (line in Coconut source)
    FillMethod = _coconut_union_FillMethod  #107 (line in Coconut source)

@deriving(Enum, Bounded)  #117 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('Sampler'))  #118 (line in Coconut source)
class _coconut_union_Sampler(_coconut.union_base):  #118 (line in Coconut source)
    """
    data SamplerRepeat = SamplerPad | SamplerRepeat | SamplerReflect
    -- what's outside of a texture: its edge, the texture again, or its reflection
    """  #122 (line in Coconut source)
    __slots__ = ()  #118 (line in Coconut source)
    if TYPE_CHECKING:  #118 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[SamplerPad], _coconut.typing.Type[SamplerRepeat], _coconut.typing.Type[SamplerReflect]], ...]]'  #118 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Sampler]]'  #118 (line in Coconut source)
    else:  #118 (line in Coconut source)
        _coconut_union_variants = ('SamplerPad', 'SamplerRepeat', 'SamplerReflect')  #118 (line in Coconut source)
class SamplerPad(_coconut_union_Sampler, _coconut.collections.namedtuple("SamplerPad", ()), _coconut.union_variant):  #123 (line in Coconut source)
    __slots__ = ()  #123 (line in Coconut source)
    _coconut_is_data = True  #123 (line in Coconut source)
    __match_args__ = ()  #123 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #123 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #123 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #123 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #123 (line in Coconut source)
    def __eq__(self, other):  #123 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #123 (line in Coconut source)
    def __hash__(self):  #123 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #123 (line in Coconut source)
    if not TYPE_CHECKING:  #123 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #123 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #123 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #123 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #123 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #123 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #123 (line in Coconut source)

class SamplerRepeat(_coconut_union_Sampler, _coconut.collections.namedtuple("SamplerRepeat", ()), _coconut.union_variant):  #124 (line in Coconut source)
    __slots__ = ()  #124 (line in Coconut source)
    _coconut_is_data = True  #124 (line in Coconut source)
    __match_args__ = ()  #124 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #124 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #124 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #124 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #124 (line in Coconut source)
    def __eq__(self, other):  #124 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #124 (line in Coconut source)
    def __hash__(self):  #124 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #124 (line in Coconut source)
    if not TYPE_CHECKING:  #124 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #124 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #124 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #124 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #124 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #124 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #124 (line in Coconut source)

class SamplerReflect(_coconut_union_Sampler, _coconut.collections.namedtuple("SamplerReflect", ()), _coconut.union_variant):  #125 (line in Coconut source)
    __slots__ = ()  #125 (line in Coconut source)
    _coconut_is_data = True  #125 (line in Coconut source)
    __match_args__ = ()  #125 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #125 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #125 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #125 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #125 (line in Coconut source)
    def __eq__(self, other):  #125 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #125 (line in Coconut source)
    def __hash__(self):  #125 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #125 (line in Coconut source)
    if not TYPE_CHECKING:  #125 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #125 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #125 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #125 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #125 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #125 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #125 (line in Coconut source)



#: type DashPattern = [Float]
#: -- the lengths of dashes and the gaps between them, by turns
if TYPE_CHECKING:  #118 (line in Coconut source)
    Sampler = SamplerPad | SamplerRepeat | SamplerReflect  #118 (line in Coconut source)
else:  #118 (line in Coconut source)
    _coconut_union_Sampler.__union_variants__ = (SamplerPad, SamplerRepeat, SamplerReflect)  #118 (line in Coconut source)
    _coconut_union_Sampler.__union__ = _coconut_union_Sampler  #118 (line in Coconut source)
    Sampler = _coconut_union_Sampler  #118 (line in Coconut source)

if TYPE_CHECKING:  #130 (line in Coconut source)
    DashPattern = _coconut.TypeAliasType("DashPattern", '_coconut.typing.Sequence[float]')  # type: _coconut.typing.TypeAlias  #130 (line in Coconut source)
else:  #130 (line in Coconut source)
    DashPattern = _coconut_type_alias('DashPattern', '_coconut.typing.Sequence[float]', _coconut.globals())  #130 (line in Coconut source)

#: type StrokeWidth = Float
if TYPE_CHECKING:  #132 (line in Coconut source)
    StrokeWidth = _coconut.TypeAliasType("StrokeWidth", 'float')  # type: _coconut.typing.TypeAlias  #132 (line in Coconut source)
else:  #132 (line in Coconut source)
    StrokeWidth = _coconut_type_alias('StrokeWidth', 'float', _coconut.globals())  #132 (line in Coconut source)


# (anything that toPrimitives takes)
if TYPE_CHECKING:  #135 (line in Coconut source)
    Shape = _coconut.TypeAliasType("Shape", 'T.Any')  # type: _coconut.typing.TypeAlias  #135 (line in Coconut source)
else:  #135 (line in Coconut source)
    Shape = _coconut_type_alias('Shape', 'T.Any', _coconut.globals())  #135 (line in Coconut source)



if TYPE_CHECKING:  #138 (line in Coconut source)
    @_coconut_tco  #138 (line in Coconut source)
    def toPrimitives(shape: Shape) -> T.List[Primitive]:  #138 (line in Coconut source)
        """
    toPrimitives :: Geometry a => a -> [Primitive]
    """  #138 (line in Coconut source)

        if (hasattr)(shape, "__toPrimitives__"):  #143 (line in Coconut source)
            return shape.__toPrimitives__()  #143 (line in Coconut source)
        shapes = _coconut_sentinel  #144 (line in Coconut source)
        return [prim for shape in shapes for prim in toPrimitives(shape)]  #144 (line in Coconut source)


#: listToPrims :: (Geometry a, Foldable f) => f a -> [Primitive]
else:  #138 (line in Coconut source)
    @_coconut_tco  #138 (line in Coconut source)
    @_coconut_match_params('0 shape', {"shape": 'Shape', "return": 'T.List[Primitive]'})  #141 (line in Coconut source)
    def toPrimitives(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #138 (line in Coconut source)
        """
    toPrimitives :: Geometry a => a -> [Primitive]
    """  #138 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #138 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #138 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #138 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #138 (line in Coconut source)
        if not _coconut_match_check_0:  #143 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #143 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("shape" in _coconut_match_kwargs)):  #143 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("shape")  #143 (line in Coconut source)
                _coconut_match_set_name_shape = _coconut_match_temp_0  #143 (line in Coconut source)
                if not _coconut_match_kwargs:  #143 (line in Coconut source)
                    _coconut_match_check_0 = True  #143 (line in Coconut source)
            if _coconut_match_check_0:  #143 (line in Coconut source)
                shape = _coconut_match_set_name_shape  #143 (line in Coconut source)
                if (hasattr)(shape, "__toPrimitives__"):  #143 (line in Coconut source)

                    return _coconut_tail_call_of(shape.__toPrimitives__)()  #143 (line in Coconut source)
                else:  #143 (line in Coconut source)
                    _coconut_match_check_0 = False  #143 (line in Coconut source)

        if not _coconut_match_check_0:  #144 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #144 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("shapes" in _coconut_match_kwargs)):  #144 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("shapes")  #144 (line in Coconut source)
                _coconut_match_set_name_shapes = _coconut_match_temp_1  #144 (line in Coconut source)
                if not _coconut_match_kwargs:  #144 (line in Coconut source)
                    _coconut_match_check_0 = True  #144 (line in Coconut source)
            if _coconut_match_check_0:  #144 (line in Coconut source)
                shapes = _coconut_match_set_name_shapes  #144 (line in Coconut source)

                return [prim for shape in shapes for prim in toPrimitives(shape)]  #144 (line in Coconut source)




        if _coconut_match_check_0 is False:  #138 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def toPrimitives:', _coconut_match_args, _coconut_match_kwargs)  #138 (line in Coconut source)




listToPrims = toPrimitives  #148 (line in Coconut source)


def toPrim(prim: Primitive) -> Primitive:  #151 (line in Coconut source)
    """
    toPrim :: Primitivable a => a -> Primitive
    """  #154 (line in Coconut source)
    return prim  #155 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toPrim)  #151 (line in Coconut source)


def pathToPrimitives(path: Path) -> T.List[Primitive]:  #158 (line in Coconut source)
    """
    pathToPrimitives :: Path -> [Primitive]
    """  #161 (line in Coconut source)
    places = [path.pathOriginPoint, *(command.to for command in path.pathCommand)]  #162 (line in Coconut source)
    drawn = [_from(place, command) for place, command in zip(places, path.pathCommand)]  #163 (line in Coconut source)
    return (  #164 (line in Coconut source)
        [*drawn, Line(places[-1], places[0])]  #165 (line in Coconut source)
        if path.pathClose and places[-1] != places[0]  #166 (line in Coconut source)
        else drawn)  #167 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pathToPrimitives)  #158 (line in Coconut source)


if TYPE_CHECKING:  #171 (line in Coconut source)
    def _from(place: Point, command: PathCommand) -> Primitive:  #171 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #171 (line in Coconut source)
            if _coconut.isinstance(command, PathLineTo) or _coconut.isinstance(command, PathQuadraticBezierCurveTo) or _coconut.isinstance(command, PathCubicBezierCurveTo):  #171 (line in Coconut source)
                pass  #171 (line in Coconut source)
            else:  #171 (line in Coconut source)
                _coconut.match_must_be_total(command)  #171 (line in Coconut source)
        if _coconut.isinstance(command, PathLineTo):  #173 (line in Coconut source)
            _coconut_case_to_0 = command.to  #173 (line in Coconut source)
            return Line(place, _coconut_case_to_0)  #173 (line in Coconut source)
        if _coconut.isinstance(command, PathQuadraticBezierCurveTo):  #174 (line in Coconut source)
            control = command.control  #174 (line in Coconut source)
            _coconut_case_to_1 = command.to  #174 (line in Coconut source)
            return Bezier(place, control, _coconut_case_to_1)  #174 (line in Coconut source)
        if _coconut.isinstance(command, PathCubicBezierCurveTo):  #177 (line in Coconut source)
            control1 = command.control1  #177 (line in Coconut source)
            control2 = command.control2  #177 (line in Coconut source)
            _coconut_case_to_2 = command.to  #178 (line in Coconut source)
            return CubicBezier(place, control1, control2, _coconut_case_to_2)  #178 (line in Coconut source)


# Points:


        raise _coconut.NotImplementedError  #171 (line in Coconut source)
else:  #171 (line in Coconut source)
    @_coconut_match_params('2 place, command', {"place": 'Point', "command": 'PathCommand', "return": 'Primitive'})  #171 (line in Coconut source)
    def _from(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #171 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #171 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #171 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #171 (line in Coconut source)
        if not _coconut_match_check_1:  #173 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("place" not in _coconut_match_kwargs):  #173 (line in Coconut source)
                _coconut_match_set_name_place = _coconut_match_args[0]  #173 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[1]  #173 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, PathLineTo):  #173 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_temp_2 if _coconut_type(_coconut_match_temp_2) is PathLineTo and _coconut.len(_coconut_match_temp_2) == 1 else _coconut_match_data_fields(_coconut_match_temp_2, PathLineTo, 'PathLineTo', 1)  #173 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #173 (line in Coconut source)
                        _coconut_match_set_name_to = _coconut_match_temp_3[0]  #173 (line in Coconut source)
                        if not _coconut_match_kwargs:  #173 (line in Coconut source)
                            _coconut_match_check_1 = True  #173 (line in Coconut source)
            if _coconut_match_check_1:  #173 (line in Coconut source)
                place = _coconut_match_set_name_place  #173 (line in Coconut source)
                to = _coconut_match_set_name_to  #173 (line in Coconut source)

                return Line(place, to)  #173 (line in Coconut source)

        if not _coconut_match_check_1:  #174 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("place" not in _coconut_match_kwargs):  #174 (line in Coconut source)
                _coconut_match_set_name_place = _coconut_match_args[0]  #174 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1]  #174 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, PathQuadraticBezierCurveTo):  #174 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_temp_4 if _coconut_type(_coconut_match_temp_4) is PathQuadraticBezierCurveTo and _coconut.len(_coconut_match_temp_4) == 2 else _coconut_match_data_fields(_coconut_match_temp_4, PathQuadraticBezierCurveTo, 'PathQuadraticBezierCurveTo', 2)  #174 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #174 (line in Coconut source)
                        _coconut_match_set_name_control = _coconut_match_temp_5[0]  #174 (line in Coconut source)
                        _coconut_match_set_name_to = _coconut_match_temp_5[1]  #174 (line in Coconut source)
                        if not _coconut_match_kwargs:  #174 (line in Coconut source)
                            _coconut_match_check_1 = True  #174 (line in Coconut source)
            if _coconut_match_check_1:  #174 (line in Coconut source)
                place = _coconut_match_set_name_place  #174 (line in Coconut source)
                control = _coconut_match_set_name_control  #174 (line in Coconut source)
                to = _coconut_match_set_name_to  #174 (line in Coconut source)

                return Bezier(place, control, to)  #174 (line in Coconut source)

        if not _coconut_match_check_1:  #175 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("place" not in _coconut_match_kwargs):  #175 (line in Coconut source)
                _coconut_match_set_name_place = _coconut_match_args[0]  #175 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[1]  #175 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, PathCubicBezierCurveTo):  #175 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_temp_6 if _coconut_type(_coconut_match_temp_6) is PathCubicBezierCurveTo and _coconut.len(_coconut_match_temp_6) == 3 else _coconut_match_data_fields(_coconut_match_temp_6, PathCubicBezierCurveTo, 'PathCubicBezierCurveTo', 3)  #175 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #175 (line in Coconut source)
                        _coconut_match_set_name_control1 = _coconut_match_temp_7[0]  #175 (line in Coconut source)
                        _coconut_match_set_name_control2 = _coconut_match_temp_7[1]  #175 (line in Coconut source)
                        _coconut_match_set_name_to = _coconut_match_temp_7[2]  #175 (line in Coconut source)
                        if not _coconut_match_kwargs:  #175 (line in Coconut source)
                            _coconut_match_check_1 = True  #175 (line in Coconut source)
            if _coconut_match_check_1:  #175 (line in Coconut source)
                place = _coconut_match_set_name_place  #175 (line in Coconut source)
                control1 = _coconut_match_set_name_control1  #175 (line in Coconut source)
                control2 = _coconut_match_set_name_control2  #175 (line in Coconut source)
                to = _coconut_match_set_name_to  #175 (line in Coconut source)

                return CubicBezier(place, control1, control2, to)  #178 (line in Coconut source)






        if _coconut_match_check_1 is False:  #171 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _from:', _coconut_match_args, _coconut_match_kwargs)  #171 (line in Coconut source)




if TYPE_CHECKING:  #184 (line in Coconut source)
    _coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #184 (line in Coconut source)
    @_coconut_tco  #184 (line in Coconut source)
    def transform(func: _coconut.typing.Callable[[Point], Point], x: _coconut_typevar_A_0) -> _coconut_typevar_A_0:  #184 (line in Coconut source)
        """
    transform :: Transformable a => (Point -> Point) -> a -> a
    -- applies a function to every point of a shape, or of a list of them
    """  #184 (line in Coconut source)

        _coconut_case_instance_0 = _coconut.instance_of(V2, _coconut.typing.cast(V2, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #190 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_0):  #190 (line in Coconut source)
            _coconut_case_x_0 = x  #190 (line in Coconut source)
            return func(_coconut_case_x_0)  #190 (line in Coconut source)
        if (hasattr)(x, "__withPoints__"):  # type: ignore  #191 (line in Coconut source)
            return x.__withPoints__([func(point) for point in x.__points__()])  # type: ignore  #191 (line in Coconut source)
        xs = _coconut_sentinel  # type: ignore  #192 (line in Coconut source)
        return [transform(func, x) for x in xs]  # type: ignore  #192 (line in Coconut source)


else:  #184 (line in Coconut source)
    @_coconut_tco  #184 (line in Coconut source)
    @_coconut_match_params('0 func, x', {"func": '_coconut.typing.Callable[[Point], Point]'})  #188 (line in Coconut source)
    def transform(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #184 (line in Coconut source)
        """
    transform :: Transformable a => (Point -> Point) -> a -> a
    -- applies a function to every point of a shape, or of a list of them
    """  #184 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #184 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #184 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #184 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #184 (line in Coconut source)
        if not _coconut_match_check_2:  #190 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #190 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #190 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #190 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #190 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_8  #190 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_9, V2):  #190 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_9  #190 (line in Coconut source)
                    if not _coconut_match_kwargs:  #190 (line in Coconut source)
                        _coconut_match_check_2 = True  #190 (line in Coconut source)
            if _coconut_match_check_2:  #190 (line in Coconut source)
                func = _coconut_match_set_name_func  #190 (line in Coconut source)
                x = _coconut_match_set_name_x  #190 (line in Coconut source)

                return _coconut_tail_call_of(func)(x)  #190 (line in Coconut source)

        if not _coconut_match_check_2:  # type: ignore  #191 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  # type: ignore  #191 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  # type: ignore  #191 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  # type: ignore  #191 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  # type: ignore  #191 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_10  # type: ignore  #191 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_11  # type: ignore  #191 (line in Coconut source)
                if not _coconut_match_kwargs:  # type: ignore  #191 (line in Coconut source)
                    _coconut_match_check_2 = True  # type: ignore  #191 (line in Coconut source)
            if _coconut_match_check_2:  # type: ignore  #191 (line in Coconut source)
                func = _coconut_match_set_name_func  # type: ignore  #191 (line in Coconut source)
                x = _coconut_match_set_name_x  # type: ignore  #191 (line in Coconut source)
                if (hasattr)(x, "__withPoints__"):  # type: ignore  #191 (line in Coconut source)

                    return _coconut_tail_call_of(x.__withPoints__)([func(point) for point in x.__points__()])  # type: ignore  #191 (line in Coconut source)
                else:  # type: ignore  #191 (line in Coconut source)
                    _coconut_match_check_2 = False  # type: ignore  #191 (line in Coconut source)

        if not _coconut_match_check_2:  # type: ignore  #192 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  # type: ignore  #192 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("xs" in _coconut_match_kwargs)):  # type: ignore  #192 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  # type: ignore  #192 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("xs")  # type: ignore  #192 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_12  # type: ignore  #192 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_match_temp_13  # type: ignore  #192 (line in Coconut source)
                if not _coconut_match_kwargs:  # type: ignore  #192 (line in Coconut source)
                    _coconut_match_check_2 = True  # type: ignore  #192 (line in Coconut source)
            if _coconut_match_check_2:  # type: ignore  #192 (line in Coconut source)
                func = _coconut_match_set_name_func  # type: ignore  #192 (line in Coconut source)
                xs = _coconut_match_set_name_xs  # type: ignore  #192 (line in Coconut source)

                return [transform(func, x) for x in xs]  # type: ignore  #192 (line in Coconut source)



        if _coconut_match_check_2 is False:  #184 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def transform[A]:', _coconut_match_args, _coconut_match_kwargs)  #184 (line in Coconut source)




if TYPE_CHECKING:  #195 (line in Coconut source)
    @_coconut_tco  #195 (line in Coconut source)
    def transformM(func: _coconut.typing.Callable[[Point], T.Any], x: T.Any) -> T.Any:  #195 (line in Coconut source)
        """
    transformM :: (Transformable a, Monad m) => (Point -> m Point) -> a -> m a
    """  #195 (line in Coconut source)

        _coconut_case_instance_1 = _coconut.instance_of(V2, _coconut.typing.cast(V2, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #200 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_1):  #200 (line in Coconut source)
            _coconut_case_x_1 = x  #200 (line in Coconut source)
            return func(_coconut_case_x_1)  #200 (line in Coconut source)
        _coconut_case_x_2 = x  #201 (line in Coconut source)
        if (hasattr)(_coconut_case_x_2, "__withPoints__"):  #201 (line in Coconut source)
            return fmap(  #201 (line in Coconut source)
                _coconut_case_x_2.__withPoints__, traverse(func, _coconut_case_x_2.__points__()))  #202 (line in Coconut source)
        xs = _coconut_sentinel  #204 (line in Coconut source)
        return traverse(lambda x: transformM(func, x), list(xs))  #204 (line in Coconut source)


else:  #195 (line in Coconut source)
    @_coconut_tco  #195 (line in Coconut source)
    @_coconut_match_params('0 func, x', {"func": '_coconut.typing.Callable[[Point], T.Any]', "x": 'T.Any', "return": 'T.Any'})  #198 (line in Coconut source)
    def transformM(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #195 (line in Coconut source)
        """
    transformM :: (Transformable a, Monad m) => (Point -> m Point) -> a -> m a
    """  #195 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #195 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #195 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #195 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #195 (line in Coconut source)
        if not _coconut_match_check_3:  #200 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #200 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #200 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #200 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #200 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_14  #200 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_15, V2):  #200 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_15  #200 (line in Coconut source)
                    if not _coconut_match_kwargs:  #200 (line in Coconut source)
                        _coconut_match_check_3 = True  #200 (line in Coconut source)
            if _coconut_match_check_3:  #200 (line in Coconut source)
                func = _coconut_match_set_name_func  #200 (line in Coconut source)
                x = _coconut_match_set_name_x  #200 (line in Coconut source)

                return _coconut_tail_call_of(func)(x)  #200 (line in Coconut source)

        if not _coconut_match_check_3:  #201 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #201 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #201 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #201 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #201 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_16  #201 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_17  #201 (line in Coconut source)
                if not _coconut_match_kwargs:  #201 (line in Coconut source)
                    _coconut_match_check_3 = True  #201 (line in Coconut source)
            if _coconut_match_check_3:  #201 (line in Coconut source)
                func = _coconut_match_set_name_func  #201 (line in Coconut source)
                x = _coconut_match_set_name_x  #201 (line in Coconut source)
                if (hasattr)(x, "__withPoints__"):  #201 (line in Coconut source)

                    return _coconut_tail_call_of(fmap)(  #201 (line in Coconut source)
                        x.__withPoints__, traverse(func, x.__points__()))  #202 (line in Coconut source)
                else:  #201 (line in Coconut source)
                    _coconut_match_check_3 = False  #201 (line in Coconut source)

        if not _coconut_match_check_3:  #204 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #204 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("xs" in _coconut_match_kwargs)):  #204 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #204 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("xs")  #204 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_18  #204 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_match_temp_19  #204 (line in Coconut source)
                if not _coconut_match_kwargs:  #204 (line in Coconut source)
                    _coconut_match_check_3 = True  #204 (line in Coconut source)
            if _coconut_match_check_3:  #204 (line in Coconut source)
                func = _coconut_match_set_name_func  #204 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #204 (line in Coconut source)

                return _coconut_tail_call_of(traverse)(lambda x: transformM(func, x), list(xs))  #204 (line in Coconut source)



        if _coconut_match_check_3 is False:  #195 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def transformM:', _coconut_match_args, _coconut_match_kwargs)  #195 (line in Coconut source)




if TYPE_CHECKING:  #207 (line in Coconut source)
    @_coconut_tco  #207 (line in Coconut source)
    def pointsOf(x: T.Any) -> T.List[Point]:  #207 (line in Coconut source)
        """
    -- all of the points of a shape, or of a list of them
    """  #207 (line in Coconut source)

        _coconut_case_instance_2 = _coconut.instance_of(V2, _coconut.typing.cast(V2, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #212 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_2):  #212 (line in Coconut source)
            _coconut_case_x_3 = x  #212 (line in Coconut source)
            return [_coconut_case_x_3,]  #212 (line in Coconut source)
        _coconut_case_x_4 = x  #213 (line in Coconut source)
        if (hasattr)(_coconut_case_x_4, "__points__"):  #213 (line in Coconut source)
            return _coconut_case_x_4.__points__()  #213 (line in Coconut source)
        xs = _coconut_sentinel  #214 (line in Coconut source)
        return [point for x in xs for point in pointsOf(x)]  #214 (line in Coconut source)


else:  #207 (line in Coconut source)
    @_coconut_tco  #207 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": 'T.List[Point]'})  #210 (line in Coconut source)
    def pointsOf(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #207 (line in Coconut source)
        """
    -- all of the points of a shape, or of a list of them
    """  #207 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #207 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #207 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #207 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #207 (line in Coconut source)
        if not _coconut_match_check_4:  #212 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #212 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #212 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #212 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_20, V2):  #212 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_20  #212 (line in Coconut source)
                    if not _coconut_match_kwargs:  #212 (line in Coconut source)
                        _coconut_match_check_4 = True  #212 (line in Coconut source)
            if _coconut_match_check_4:  #212 (line in Coconut source)
                x = _coconut_match_set_name_x  #212 (line in Coconut source)

                return [x,]  #212 (line in Coconut source)

        if not _coconut_match_check_4:  #213 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #213 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #213 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #213 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_21  #213 (line in Coconut source)
                if not _coconut_match_kwargs:  #213 (line in Coconut source)
                    _coconut_match_check_4 = True  #213 (line in Coconut source)
            if _coconut_match_check_4:  #213 (line in Coconut source)
                x = _coconut_match_set_name_x  #213 (line in Coconut source)
                if (hasattr)(x, "__points__"):  #213 (line in Coconut source)

                    return _coconut_tail_call_of(x.__points__)()  #213 (line in Coconut source)
                else:  #213 (line in Coconut source)
                    _coconut_match_check_4 = False  #213 (line in Coconut source)

        if not _coconut_match_check_4:  #214 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #214 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("xs" in _coconut_match_kwargs)):  #214 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("xs")  #214 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_match_temp_22  #214 (line in Coconut source)
                if not _coconut_match_kwargs:  #214 (line in Coconut source)
                    _coconut_match_check_4 = True  #214 (line in Coconut source)
            if _coconut_match_check_4:  #214 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #214 (line in Coconut source)

                return [point for x in xs for point in pointsOf(x)]  #214 (line in Coconut source)



        if _coconut_match_check_4 is False:  #207 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def pointsOf:', _coconut_match_args, _coconut_match_kwargs)  #207 (line in Coconut source)




_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #217 (line in Coconut source)

def foldPoints(func: _coconut.typing.Callable[[_coconut_typevar_B_0, Point], _coconut_typevar_B_0], start: _coconut_typevar_B_0, x: T.Any) -> _coconut_typevar_B_0:  #217 (line in Coconut source)
    """
    foldPoints :: PointFoldable a => (b -> Point -> b) -> b -> a -> b
    """  #220 (line in Coconut source)
    return reduce(func, pointsOf(x), start)  #221 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldPoints)  #217 (line in Coconut source)


def firstPointOf(prim: Primitive) -> Point:  #224 (line in Coconut source)
    """
    firstPointOf :: Primitive -> Point
    """  #227 (line in Coconut source)
    return tuple(prim)[0]  #228 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(firstPointOf)  #224 (line in Coconut source)


def lastPointOf(prim: Primitive) -> Point:  #231 (line in Coconut source)
    """
    lastPointOf :: Primitive -> Point
    """  #234 (line in Coconut source)
    return tuple(prim)[-1]  #235 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lastPointOf)  #231 (line in Coconut source)


def firstTangeantOf(prim: Primitive) -> Vector:  #238 (line in Coconut source)
    """
    firstTangeantOf :: Primitive -> Vector
    -- the direction that it starts in
    """  #242 (line in Coconut source)
    points = tuple(prim)  #243 (line in Coconut source)
    first = points[1] - points[0]  #244 (line in Coconut source)
    return (  #245 (line in Coconut source)
        first  #246 (line in Coconut source)
        if len(points) == 2 or first.x**2 + first.y**2 > 1e-6  #247 (line in Coconut source)
        else points[2] - points[1])  #248 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(firstTangeantOf)  #238 (line in Coconut source)


def lastTangeantOf(prim: Primitive) -> Vector:  #252 (line in Coconut source)
    """
    lastTangeantOf :: Primitive -> Vector
    """  #255 (line in Coconut source)
    points = tuple(prim)  #256 (line in Coconut source)
    return points[-1] - points[-2]  #257 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lastTangeantOf)  #252 (line in Coconut source)


def lineFromPath(points: _coconut.typing.Sequence[Point]) -> T.List[Primitive]:  #260 (line in Coconut source)
    """
    lineFromPath :: [Point] -> [Line]
    -- the lines between points
    """  #264 (line in Coconut source)
    return [Line(p, q) for p, q in zip(points, points[1:])]  #265 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lineFromPath)  #260 (line in Coconut source)


def bezierFromPath(points: _coconut.typing.Sequence[Point]) -> T.List[Primitive]:  #268 (line in Coconut source)
    """
    bezierFromPath :: [Point] -> [Bezier]
    -- curves through every second point
    """  #272 (line in Coconut source)
    return [Bezier(*points[i:i + 3]) for i in range(0, len(points) - 2, 2)]  #273 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bezierFromPath)  #268 (line in Coconut source)


def cubicBezierFromPath(points: _coconut.typing.Sequence[Point]) -> T.List[Primitive]:  #276 (line in Coconut source)
    """
    cubicBezierFromPath :: [Point] -> [CubicBezier]
    -- curves through every third point
    """  #280 (line in Coconut source)
    return [CubicBezier(*points[i:i + 4]) for i in range(0, len(points) - 3, 3)]  #281 (line in Coconut source)


# Bounds:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cubicBezierFromPath)  #276 (line in Coconut source)


class PlaneBound(_coconut.typing.NamedTuple("PlaneBound", [("planeMinBound", 'Point'), ("planeMaxBound", 'Point')])):  #287 (line in Coconut source)
    """
    data PlaneBound = PlaneBound {_planeMinBound, _planeMaxBound :: !Point}
    -- the smallest rectangle around something. A Monoid
    """  #291 (line in Coconut source)

    __slots__ = ()  #287 (line in Coconut source)
    _coconut_is_data = True  #287 (line in Coconut source)
    __match_args__ = ('planeMinBound', 'planeMaxBound')  #287 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #287 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #287 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #287 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #287 (line in Coconut source)
    def __eq__(self, other):  #287 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #287 (line in Coconut source)
    def __hash__(self):  #287 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #287 (line in Coconut source)
    if not TYPE_CHECKING:  #287 (line in Coconut source)
        planeMinBound: Point  #287 (line in Coconut source)
        planeMaxBound: Point  #287 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #287 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #287 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #287 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #287 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #287 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (planeMinBound, planeMaxBound,) = _coconut.data_field_getters(2)  #287 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #287 (line in Coconut source)

    def __mappend__(self, other: PlaneBound) -> PlaneBound:  #293 (line in Coconut source)
        _coconut_match_to_0 = self, other  #294 (line in Coconut source)
        _coconut_match_check_5 = False  #294 (line in Coconut source)
        if TYPE_CHECKING:  #294 (line in Coconut source)
            _coconut_match_set_name_low1 = _coconut_sentinel  #294 (line in Coconut source)
            _coconut_match_set_name_high1 = _coconut_sentinel  #294 (line in Coconut source)
            _coconut_match_set_name_low2 = _coconut_sentinel  #294 (line in Coconut source)
            _coconut_match_set_name_high2 = _coconut_sentinel  #294 (line in Coconut source)
            low1 = _coconut_sentinel  #294 (line in Coconut source)
            high1 = _coconut_sentinel  #294 (line in Coconut source)
            low2 = _coconut_sentinel  #294 (line in Coconut source)
            high2 = _coconut_sentinel  #294 (line in Coconut source)
        if (not TYPE_CHECKING and (_coconut.isinstance(_coconut_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_to_0, _coconut.list)) or _coconut.isinstance(_coconut_match_to_0, _coconut.abc.Iterable)):  #294 (line in Coconut source)
            _coconut_match_temp_23 = _coconut.tuple(_coconut_match_to_0)  #294 (line in Coconut source)
            if _coconut.len(_coconut_match_temp_23) == 2:  #294 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_temp_23[0]  #294 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_temp_23[1]  #294 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_24, PlaneBound)) and (_coconut.isinstance(_coconut_match_temp_25, PlaneBound)):  #294 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_fields(_coconut_match_temp_24, PlaneBound, 'PlaneBound', 2)  # type: _coconut_matched_fields  #294 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_fields(_coconut_match_temp_25, PlaneBound, 'PlaneBound', 2)  # type: _coconut_matched_fields  #294 (line in Coconut source)
                    if (_coconut_match_temp_26 is not None) and (_coconut_match_temp_27 is not None):  #294 (line in Coconut source)
                        _coconut_match_set_name_low1 = _coconut_match_temp_26[0]  #294 (line in Coconut source)
                        _coconut_match_set_name_high1 = _coconut_match_temp_26[1]  #294 (line in Coconut source)
                        _coconut_match_set_name_low2 = _coconut_match_temp_27[0]  #294 (line in Coconut source)
                        _coconut_match_set_name_high2 = _coconut_match_temp_27[1]  #294 (line in Coconut source)
                        _coconut_match_check_5 = True  #294 (line in Coconut source)
        if _coconut_match_check_5:  #294 (line in Coconut source)
            low1 = _coconut_match_set_name_low1  #294 (line in Coconut source)
            high1 = _coconut_match_set_name_high1  #294 (line in Coconut source)
            low2 = _coconut_match_set_name_low2  #294 (line in Coconut source)
            high2 = _coconut_match_set_name_high2  #294 (line in Coconut source)
        if _coconut_match_check_5 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_to_0, _coconut.list)) and (not _coconut.isinstance(_coconut_match_to_0, _coconut.abc.Sequence) or _coconut.isinstance(_coconut_match_to_0, _coconut.str_like_types))):  #294 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'PlaneBound(low1, high1), PlaneBound(low2, high2) = self, other\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #294 (line in Coconut source)
        if _coconut_match_check_5 is False:  #294 (line in Coconut source)
            raise _coconut_MatchError('PlaneBound(low1, high1), PlaneBound(low2, high2) = self, other', _coconut_match_to_0)  #294 (line in Coconut source)

        return PlaneBound(  #295 (line in Coconut source)
            V2(min(low1.x, low2.x), min(low1.y, low2.y)),  #296 (line in Coconut source)
            V2(max(high1.x, high2.x), max(high1.y, high2.y)))  #297 (line in Coconut source)


    @classmethod  #300 (line in Coconut source)
    def __mempty__(cls) -> PlaneBound:  #301 (line in Coconut source)
        return PlaneBound(  #301 (line in Coconut source)
            V2(float("inf"), float("inf")), V2(float("-inf"), float("-inf")))  #302 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('planeMinBound', 'planeMaxBound'))  #301 (line in Coconut source)

def boundWidth(bound: PlaneBound) -> float:  #306 (line in Coconut source)
    """
    boundWidth :: PlaneBound -> Float
    """  #309 (line in Coconut source)
    return bound.planeMaxBound.x - bound.planeMinBound.x  #310 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(boundWidth)  #306 (line in Coconut source)


def boundHeight(bound: PlaneBound) -> float:  #313 (line in Coconut source)
    """
    boundHeight :: PlaneBound -> Float
    """  #316 (line in Coconut source)
    return bound.planeMaxBound.y - bound.planeMinBound.y  #317 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(boundHeight)  #313 (line in Coconut source)


@_coconut_tco  #320 (line in Coconut source)
def boundLowerLeftCorner(bound: PlaneBound) -> Point:  #320 (line in Coconut source)
    """
    boundLowerLeftCorner :: PlaneBound -> Point
    """  #323 (line in Coconut source)
    return _coconut_tail_call_of(V2)(bound.planeMinBound.x, bound.planeMaxBound.y)  #324 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(boundLowerLeftCorner)  #320 (line in Coconut source)


if TYPE_CHECKING:  #327 (line in Coconut source)
    @_coconut_tco  #327 (line in Coconut source)
    def planeBounds(x: T.Any) -> PlaneBound:  #327 (line in Coconut source)
        """
    planeBounds :: PlaneBoundable a => a -> PlaneBound
    -- of a point, a primitive, or anything that has a list of those
    """  #327 (line in Coconut source)

        _coconut_case_instance_3 = _coconut.instance_of(V2, _coconut.typing.cast(V2, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #333 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_3):  #333 (line in Coconut source)
            _coconut_case_x_5 = x  #333 (line in Coconut source)
            return PlaneBound(_coconut_case_x_5, _coconut_case_x_5)  #333 (line in Coconut source)
        _coconut_case_x_6 = x  #334 (line in Coconut source)
        if (hasattr)(_coconut_case_x_6, "__planeBounds__"):  #334 (line in Coconut source)
            return _coconut_case_x_6.__planeBounds__()  #334 (line in Coconut source)
        if _coconut.isinstance(x, Bezier):  #335 (line in Coconut source)
            p = x.bezierX0  #335 (line in Coconut source)
            q = x.bezierX1  #335 (line in Coconut source)
            r = x.bezierX2  #335 (line in Coconut source)
            return planeBounds(  #335 (line in Coconut source)
                CubicBezier(p, p + (q - p) * (2 / 3), r + (q - r) * (2 / 3), r))  #336 (line in Coconut source)
        _coconut_case_item_0 = x  #338 (line in Coconut source)
        if _coconut.bool():  #338 (line in Coconut source)
            curve = points = _coconut_sentinel  #338 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, CubicBezier)  #338 (line in Coconut source)
            ends = [points[0], points[-1]]  #339 (line in Coconut source)
            extremes = [  #340 (line in Coconut source)
                t for i in (0, 1) for t in _extremes(*(tuple(point)[i] for point in points))]  #341 (line in Coconut source)
            return planeBounds(ends + [_at(curve, t) for t in extremes])  #343 (line in Coconut source)
        _coconut_case_x_7 = _coconut_sentinel  #344 (line in Coconut source)
        if (hasattr)(_coconut_case_x_7, "__toPrimitives__") and not (isinstance)(_coconut_case_x_7, Primitive):  #345 (line in Coconut source)
            return planeBounds(_coconut_case_x_7.__toPrimitives__())  #346 (line in Coconut source)
        xs = _coconut_sentinel  #347 (line in Coconut source)
        return reduce(  #347 (line in Coconut source)
            lambda one, other: one.__mappend__(other),  #348 (line in Coconut source)
            map(planeBounds, xs),  #349 (line in Coconut source)
            PlaneBound.__mempty__())  #350 (line in Coconut source)


else:  #327 (line in Coconut source)
    @_coconut_tco  #327 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": 'PlaneBound'})  #331 (line in Coconut source)
    def planeBounds(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #327 (line in Coconut source)
        """
    planeBounds :: PlaneBoundable a => a -> PlaneBound
    -- of a point, a primitive, or anything that has a list of those
    """  #327 (line in Coconut source)
        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #327 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #327 (line in Coconut source)
        while True:  #327 (line in Coconut source)

            _coconut_match_check_6 = False  # type: _coconut.bool  #327 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #327 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #327 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #327 (line in Coconut source)
            if not _coconut_match_check_6:  #333 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #333 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #333 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #333 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_28, V2):  #333 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_28  #333 (line in Coconut source)
                        if not _coconut_match_kwargs:  #333 (line in Coconut source)
                            _coconut_match_check_6 = True  #333 (line in Coconut source)
                if _coconut_match_check_6:  #333 (line in Coconut source)
                    x = _coconut_match_set_name_x  #333 (line in Coconut source)

                    return PlaneBound(x, x)  #333 (line in Coconut source)

            if not _coconut_match_check_6:  #334 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #334 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #334 (line in Coconut source)
                    _coconut_match_temp_29 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #334 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_29  #334 (line in Coconut source)
                    if not _coconut_match_kwargs:  #334 (line in Coconut source)
                        _coconut_match_check_6 = True  #334 (line in Coconut source)
                if _coconut_match_check_6:  #334 (line in Coconut source)
                    x = _coconut_match_set_name_x  #334 (line in Coconut source)
                    if (hasattr)(x, "__planeBounds__"):  #334 (line in Coconut source)

                        return _coconut_tail_call_of(x.__planeBounds__)()  #334 (line in Coconut source)
                    else:  #334 (line in Coconut source)
                        _coconut_match_check_6 = False  #334 (line in Coconut source)

            if not _coconut_match_check_6:  #335 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #335 (line in Coconut source)
                if _coconut_match_args_len == 1:  #335 (line in Coconut source)
                    _coconut_match_temp_30 = _coconut_match_args[0]  #335 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_30, Bezier):  #335 (line in Coconut source)
                        _coconut_match_temp_31 = _coconut_match_temp_30 if _coconut_type(_coconut_match_temp_30) is Bezier and _coconut.len(_coconut_match_temp_30) == 3 else _coconut_match_data_fields(_coconut_match_temp_30, Bezier, 'Bezier', 3)  #335 (line in Coconut source)
                        if _coconut_match_temp_31 is not None:  #335 (line in Coconut source)
                            _coconut_match_set_name_p = _coconut_match_temp_31[0]  #335 (line in Coconut source)
                            _coconut_match_set_name_q = _coconut_match_temp_31[1]  #335 (line in Coconut source)
                            _coconut_match_set_name_r = _coconut_match_temp_31[2]  #335 (line in Coconut source)
                            if not _coconut_match_kwargs:  #335 (line in Coconut source)
                                _coconut_match_check_6 = True  #335 (line in Coconut source)
                if _coconut_match_check_6:  #335 (line in Coconut source)
                    p = _coconut_match_set_name_p  #335 (line in Coconut source)
                    q = _coconut_match_set_name_q  #335 (line in Coconut source)
                    r = _coconut_match_set_name_r  #335 (line in Coconut source)

                    try:  #335 (line in Coconut source)
                        _coconut_tre_check_0 = planeBounds is _coconut_recursive_func_0  #335 (line in Coconut source)
                    except _coconut.NameError:  #335 (line in Coconut source)
                        _coconut_tre_check_0 = False  #335 (line in Coconut source)
                    if _coconut_tre_check_0:  #335 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(  #335 (line in Coconut source)
                            CubicBezier(p, p + (q - p) * (2 / 3), r + (q - r) * (2 / 3), r))  #336 (line in Coconut source)
                        continue  #335 (line in Coconut source)
                    else:  #335 (line in Coconut source)
                        return _coconut_tail_call_of(planeBounds)(  #335 (line in Coconut source)
                            CubicBezier(p, p + (q - p) * (2 / 3), r + (q - r) * (2 / 3), r))  #336 (line in Coconut source)


            if not _coconut_match_check_6:  #338 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #338 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("curve" in _coconut_match_kwargs)):  #338 (line in Coconut source)
                    _coconut_match_temp_32 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("curve")  #338 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_32, CubicBezier):  #338 (line in Coconut source)
                        _coconut_match_set_name_curve = _coconut_match_temp_32  #338 (line in Coconut source)
                        _coconut_match_temp_33 = _coconut_match_data_fields(_coconut_match_temp_32, CubicBezier, 'CubicBezier', 0, star=True)  #338 (line in Coconut source)
                        if _coconut_match_temp_33 is not None:  #338 (line in Coconut source)
                            _coconut_match_set_name_points = _coconut_match_temp_33[0:]  #338 (line in Coconut source)
                            if not _coconut_match_kwargs:  #338 (line in Coconut source)
                                _coconut_match_check_6 = True  #338 (line in Coconut source)
                if _coconut_match_check_6:  #338 (line in Coconut source)
                    curve = _coconut_match_set_name_curve  #338 (line in Coconut source)
                    points = _coconut_match_set_name_points  #338 (line in Coconut source)

                    ends = [points[0], points[-1]]  #339 (line in Coconut source)
                    extremes = [  #340 (line in Coconut source)
                        t for i in (0, 1) for t in _extremes(*(tuple(point)[i] for point in points))]  #341 (line in Coconut source)
                    return _coconut_tail_call_of(planeBounds)(ends + [_at(curve, t) for t in extremes])  #343 (line in Coconut source)

            if not _coconut_match_check_6:  #344 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #344 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #344 (line in Coconut source)
                    _coconut_match_temp_34 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #344 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_34  #344 (line in Coconut source)
                    if not _coconut_match_kwargs:  #344 (line in Coconut source)
                        _coconut_match_check_6 = True  #344 (line in Coconut source)
                if _coconut_match_check_6:  #344 (line in Coconut source)
                    x = _coconut_match_set_name_x  #344 (line in Coconut source)
                    if (hasattr)(x, "__toPrimitives__") and not (isinstance)(x, Primitive):  #345 (line in Coconut source)

                        return _coconut_tail_call_of(planeBounds)(x.__toPrimitives__())  #346 (line in Coconut source)
                    else:  #345 (line in Coconut source)
                        _coconut_match_check_6 = False  #344 (line in Coconut source)

            if not _coconut_match_check_6:  #347 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #347 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("xs" in _coconut_match_kwargs)):  #347 (line in Coconut source)
                    _coconut_match_temp_35 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("xs")  #347 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_35  #347 (line in Coconut source)
                    if not _coconut_match_kwargs:  #347 (line in Coconut source)
                        _coconut_match_check_6 = True  #347 (line in Coconut source)
                if _coconut_match_check_6:  #347 (line in Coconut source)
                    xs = _coconut_match_set_name_xs  #347 (line in Coconut source)

                    return reduce(  #347 (line in Coconut source)
                        lambda one, other: one.__mappend__(other),  #348 (line in Coconut source)
                        map(planeBounds, xs),  #349 (line in Coconut source)
                        PlaneBound.__mempty__())  #350 (line in Coconut source)



            if _coconut_match_check_6 is False:  #327 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def planeBounds:', _coconut_match_args, _coconut_match_kwargs)  #327 (line in Coconut source)
            return None  #327 (line in Coconut source)

    _coconut_recursive_func_0 = planeBounds  #327 (line in Coconut source)



def _at(curve: CubicBezier, t: float) -> Point:  #354 (line in Coconut source)
    _coconut_match_to_1 = curve  #355 (line in Coconut source)
    _coconut_match_check_7 = False  #355 (line in Coconut source)
    if TYPE_CHECKING:  #355 (line in Coconut source)
        _coconut_match_set_name_p = _coconut_sentinel  #355 (line in Coconut source)
        _coconut_match_set_name_q = _coconut_sentinel  #355 (line in Coconut source)
        _coconut_match_set_name_r = _coconut_sentinel  #355 (line in Coconut source)
        _coconut_match_set_name_s = _coconut_sentinel  #355 (line in Coconut source)
        p = _coconut_sentinel  #355 (line in Coconut source)
        q = _coconut_sentinel  #355 (line in Coconut source)
        r = _coconut_sentinel  #355 (line in Coconut source)
        s = _coconut_sentinel  #355 (line in Coconut source)
    if _coconut.isinstance(_coconut_match_to_1, CubicBezier):  #355 (line in Coconut source)
        _coconut_match_temp_36 = _coconut_match_to_1 if _coconut_type(_coconut_match_to_1) is CubicBezier and _coconut.len(_coconut_match_to_1) == 4 else _coconut_match_data_fields(_coconut_match_to_1, CubicBezier, 'CubicBezier', 4)  #355 (line in Coconut source)
        if _coconut_match_temp_36 is not None:  #355 (line in Coconut source)
            _coconut_match_set_name_p = _coconut_match_temp_36[0]  #355 (line in Coconut source)
            _coconut_match_set_name_q = _coconut_match_temp_36[1]  #355 (line in Coconut source)
            _coconut_match_set_name_r = _coconut_match_temp_36[2]  #355 (line in Coconut source)
            _coconut_match_set_name_s = _coconut_match_temp_36[3]  #355 (line in Coconut source)
            _coconut_match_check_7 = True  #355 (line in Coconut source)
    if _coconut_match_check_7:  #355 (line in Coconut source)
        p = _coconut_match_set_name_p  #355 (line in Coconut source)
        q = _coconut_match_set_name_q  #355 (line in Coconut source)
        r = _coconut_match_set_name_r  #355 (line in Coconut source)
        s = _coconut_match_set_name_s  #355 (line in Coconut source)
    if _coconut_match_check_7 is False:  #355 (line in Coconut source)
        raise _coconut_MatchError('CubicBezier(p, q, r, s) = curve', _coconut_match_to_1)  #355 (line in Coconut source)
    elif TYPE_CHECKING:  #355 (line in Coconut source)
        try: assert _coconut.isinstance(curve, CubicBezier)  #355 (line in Coconut source)
        finally: pass  #355 (line in Coconut source)

    return (  #356 (line in Coconut source)
        p * (1 - t)**3  #357 (line in Coconut source)
        + q * (3 * t * (1 - t)**2)  #358 (line in Coconut source)
        + r * (3 * t**2 * (1 - t))  #359 (line in Coconut source)
        + s * t**3)  #360 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_at)  #354 (line in Coconut source)


def _extremes(p: float, q: float, r: float, s: float) -> T.List[float]:  #364 (line in Coconut source)
    """When a coordinate of a curve turns around."""  #365 (line in Coconut source)
    a, b, c = s - 3 * r + 3 * q - p, 2 * (r - 2 * q + p), q - p  #366 (line in Coconut source)
    under = b**2 - 4 * a * c  #367 (line in Coconut source)
    roots = (  #368 (line in Coconut source)
        [] if under < 0  #369 (line in Coconut source)
        else ([-c / b,] if b else []) if abs(a) < 1e-9  #370 (line in Coconut source)
        else [(-b + sign * under**0.5) / (2 * a) for sign in (-1, 1)])  #371 (line in Coconut source)
    return [t for t in roots if 0 < t < 1]  #373 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_extremes)  #364 (line in Coconut source)


__all__ = [  #376 (line in Coconut source)
    "Point",  #377 (line in Coconut source)
    "Vector",  #378 (line in Coconut source)
    "Primitive",  #379 (line in Coconut source)
    "Line",  #380 (line in Coconut source)
    "Bezier",  #381 (line in Coconut source)
    "CubicBezier",  #382 (line in Coconut source)
    "PathCommand",  #383 (line in Coconut source)
    "PathLineTo",  #384 (line in Coconut source)
    "PathQuadraticBezierCurveTo",  #385 (line in Coconut source)
    "PathCubicBezierCurveTo",  #386 (line in Coconut source)
    "Path",  #387 (line in Coconut source)
    "Cap",  #388 (line in Coconut source)
    "CapStraight",  #389 (line in Coconut source)
    "CapRound",  #390 (line in Coconut source)
    "Join",  #391 (line in Coconut source)
    "JoinRound",  #392 (line in Coconut source)
    "JoinMiter",  #393 (line in Coconut source)
    "FillMethod",  #394 (line in Coconut source)
    "FillWinding",  #395 (line in Coconut source)
    "FillEvenOdd",  #396 (line in Coconut source)
    "Sampler",  #397 (line in Coconut source)
    "SamplerPad",  #398 (line in Coconut source)
    "SamplerRepeat",  #399 (line in Coconut source)
    "SamplerReflect",  #400 (line in Coconut source)
    "DashPattern",  #401 (line in Coconut source)
    "StrokeWidth",  #402 (line in Coconut source)
    "Shape",  #403 (line in Coconut source)
    "toPrimitives",  #404 (line in Coconut source)
    "listToPrims",  #405 (line in Coconut source)
    "toPrim",  #406 (line in Coconut source)
    "pathToPrimitives",  #407 (line in Coconut source)
    "transform",  #408 (line in Coconut source)
    "transformM",  #409 (line in Coconut source)
    "pointsOf",  #410 (line in Coconut source)
    "foldPoints",  #411 (line in Coconut source)
    "firstPointOf",  #412 (line in Coconut source)
    "lastPointOf",  #413 (line in Coconut source)
    "firstTangeantOf",  #414 (line in Coconut source)
    "lastTangeantOf",  #415 (line in Coconut source)
    "lineFromPath",  #416 (line in Coconut source)
    "bezierFromPath",  #417 (line in Coconut source)
    "cubicBezierFromPath",  #418 (line in Coconut source)
    "PlaneBound",  #419 (line in Coconut source)
    "boundWidth",  #420 (line in Coconut source)
    "boundHeight",  #421 (line in Coconut source)
    "boundLowerLeftCorner",  #422 (line in Coconut source)
    "planeBounds"]  #423 (line in Coconut source)
