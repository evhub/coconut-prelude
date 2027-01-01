#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x2fcc69ae

# Compiled with Coconut version 3.4.0-post_dev140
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
    _coconut_header_info = ('3.4.0-post_dev140', '39', True)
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
if TYPE_CHECKING:
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, py_isinstance, py_issubclass, MatchError, CoconutWarning, MYPY, enumerate, filter, isinstance, issubclass, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
else:
    from __coconut__ import *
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



if TYPE_CHECKING:  #9 (line in Coconut source)
    import typing as T  #9 (line in Coconut source)
else:  #9 (line in Coconut source)
    try:  #9 (line in Coconut source)
        T = _coconut.typing  #9 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #9 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #9 (line in Coconut source)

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

    def __toPrimitives__(self: Primitive) -> T.List[Primitive]:  # pyright: ignore[reportGeneralTypeIssues]  #39 (line in Coconut source)
        return [self,]  #39 (line in Coconut source)


    def __points__(self: Primitive) -> T.List[Point]:  # pyright: ignore[reportGeneralTypeIssues]  #41 (line in Coconut source)
        return list(tuple(self))  #41 (line in Coconut source)


    @_coconut_tco  #43 (line in Coconut source)
    def __withPoints__(self: Primitive, points: _coconut.typing.Sequence[Point]) -> Primitive:  # pyright: ignore[reportGeneralTypeIssues]  #43 (line in Coconut source)
        return _coconut_tail_call_of(type(self))(*points)  #43 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #22 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Primitive = _coconut.class_named(_coconut_py_str('Primitive'))(_coconut_union_Primitive)  #22 (line in Coconut source)
class Line(_coconut_union_Primitive, _coconut.NamedTuple("Line", [("lineX0", 'Point'), ("lineX1", 'Point')]), _coconut.union_variant):  #28 (line in Coconut source)
    __slots__ = ()  #28 (line in Coconut source)
    _coconut_is_data = True  #28 (line in Coconut source)
    __match_args__ = ('lineX0', 'lineX1')  #28 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #28 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #28 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #28 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #28 (line in Coconut source)
    def __eq__(self, other):  #28 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #28 (line in Coconut source)
    def __hash__(self):  #28 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #28 (line in Coconut source)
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
class Bezier(_coconut_union_Primitive, _coconut.NamedTuple("Bezier", [("bezierX0", 'Point'), ("bezierX1", 'Point'), ("bezierX2", 'Point')]), _coconut.union_variant):  #29 (line in Coconut source)
    __slots__ = ()  #29 (line in Coconut source)
    _coconut_is_data = True  #29 (line in Coconut source)
    __match_args__ = ('bezierX0', 'bezierX1', 'bezierX2')  #29 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #29 (line in Coconut source)
    def __eq__(self, other):  #29 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #29 (line in Coconut source)
    def __hash__(self):  #29 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #29 (line in Coconut source)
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

class CubicBezier(_coconut_union_Primitive, _coconut.NamedTuple("CubicBezier", [("cBezierX0", 'Point'), ("cBezierX1", 'Point'), ("cBezierX2", 'Point'), ("cBezierX3", 'Point')]), _coconut.union_variant):  #31 (line in Coconut source)
    __slots__ = ()  #31 (line in Coconut source)
    _coconut_is_data = True  #31 (line in Coconut source)
    __match_args__ = ('cBezierX0', 'cBezierX1', 'cBezierX2', 'cBezierX3')  #31 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #31 (line in Coconut source)
    def __eq__(self, other):  #31 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #31 (line in Coconut source)
    def __hash__(self):  #31 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #31 (line in Coconut source)
    if not TYPE_CHECKING:  #31 (line in Coconut source)
        cBezierX0: Point  #31 (line in Coconut source)
        cBezierX1: Point  #31 (line in Coconut source)
        cBezierX2: Point  #31 (line in Coconut source)
        cBezierX3: Point  #31 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #31 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #31 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #31 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #31 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #31 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (cBezierX0, cBezierX1, cBezierX2, cBezierX3,) = _coconut.data_field_getters(4)  #31 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #31 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('cBezierX0', 'cBezierX1', 'cBezierX2', 'cBezierX3'))  #31 (line in Coconut source)

if TYPE_CHECKING:  #22 (line in Coconut source)
    Primitive: _coconut.typing.TypeAlias = Line | Bezier | CubicBezier  #22 (line in Coconut source)
else:  #22 (line in Coconut source)
    _coconut_union_Primitive.__union_variants__ = (Line, Bezier, CubicBezier)  #22 (line in Coconut source)
    _coconut_union_Primitive.__union__ = _coconut_union_Primitive  #22 (line in Coconut source)
    Primitive = _coconut_union_Primitive  #22 (line in Coconut source)

class _coconut_union_PathCommand(_coconut.union_base):  #46 (line in Coconut source)
    """
    data PathCommand
        = PathLineTo Point
        | PathQuadraticBezierCurveTo Point Point
        | PathCubicBezierCurveTo Point Point Point
    -- what a path does from where it is
    """  #53 (line in Coconut source)
    __slots__ = ()  #46 (line in Coconut source)
    if TYPE_CHECKING:  #46 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[PathLineTo], _coconut.typing.Type[PathQuadraticBezierCurveTo], _coconut.typing.Type[PathCubicBezierCurveTo]], ...]]'  #46 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_PathCommand]]'  #46 (line in Coconut source)
    else:  #46 (line in Coconut source)
        _coconut_union_variants = ('PathLineTo', 'PathQuadraticBezierCurveTo', 'PathCubicBezierCurveTo')  #46 (line in Coconut source)

    def __points__(self: PathCommand) -> T.List[Point]:  # pyright: ignore[reportGeneralTypeIssues]  #59 (line in Coconut source)
        return list(tuple(self))  #59 (line in Coconut source)


    @_coconut_tco  #61 (line in Coconut source)
    def __withPoints__(self: PathCommand, points: _coconut.typing.Sequence[Point]) -> PathCommand:  # pyright: ignore[reportGeneralTypeIssues]  #61 (line in Coconut source)
        return _coconut_tail_call_of(type(self))(*points)  #61 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #46 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_PathCommand = _coconut.class_named(_coconut_py_str('PathCommand'))(_coconut_union_PathCommand)  #46 (line in Coconut source)
class PathLineTo(_coconut_union_PathCommand, _coconut.NamedTuple("PathLineTo", [("to", 'Point')]), _coconut.union_variant):  #54 (line in Coconut source)
    __slots__ = ()  #54 (line in Coconut source)
    _coconut_is_data = True  #54 (line in Coconut source)
    __match_args__ = ('to',)  #54 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #54 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #54 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #54 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #54 (line in Coconut source)
    def __eq__(self, other):  #54 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #54 (line in Coconut source)
    def __hash__(self):  #54 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #54 (line in Coconut source)
    if not TYPE_CHECKING:  #54 (line in Coconut source)
        to: Point  #54 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #54 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #54 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #54 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #54 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #54 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (to,) = _coconut.data_field_getters(1)  #54 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #54 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('to',))  #54 (line in Coconut source)
class PathQuadraticBezierCurveTo(_coconut_union_PathCommand, _coconut.NamedTuple("PathQuadraticBezierCurveTo", [("control", 'Point'), ("to", 'Point')]), _coconut.union_variant):  #55 (line in Coconut source)
    __slots__ = ()  #55 (line in Coconut source)
    _coconut_is_data = True  #55 (line in Coconut source)
    __match_args__ = ('control', 'to')  #55 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #55 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #55 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #55 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #55 (line in Coconut source)
    def __eq__(self, other):  #55 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #55 (line in Coconut source)
    def __hash__(self):  #55 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #55 (line in Coconut source)
    if not TYPE_CHECKING:  #55 (line in Coconut source)
        control: Point  #55 (line in Coconut source)
        to: Point  #55 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #55 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #55 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #55 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #55 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #55 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (control, to,) = _coconut.data_field_getters(2)  #55 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #55 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('control', 'to'))  #55 (line in Coconut source)
class PathCubicBezierCurveTo(_coconut_union_PathCommand, _coconut.NamedTuple("PathCubicBezierCurveTo", [("control1", 'Point'), ("control2", 'Point'), ("to", 'Point')]), _coconut.union_variant):  #56 (line in Coconut source)
    __slots__ = ()  #56 (line in Coconut source)
    _coconut_is_data = True  #56 (line in Coconut source)
    __match_args__ = ('control1', 'control2', 'to')  #56 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #56 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #56 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #56 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #56 (line in Coconut source)
    def __eq__(self, other):  #56 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #56 (line in Coconut source)
    def __hash__(self):  #56 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #56 (line in Coconut source)
    if not TYPE_CHECKING:  #56 (line in Coconut source)
        control1: Point  #56 (line in Coconut source)
        control2: Point  #56 (line in Coconut source)
        to: Point  #56 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #56 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #56 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #56 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #56 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #56 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (control1, control2, to,) = _coconut.data_field_getters(3)  #56 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #56 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('control1', 'control2', 'to'))  #56 (line in Coconut source)

if TYPE_CHECKING:  #46 (line in Coconut source)
    PathCommand: _coconut.typing.TypeAlias = PathLineTo | PathQuadraticBezierCurveTo | PathCubicBezierCurveTo  #46 (line in Coconut source)
else:  #46 (line in Coconut source)
    _coconut_union_PathCommand.__union_variants__ = (PathLineTo, PathQuadraticBezierCurveTo, PathCubicBezierCurveTo)  #46 (line in Coconut source)
    _coconut_union_PathCommand.__union__ = _coconut_union_PathCommand  #46 (line in Coconut source)
    PathCommand = _coconut_union_PathCommand  #46 (line in Coconut source)

class Path(_coconut.NamedTuple("Path", [("pathOriginPoint", 'Point'), ("pathClose", 'bool'), ("pathCommand", '_coconut.typing.Sequence[PathCommand]')])):  #64 (line in Coconut source)
    """data Path = Path {_pathOriginPoint :: Point, _pathClose :: Bool, _pathCommand :: [PathCommand]}"""  #65 (line in Coconut source)

    __slots__ = ()  #64 (line in Coconut source)
    _coconut_is_data = True  #64 (line in Coconut source)
    __match_args__ = ('pathOriginPoint', 'pathClose', 'pathCommand')  #64 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #64 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #64 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #64 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #64 (line in Coconut source)
    def __eq__(self, other):  #64 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #64 (line in Coconut source)
    def __hash__(self):  #64 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #64 (line in Coconut source)
    if not TYPE_CHECKING:  #64 (line in Coconut source)
        pathOriginPoint: Point  #64 (line in Coconut source)
        pathClose: bool  #64 (line in Coconut source)
        pathCommand: _coconut.typing.Sequence[PathCommand]  #64 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #64 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #64 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #64 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #64 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #64 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (pathOriginPoint, pathClose, pathCommand,) = _coconut.data_field_getters(3)  #64 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #64 (line in Coconut source)

    @_coconut_tco  #67 (line in Coconut source)
    def __toPrimitives__(self) -> T.List[Primitive]:  #67 (line in Coconut source)
        return _coconut_tail_call_of(pathToPrimitives)(self)  #67 (line in Coconut source)


    def __points__(self) -> T.List[Point]:  #69 (line in Coconut source)
        return [  #70 (line in Coconut source)
            self.pathOriginPoint,  #71 (line in Coconut source)
            *(point for command in self.pathCommand for point in tuple(command))]  #72 (line in Coconut source)


    def __withPoints__(self, points: _coconut.typing.Sequence[Point]) -> Path:  #75 (line in Coconut source)
        # (each command takes as many of the points as it has)
        ends = (  #77 (line in Coconut source)
            (list)(scan((_coconut.operator.add), (len(tuple(command)) for command in self.pathCommand), 1)))  #78 (line in Coconut source)
        commands = [  #80 (line in Coconut source)
            type(command)(*points[start:end])  #81 (line in Coconut source)
            for command, start, end in zip(self.pathCommand, ends, ends[1:])]  #82 (line in Coconut source)
        return Path(points[0], self.pathClose, commands)  #84 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('pathOriginPoint', 'pathClose', 'pathCommand'))  #84 (line in Coconut source)

class _coconut_union_Cap(_coconut.union_base):  #87 (line in Coconut source)
    """
    data Cap = CapStraight Float | CapRound
    -- how a line ends. A CapStraight goes on for that many times half of the
    --  line's width
    """  #92 (line in Coconut source)
    __slots__ = ()  #87 (line in Coconut source)
    if TYPE_CHECKING:  #87 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[CapStraight], _coconut.typing.Type[CapRound]], ...]]'  #87 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Cap]]'  #87 (line in Coconut source)
    else:  #87 (line in Coconut source)
        _coconut_union_variants = ('CapStraight', 'CapRound')  #87 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Cap = _coconut.class_named(_coconut_py_str('Cap'))(_coconut_union_Cap)  #87 (line in Coconut source)
class CapStraight(_coconut_union_Cap, _coconut.NamedTuple("CapStraight", [("length", 'float')]), _coconut.union_variant):  #93 (line in Coconut source)
    __slots__ = ()  #93 (line in Coconut source)
    _coconut_is_data = True  #93 (line in Coconut source)
    __match_args__ = ('length',)  #93 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #93 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #93 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #93 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #93 (line in Coconut source)
    def __eq__(self, other):  #93 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #93 (line in Coconut source)
    def __hash__(self):  #93 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #93 (line in Coconut source)
    if not TYPE_CHECKING:  #93 (line in Coconut source)
        length: float  #93 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #93 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #93 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #93 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #93 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #93 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (length,) = _coconut.data_field_getters(1)  #93 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #93 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('length',))  #93 (line in Coconut source)
class CapRound(_coconut_union_Cap, _coconut.collections.namedtuple("CapRound", ()), _coconut.union_variant):  #94 (line in Coconut source)
    __slots__ = ()  #94 (line in Coconut source)
    _coconut_is_data = True  #94 (line in Coconut source)
    __match_args__ = ()  #94 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #94 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #94 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #94 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #94 (line in Coconut source)
    def __eq__(self, other):  #94 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #94 (line in Coconut source)
    def __hash__(self):  #94 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #94 (line in Coconut source)
    if not TYPE_CHECKING:  #94 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #94 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #94 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #94 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #94 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #94 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #94 (line in Coconut source)



if TYPE_CHECKING:  #87 (line in Coconut source)
    Cap: _coconut.typing.TypeAlias = CapStraight | CapRound  #87 (line in Coconut source)
else:  #87 (line in Coconut source)
    _coconut_union_Cap.__union_variants__ = (CapStraight, CapRound)  #87 (line in Coconut source)
    _coconut_union_Cap.__union__ = _coconut_union_Cap  #87 (line in Coconut source)
    Cap = _coconut_union_Cap  #87 (line in Coconut source)

class _coconut_union_Join(_coconut.union_base):  #97 (line in Coconut source)
    """
    data Join = JoinRound | JoinMiter Float
    -- what's at a corner. A JoinMiter is a point, unless it would be too long:
    --  JoinMiter 0 always is one, and JoinMiter 1 never is
    """  #102 (line in Coconut source)
    __slots__ = ()  #97 (line in Coconut source)
    if TYPE_CHECKING:  #97 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[JoinRound], _coconut.typing.Type[JoinMiter]], ...]]'  #97 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Join]]'  #97 (line in Coconut source)
    else:  #97 (line in Coconut source)
        _coconut_union_variants = ('JoinRound', 'JoinMiter')  #97 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Join = _coconut.class_named(_coconut_py_str('Join'))(_coconut_union_Join)  #97 (line in Coconut source)
class JoinRound(_coconut_union_Join, _coconut.collections.namedtuple("JoinRound", ()), _coconut.union_variant):  #103 (line in Coconut source)
    __slots__ = ()  #103 (line in Coconut source)
    _coconut_is_data = True  #103 (line in Coconut source)
    __match_args__ = ()  #103 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #103 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #103 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #103 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #103 (line in Coconut source)
    def __eq__(self, other):  #103 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #103 (line in Coconut source)
    def __hash__(self):  #103 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #103 (line in Coconut source)
    if not TYPE_CHECKING:  #103 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #103 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #103 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #103 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #103 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #103 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #103 (line in Coconut source)

class JoinMiter(_coconut_union_Join, _coconut.NamedTuple("JoinMiter", [("limit", 'float')]), _coconut.union_variant):  #104 (line in Coconut source)
    __slots__ = ()  #104 (line in Coconut source)
    _coconut_is_data = True  #104 (line in Coconut source)
    __match_args__ = ('limit',)  #104 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #104 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #104 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #104 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #104 (line in Coconut source)
    def __eq__(self, other):  #104 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #104 (line in Coconut source)
    def __hash__(self):  #104 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #104 (line in Coconut source)
    if not TYPE_CHECKING:  #104 (line in Coconut source)
        limit: float  #104 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #104 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #104 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #104 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #104 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #104 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (limit,) = _coconut.data_field_getters(1)  #104 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #104 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('limit',))  #104 (line in Coconut source)


if TYPE_CHECKING:  #97 (line in Coconut source)
    Join: _coconut.typing.TypeAlias = JoinRound | JoinMiter  #97 (line in Coconut source)
else:  #97 (line in Coconut source)
    _coconut_union_Join.__union_variants__ = (JoinRound, JoinMiter)  #97 (line in Coconut source)
    _coconut_union_Join.__union__ = _coconut_union_Join  #97 (line in Coconut source)
    Join = _coconut_union_Join  #97 (line in Coconut source)

@deriving(Enum, Bounded)  #107 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('FillMethod'))  #108 (line in Coconut source)
class _coconut_union_FillMethod(_coconut.union_base):  #108 (line in Coconut source)
    """
    data FillMethod = FillWinding | FillEvenOdd
    -- what's inside of a shape that crosses itself: everything that it goes
    --  around, or what's crossed into an odd number of times
    """  #113 (line in Coconut source)
    __slots__ = ()  #108 (line in Coconut source)
    if TYPE_CHECKING:  #108 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[FillWinding], _coconut.typing.Type[FillEvenOdd]], ...]]'  #108 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_FillMethod]]'  #108 (line in Coconut source)
    else:  #108 (line in Coconut source)
        _coconut_union_variants = ('FillWinding', 'FillEvenOdd')  #108 (line in Coconut source)
class FillWinding(_coconut_union_FillMethod, _coconut.collections.namedtuple("FillWinding", ()), _coconut.union_variant):  #114 (line in Coconut source)
    __slots__ = ()  #114 (line in Coconut source)
    _coconut_is_data = True  #114 (line in Coconut source)
    __match_args__ = ()  #114 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #114 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #114 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #114 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #114 (line in Coconut source)
    def __eq__(self, other):  #114 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #114 (line in Coconut source)
    def __hash__(self):  #114 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #114 (line in Coconut source)
    if not TYPE_CHECKING:  #114 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #114 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #114 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #114 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #114 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #114 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #114 (line in Coconut source)

class FillEvenOdd(_coconut_union_FillMethod, _coconut.collections.namedtuple("FillEvenOdd", ()), _coconut.union_variant):  #115 (line in Coconut source)
    __slots__ = ()  #115 (line in Coconut source)
    _coconut_is_data = True  #115 (line in Coconut source)
    __match_args__ = ()  #115 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #115 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #115 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #115 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #115 (line in Coconut source)
    def __eq__(self, other):  #115 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #115 (line in Coconut source)
    def __hash__(self):  #115 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #115 (line in Coconut source)
    if not TYPE_CHECKING:  #115 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #115 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #115 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #115 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #115 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #115 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #115 (line in Coconut source)



if TYPE_CHECKING:  #108 (line in Coconut source)
    FillMethod: _coconut.typing.TypeAlias = FillWinding | FillEvenOdd  #108 (line in Coconut source)
else:  #108 (line in Coconut source)
    _coconut_union_FillMethod.__union_variants__ = (FillWinding, FillEvenOdd)  #108 (line in Coconut source)
    _coconut_union_FillMethod.__union__ = _coconut_union_FillMethod  #108 (line in Coconut source)
    FillMethod = _coconut_union_FillMethod  #108 (line in Coconut source)

@deriving(Enum, Bounded)  #118 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('Sampler'))  #119 (line in Coconut source)
class _coconut_union_Sampler(_coconut.union_base):  #119 (line in Coconut source)
    """
    data SamplerRepeat = SamplerPad | SamplerRepeat | SamplerReflect
    -- what's outside of a texture: its edge, the texture again, or its reflection
    """  #123 (line in Coconut source)
    __slots__ = ()  #119 (line in Coconut source)
    if TYPE_CHECKING:  #119 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[SamplerPad], _coconut.typing.Type[SamplerRepeat], _coconut.typing.Type[SamplerReflect]], ...]]'  #119 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Sampler]]'  #119 (line in Coconut source)
    else:  #119 (line in Coconut source)
        _coconut_union_variants = ('SamplerPad', 'SamplerRepeat', 'SamplerReflect')  #119 (line in Coconut source)
class SamplerPad(_coconut_union_Sampler, _coconut.collections.namedtuple("SamplerPad", ()), _coconut.union_variant):  #124 (line in Coconut source)
    __slots__ = ()  #124 (line in Coconut source)
    _coconut_is_data = True  #124 (line in Coconut source)
    __match_args__ = ()  #124 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #124 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #124 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #124 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #124 (line in Coconut source)
    def __eq__(self, other):  #124 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #124 (line in Coconut source)
    def __hash__(self):  #124 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #124 (line in Coconut source)
    if not TYPE_CHECKING:  #124 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #124 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #124 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #124 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #124 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #124 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #124 (line in Coconut source)

class SamplerRepeat(_coconut_union_Sampler, _coconut.collections.namedtuple("SamplerRepeat", ()), _coconut.union_variant):  #125 (line in Coconut source)
    __slots__ = ()  #125 (line in Coconut source)
    _coconut_is_data = True  #125 (line in Coconut source)
    __match_args__ = ()  #125 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #125 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #125 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #125 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #125 (line in Coconut source)
    def __eq__(self, other):  #125 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #125 (line in Coconut source)
    def __hash__(self):  #125 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #125 (line in Coconut source)
    if not TYPE_CHECKING:  #125 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #125 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #125 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #125 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #125 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #125 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #125 (line in Coconut source)

class SamplerReflect(_coconut_union_Sampler, _coconut.collections.namedtuple("SamplerReflect", ()), _coconut.union_variant):  #126 (line in Coconut source)
    __slots__ = ()  #126 (line in Coconut source)
    _coconut_is_data = True  #126 (line in Coconut source)
    __match_args__ = ()  #126 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #126 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #126 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #126 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #126 (line in Coconut source)
    def __eq__(self, other):  #126 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #126 (line in Coconut source)
    def __hash__(self):  #126 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #126 (line in Coconut source)
    if not TYPE_CHECKING:  #126 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #126 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #126 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #126 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #126 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #126 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #126 (line in Coconut source)



#: type DashPattern = [Float]
#: -- the lengths of dashes and the gaps between them, by turns
if TYPE_CHECKING:  #119 (line in Coconut source)
    Sampler: _coconut.typing.TypeAlias = SamplerPad | SamplerRepeat | SamplerReflect  #119 (line in Coconut source)
else:  #119 (line in Coconut source)
    _coconut_union_Sampler.__union_variants__ = (SamplerPad, SamplerRepeat, SamplerReflect)  #119 (line in Coconut source)
    _coconut_union_Sampler.__union__ = _coconut_union_Sampler  #119 (line in Coconut source)
    Sampler = _coconut_union_Sampler  #119 (line in Coconut source)

if TYPE_CHECKING:  #131 (line in Coconut source)
    DashPattern = _coconut.TypeAliasType("DashPattern", '_coconut.typing.Sequence[float]')  # type: _coconut.typing.TypeAlias  #131 (line in Coconut source)
else:  #131 (line in Coconut source)
    DashPattern = _coconut_type_alias('DashPattern', '_coconut.typing.Sequence[float]', _coconut.globals())  #131 (line in Coconut source)

#: type StrokeWidth = Float
if TYPE_CHECKING:  #133 (line in Coconut source)
    StrokeWidth = _coconut.TypeAliasType("StrokeWidth", 'float')  # type: _coconut.typing.TypeAlias  #133 (line in Coconut source)
else:  #133 (line in Coconut source)
    StrokeWidth = _coconut_type_alias('StrokeWidth', 'float', _coconut.globals())  #133 (line in Coconut source)


# (anything that toPrimitives takes)
if TYPE_CHECKING:  #136 (line in Coconut source)
    Shape = _coconut.TypeAliasType("Shape", 'T.Any')  # type: _coconut.typing.TypeAlias  #136 (line in Coconut source)
else:  #136 (line in Coconut source)
    Shape = _coconut_type_alias('Shape', 'T.Any', _coconut.globals())  #136 (line in Coconut source)



if TYPE_CHECKING:  #139 (line in Coconut source)
    @_coconut_tco  #139 (line in Coconut source)
    def toPrimitives(shape: Shape) -> T.List[Primitive]:  #139 (line in Coconut source)
        """
    toPrimitives :: Geometry a => a -> [Primitive]
    """  #139 (line in Coconut source)

        if (hasattr)(shape, "__toPrimitives__"):  #144 (line in Coconut source)
            return shape.__toPrimitives__()  #144 (line in Coconut source)
        shapes = _coconut_sentinel  #145 (line in Coconut source)
        return [prim for shape in shapes for prim in toPrimitives(shape)]  #145 (line in Coconut source)


#: listToPrims :: (Geometry a, Foldable f) => f a -> [Primitive]
else:  #139 (line in Coconut source)
    @_coconut_tco  #139 (line in Coconut source)
    @_coconut_match_params('0 shape', {"shape": 'Shape', "return": 'T.List[Primitive]'})  #139 (line in Coconut source)
    def toPrimitives(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #139 (line in Coconut source)
        """
    toPrimitives :: Geometry a => a -> [Primitive]
    """  #139 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #139 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #139 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #139 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #139 (line in Coconut source)
        if not _coconut_match_check_0:  #144 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #144 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("shape" in _coconut_match_kwargs)):  #144 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("shape")  #144 (line in Coconut source)
                _coconut_match_set_name_shape = _coconut_match_temp_0  #144 (line in Coconut source)
                if not _coconut_match_kwargs:  #144 (line in Coconut source)
                    _coconut_match_check_0 = True  #144 (line in Coconut source)
            if _coconut_match_check_0:  #144 (line in Coconut source)
                shape = _coconut_match_set_name_shape  #144 (line in Coconut source)
                if (hasattr)(shape, "__toPrimitives__"):  #144 (line in Coconut source)

                    return _coconut_tail_call_of(shape.__toPrimitives__)()  #144 (line in Coconut source)
                else:  #144 (line in Coconut source)
                    _coconut_match_check_0 = False  #144 (line in Coconut source)

        if not _coconut_match_check_0:  #145 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #145 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("shapes" in _coconut_match_kwargs)):  #145 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("shapes")  #145 (line in Coconut source)
                _coconut_match_set_name_shapes = _coconut_match_temp_1  #145 (line in Coconut source)
                if not _coconut_match_kwargs:  #145 (line in Coconut source)
                    _coconut_match_check_0 = True  #145 (line in Coconut source)
            if _coconut_match_check_0:  #145 (line in Coconut source)
                shapes = _coconut_match_set_name_shapes  #145 (line in Coconut source)

                return [prim for shape in shapes for prim in toPrimitives(shape)]  #145 (line in Coconut source)




        if _coconut_match_check_0 is False:  #139 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def toPrimitives', _coconut_match_args, _coconut_match_kwargs)  #139 (line in Coconut source)




listToPrims = toPrimitives  #149 (line in Coconut source)


def toPrim(prim: Primitive) -> Primitive:  #152 (line in Coconut source)
    """
    toPrim :: Primitivable a => a -> Primitive
    """  #155 (line in Coconut source)
    return prim  #156 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toPrim)  #152 (line in Coconut source)


def pathToPrimitives(path: Path) -> T.List[Primitive]:  #159 (line in Coconut source)
    """
    pathToPrimitives :: Path -> [Primitive]
    """  #162 (line in Coconut source)
    places = [path.pathOriginPoint, *(command.to for command in path.pathCommand)]  #163 (line in Coconut source)
    drawn = [_from(place, command) for place, command in zip(places, path.pathCommand)]  #164 (line in Coconut source)
    return (  #165 (line in Coconut source)
        [*drawn, Line(places[-1], places[0])]  #166 (line in Coconut source)
        if path.pathClose and places[-1] != places[0]  #167 (line in Coconut source)
        else drawn)  #168 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pathToPrimitives)  #159 (line in Coconut source)


if TYPE_CHECKING:  #172 (line in Coconut source)
    def _from(place: Point, command: PathCommand) -> Primitive:  #172 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #172 (line in Coconut source)
            if _coconut.isinstance(command, PathLineTo) or _coconut.isinstance(command, PathQuadraticBezierCurveTo) or _coconut.isinstance(command, PathCubicBezierCurveTo):  #172 (line in Coconut source)
                pass  #172 (line in Coconut source)
            else:  #172 (line in Coconut source)
                _coconut.match_must_be_total(command)  #172 (line in Coconut source)
        if _coconut.isinstance(command, PathLineTo):  #174 (line in Coconut source)
            _coconut_case_to_0 = command.to  #174 (line in Coconut source)
            return Line(place, _coconut_case_to_0)  #174 (line in Coconut source)
        if _coconut.isinstance(command, PathQuadraticBezierCurveTo):  #175 (line in Coconut source)
            control = command.control  #175 (line in Coconut source)
            _coconut_case_to_1 = command.to  #175 (line in Coconut source)
            return Bezier(place, control, _coconut_case_to_1)  #175 (line in Coconut source)
        if _coconut.isinstance(command, PathCubicBezierCurveTo):  #178 (line in Coconut source)
            control1 = command.control1  #178 (line in Coconut source)
            control2 = command.control2  #178 (line in Coconut source)
            _coconut_case_to_2 = command.to  #179 (line in Coconut source)
            return CubicBezier(place, control1, control2, _coconut_case_to_2)  #179 (line in Coconut source)


        # Points:


        raise _coconut.NotImplementedError  #172 (line in Coconut source)
else:  #172 (line in Coconut source)
    @_coconut_match_params('2 place, command', {"place": 'Point', "command": 'PathCommand', "return": 'Primitive'})  #172 (line in Coconut source)
    def _from(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #172 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #172 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #172 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #172 (line in Coconut source)
        if not _coconut_match_check_1:  #174 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("place" not in _coconut_match_kwargs):  #174 (line in Coconut source)
                _coconut_match_set_name_place = _coconut_match_args[0]  #174 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[1]  #174 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, PathLineTo):  #174 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_temp_2 if _coconut_type(_coconut_match_temp_2) is PathLineTo and _coconut.len(_coconut_match_temp_2) == 1 else _coconut_match_data_fields(_coconut_match_temp_2, PathLineTo, 'PathLineTo', 1)  #174 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #174 (line in Coconut source)
                        _coconut_match_set_name_to = _coconut_match_temp_3[0]  #174 (line in Coconut source)
                        if not _coconut_match_kwargs:  #174 (line in Coconut source)
                            _coconut_match_check_1 = True  #174 (line in Coconut source)
            if _coconut_match_check_1:  #174 (line in Coconut source)
                place = _coconut_match_set_name_place  #174 (line in Coconut source)
                to = _coconut_match_set_name_to  #174 (line in Coconut source)

                return Line(place, to)  #174 (line in Coconut source)

        if not _coconut_match_check_1:  #175 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("place" not in _coconut_match_kwargs):  #175 (line in Coconut source)
                _coconut_match_set_name_place = _coconut_match_args[0]  #175 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1]  #175 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, PathQuadraticBezierCurveTo):  #175 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_temp_4 if _coconut_type(_coconut_match_temp_4) is PathQuadraticBezierCurveTo and _coconut.len(_coconut_match_temp_4) == 2 else _coconut_match_data_fields(_coconut_match_temp_4, PathQuadraticBezierCurveTo, 'PathQuadraticBezierCurveTo', 2)  #175 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #175 (line in Coconut source)
                        _coconut_match_set_name_control = _coconut_match_temp_5[0]  #175 (line in Coconut source)
                        _coconut_match_set_name_to = _coconut_match_temp_5[1]  #175 (line in Coconut source)
                        if not _coconut_match_kwargs:  #175 (line in Coconut source)
                            _coconut_match_check_1 = True  #175 (line in Coconut source)
            if _coconut_match_check_1:  #175 (line in Coconut source)
                place = _coconut_match_set_name_place  #175 (line in Coconut source)
                control = _coconut_match_set_name_control  #175 (line in Coconut source)
                to = _coconut_match_set_name_to  #175 (line in Coconut source)

                return Bezier(place, control, to)  #175 (line in Coconut source)

        if not _coconut_match_check_1:  #176 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("place" not in _coconut_match_kwargs):  #176 (line in Coconut source)
                _coconut_match_set_name_place = _coconut_match_args[0]  #176 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[1]  #176 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, PathCubicBezierCurveTo):  #176 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_temp_6 if _coconut_type(_coconut_match_temp_6) is PathCubicBezierCurveTo and _coconut.len(_coconut_match_temp_6) == 3 else _coconut_match_data_fields(_coconut_match_temp_6, PathCubicBezierCurveTo, 'PathCubicBezierCurveTo', 3)  #176 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #176 (line in Coconut source)
                        _coconut_match_set_name_control1 = _coconut_match_temp_7[0]  #176 (line in Coconut source)
                        _coconut_match_set_name_control2 = _coconut_match_temp_7[1]  #176 (line in Coconut source)
                        _coconut_match_set_name_to = _coconut_match_temp_7[2]  #176 (line in Coconut source)
                        if not _coconut_match_kwargs:  #176 (line in Coconut source)
                            _coconut_match_check_1 = True  #176 (line in Coconut source)
            if _coconut_match_check_1:  #176 (line in Coconut source)
                place = _coconut_match_set_name_place  #176 (line in Coconut source)
                control1 = _coconut_match_set_name_control1  #176 (line in Coconut source)
                control2 = _coconut_match_set_name_control2  #176 (line in Coconut source)
                to = _coconut_match_set_name_to  #176 (line in Coconut source)

                return CubicBezier(place, control1, control2, to)  #179 (line in Coconut source)






        if _coconut_match_check_1 is False:  #172 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _from', _coconut_match_args, _coconut_match_kwargs)  #172 (line in Coconut source)




if TYPE_CHECKING:  #185 (line in Coconut source)
    _coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #185 (line in Coconut source)
    @_coconut_tco  #185 (line in Coconut source)
    def transform(func: _coconut.typing.Callable[[Point], Point], x: _coconut_typevar_A_0) -> _coconut_typevar_A_0:  #185 (line in Coconut source)
        """
    transform :: Transformable a => (Point -> Point) -> a -> a
    -- applies a function to every point of a shape, or of a list of them
    """  #185 (line in Coconut source)

        _coconut_case_instance_0 = _coconut.instance_of(V2, _coconut.typing.cast(V2, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #191 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_0):  #191 (line in Coconut source)
            _coconut_case_x_0 = x  #191 (line in Coconut source)
            return func(_coconut_case_x_0)  #191 (line in Coconut source)
        if (hasattr)(x, "__withPoints__"):  # type: ignore  #192 (line in Coconut source)
            return x.__withPoints__([func(point) for point in x.__points__()])  # type: ignore  #192 (line in Coconut source)
        xs = _coconut_sentinel  # type: ignore  #193 (line in Coconut source)
        return [transform(func, x) for x in xs]  # type: ignore  #193 (line in Coconut source)


else:  #185 (line in Coconut source)
    @_coconut_tco  #185 (line in Coconut source)
    @_coconut_match_params('0 func, x', {"func": '_coconut.typing.Callable[[Point], Point]'})  #185 (line in Coconut source)
    def transform(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #185 (line in Coconut source)
        """
    transform :: Transformable a => (Point -> Point) -> a -> a
    -- applies a function to every point of a shape, or of a list of them
    """  #185 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #185 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #185 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #185 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #185 (line in Coconut source)
        if not _coconut_match_check_2:  #191 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #191 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #191 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #191 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #191 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_8  #191 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_9, V2):  #191 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_9  #191 (line in Coconut source)
                    if not _coconut_match_kwargs:  #191 (line in Coconut source)
                        _coconut_match_check_2 = True  #191 (line in Coconut source)
            if _coconut_match_check_2:  #191 (line in Coconut source)
                func = _coconut_match_set_name_func  #191 (line in Coconut source)
                x = _coconut_match_set_name_x  #191 (line in Coconut source)

                return _coconut_tail_call_of(func)(x)  #191 (line in Coconut source)

        if not _coconut_match_check_2:  # type: ignore  #192 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  # type: ignore  #192 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  # type: ignore  #192 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  # type: ignore  #192 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  # type: ignore  #192 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_10  # type: ignore  #192 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_11  # type: ignore  #192 (line in Coconut source)
                if not _coconut_match_kwargs:  # type: ignore  #192 (line in Coconut source)
                    _coconut_match_check_2 = True  # type: ignore  #192 (line in Coconut source)
            if _coconut_match_check_2:  # type: ignore  #192 (line in Coconut source)
                func = _coconut_match_set_name_func  # type: ignore  #192 (line in Coconut source)
                x = _coconut_match_set_name_x  # type: ignore  #192 (line in Coconut source)
                if (hasattr)(x, "__withPoints__"):  # type: ignore  #192 (line in Coconut source)

                    return _coconut_tail_call_of(x.__withPoints__)([func(point) for point in x.__points__()])  # type: ignore  #192 (line in Coconut source)
                else:  # type: ignore  #192 (line in Coconut source)
                    _coconut_match_check_2 = False  # type: ignore  #192 (line in Coconut source)

        if not _coconut_match_check_2:  # type: ignore  #193 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  # type: ignore  #193 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("xs" in _coconut_match_kwargs)):  # type: ignore  #193 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  # type: ignore  #193 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("xs")  # type: ignore  #193 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_12  # type: ignore  #193 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_match_temp_13  # type: ignore  #193 (line in Coconut source)
                if not _coconut_match_kwargs:  # type: ignore  #193 (line in Coconut source)
                    _coconut_match_check_2 = True  # type: ignore  #193 (line in Coconut source)
            if _coconut_match_check_2:  # type: ignore  #193 (line in Coconut source)
                func = _coconut_match_set_name_func  # type: ignore  #193 (line in Coconut source)
                xs = _coconut_match_set_name_xs  # type: ignore  #193 (line in Coconut source)

                return [transform(func, x) for x in xs]  # type: ignore  #193 (line in Coconut source)



        if _coconut_match_check_2 is False:  #185 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def transform[A]', _coconut_match_args, _coconut_match_kwargs)  #185 (line in Coconut source)




if TYPE_CHECKING:  #196 (line in Coconut source)
    @_coconut_tco  #196 (line in Coconut source)
    def transformM(func: _coconut.typing.Callable[[Point], T.Any], x: T.Any) -> T.Any:  #196 (line in Coconut source)
        """
    transformM :: (Transformable a, Monad m) => (Point -> m Point) -> a -> m a
    """  #196 (line in Coconut source)

        _coconut_case_instance_1 = _coconut.instance_of(V2, _coconut.typing.cast(V2, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #201 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_1):  #201 (line in Coconut source)
            _coconut_case_x_1 = x  #201 (line in Coconut source)
            return func(_coconut_case_x_1)  #201 (line in Coconut source)
        _coconut_case_x_2 = x  #202 (line in Coconut source)
        if (hasattr)(_coconut_case_x_2, "__withPoints__"):  #202 (line in Coconut source)
            return fmap(  #202 (line in Coconut source)
                _coconut_case_x_2.__withPoints__, traverse(func, _coconut_case_x_2.__points__()))  #203 (line in Coconut source)
        xs = _coconut_sentinel  #205 (line in Coconut source)
        return traverse(lambda x: transformM(func, x), list(xs))  #205 (line in Coconut source)


else:  #196 (line in Coconut source)
    @_coconut_tco  #196 (line in Coconut source)
    @_coconut_match_params('0 func, x', {"func": '_coconut.typing.Callable[[Point], T.Any]', "x": 'T.Any', "return": 'T.Any'})  #196 (line in Coconut source)
    def transformM(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #196 (line in Coconut source)
        """
    transformM :: (Transformable a, Monad m) => (Point -> m Point) -> a -> m a
    """  #196 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #196 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #196 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #196 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #196 (line in Coconut source)
        if not _coconut_match_check_3:  #201 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #201 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #201 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #201 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #201 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_14  #201 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_15, V2):  #201 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_15  #201 (line in Coconut source)
                    if not _coconut_match_kwargs:  #201 (line in Coconut source)
                        _coconut_match_check_3 = True  #201 (line in Coconut source)
            if _coconut_match_check_3:  #201 (line in Coconut source)
                func = _coconut_match_set_name_func  #201 (line in Coconut source)
                x = _coconut_match_set_name_x  #201 (line in Coconut source)

                return _coconut_tail_call_of(func)(x)  #201 (line in Coconut source)

        if not _coconut_match_check_3:  #202 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #202 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #202 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #202 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #202 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_16  #202 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_17  #202 (line in Coconut source)
                if not _coconut_match_kwargs:  #202 (line in Coconut source)
                    _coconut_match_check_3 = True  #202 (line in Coconut source)
            if _coconut_match_check_3:  #202 (line in Coconut source)
                func = _coconut_match_set_name_func  #202 (line in Coconut source)
                x = _coconut_match_set_name_x  #202 (line in Coconut source)
                if (hasattr)(x, "__withPoints__"):  #202 (line in Coconut source)

                    return _coconut_tail_call_of(fmap)(  #202 (line in Coconut source)
                        x.__withPoints__, traverse(func, x.__points__()))  #203 (line in Coconut source)
                else:  #202 (line in Coconut source)
                    _coconut_match_check_3 = False  #202 (line in Coconut source)

        if not _coconut_match_check_3:  #205 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #205 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("xs" in _coconut_match_kwargs)):  #205 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #205 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("xs")  #205 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_18  #205 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_match_temp_19  #205 (line in Coconut source)
                if not _coconut_match_kwargs:  #205 (line in Coconut source)
                    _coconut_match_check_3 = True  #205 (line in Coconut source)
            if _coconut_match_check_3:  #205 (line in Coconut source)
                func = _coconut_match_set_name_func  #205 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #205 (line in Coconut source)

                return _coconut_tail_call_of(traverse)(lambda x: transformM(func, x), list(xs))  #205 (line in Coconut source)



        if _coconut_match_check_3 is False:  #196 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def transformM', _coconut_match_args, _coconut_match_kwargs)  #196 (line in Coconut source)




if TYPE_CHECKING:  #208 (line in Coconut source)
    @_coconut_tco  #208 (line in Coconut source)
    def pointsOf(x: T.Any) -> T.List[Point]:  #208 (line in Coconut source)
        """
    -- all of the points of a shape, or of a list of them
    """  #208 (line in Coconut source)

        _coconut_case_instance_2 = _coconut.instance_of(V2, _coconut.typing.cast(V2, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #213 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_2):  #213 (line in Coconut source)
            _coconut_case_x_3 = x  #213 (line in Coconut source)
            return [_coconut_case_x_3,]  #213 (line in Coconut source)
        _coconut_case_x_4 = x  #214 (line in Coconut source)
        if (hasattr)(_coconut_case_x_4, "__points__"):  #214 (line in Coconut source)
            return _coconut_case_x_4.__points__()  #214 (line in Coconut source)
        xs = _coconut_sentinel  #215 (line in Coconut source)
        return [point for x in xs for point in pointsOf(x)]  #215 (line in Coconut source)


else:  #208 (line in Coconut source)
    @_coconut_tco  #208 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": 'T.List[Point]'})  #208 (line in Coconut source)
    def pointsOf(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #208 (line in Coconut source)
        """
    -- all of the points of a shape, or of a list of them
    """  #208 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #208 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #208 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #208 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #208 (line in Coconut source)
        if not _coconut_match_check_4:  #213 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #213 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #213 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #213 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_20, V2):  #213 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_20  #213 (line in Coconut source)
                    if not _coconut_match_kwargs:  #213 (line in Coconut source)
                        _coconut_match_check_4 = True  #213 (line in Coconut source)
            if _coconut_match_check_4:  #213 (line in Coconut source)
                x = _coconut_match_set_name_x  #213 (line in Coconut source)

                return [x,]  #213 (line in Coconut source)

        if not _coconut_match_check_4:  #214 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #214 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #214 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #214 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_21  #214 (line in Coconut source)
                if not _coconut_match_kwargs:  #214 (line in Coconut source)
                    _coconut_match_check_4 = True  #214 (line in Coconut source)
            if _coconut_match_check_4:  #214 (line in Coconut source)
                x = _coconut_match_set_name_x  #214 (line in Coconut source)
                if (hasattr)(x, "__points__"):  #214 (line in Coconut source)

                    return _coconut_tail_call_of(x.__points__)()  #214 (line in Coconut source)
                else:  #214 (line in Coconut source)
                    _coconut_match_check_4 = False  #214 (line in Coconut source)

        if not _coconut_match_check_4:  #215 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #215 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("xs" in _coconut_match_kwargs)):  #215 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("xs")  #215 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_match_temp_22  #215 (line in Coconut source)
                if not _coconut_match_kwargs:  #215 (line in Coconut source)
                    _coconut_match_check_4 = True  #215 (line in Coconut source)
            if _coconut_match_check_4:  #215 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #215 (line in Coconut source)

                return [point for x in xs for point in pointsOf(x)]  #215 (line in Coconut source)



        if _coconut_match_check_4 is False:  #208 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def pointsOf', _coconut_match_args, _coconut_match_kwargs)  #208 (line in Coconut source)




_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #218 (line in Coconut source)

def foldPoints(func: _coconut.typing.Callable[[_coconut_typevar_B_0, Point], _coconut_typevar_B_0], start: _coconut_typevar_B_0, x: T.Any) -> _coconut_typevar_B_0:  #218 (line in Coconut source)
    """
    foldPoints :: PointFoldable a => (b -> Point -> b) -> b -> a -> b
    """  #221 (line in Coconut source)
    return reduce(func, pointsOf(x), start)  #222 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldPoints)  #218 (line in Coconut source)


def firstPointOf(prim: Primitive) -> Point:  #225 (line in Coconut source)
    """
    firstPointOf :: Primitive -> Point
    """  #228 (line in Coconut source)
    return tuple(prim)[0]  #229 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(firstPointOf)  #225 (line in Coconut source)


def lastPointOf(prim: Primitive) -> Point:  #232 (line in Coconut source)
    """
    lastPointOf :: Primitive -> Point
    """  #235 (line in Coconut source)
    return tuple(prim)[-1]  #236 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lastPointOf)  #232 (line in Coconut source)


def firstTangeantOf(prim: Primitive) -> Vector:  #239 (line in Coconut source)
    """
    firstTangeantOf :: Primitive -> Vector
    -- the direction that it starts in
    """  #243 (line in Coconut source)
    points = tuple(prim)  #244 (line in Coconut source)
    first = points[1] - points[0]  #245 (line in Coconut source)
    return (  #246 (line in Coconut source)
        first  #247 (line in Coconut source)
        if len(points) == 2 or first.x**2 + first.y**2 > 1e-6  #248 (line in Coconut source)
        else points[2] - points[1])  #249 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(firstTangeantOf)  #239 (line in Coconut source)


def lastTangeantOf(prim: Primitive) -> Vector:  #253 (line in Coconut source)
    """
    lastTangeantOf :: Primitive -> Vector
    """  #256 (line in Coconut source)
    points = tuple(prim)  #257 (line in Coconut source)
    return points[-1] - points[-2]  #258 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lastTangeantOf)  #253 (line in Coconut source)


def lineFromPath(points: _coconut.typing.Sequence[Point]) -> T.List[Primitive]:  #261 (line in Coconut source)
    """
    lineFromPath :: [Point] -> [Line]
    -- the lines between points
    """  #265 (line in Coconut source)
    return [Line(p, q) for p, q in zip(points, points[1:])]  #266 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lineFromPath)  #261 (line in Coconut source)


def bezierFromPath(points: _coconut.typing.Sequence[Point]) -> T.List[Primitive]:  #269 (line in Coconut source)
    """
    bezierFromPath :: [Point] -> [Bezier]
    -- curves through every second point
    """  #273 (line in Coconut source)
    return [Bezier(*points[i:i + 3]) for i in range(0, len(points) - 2, 2)]  #274 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bezierFromPath)  #269 (line in Coconut source)


def cubicBezierFromPath(points: _coconut.typing.Sequence[Point]) -> T.List[Primitive]:  #277 (line in Coconut source)
    """
    cubicBezierFromPath :: [Point] -> [CubicBezier]
    -- curves through every third point
    """  #281 (line in Coconut source)
    return [CubicBezier(*points[i:i + 4]) for i in range(0, len(points) - 3, 3)]  #282 (line in Coconut source)


# Bounds:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cubicBezierFromPath)  #277 (line in Coconut source)


class PlaneBound(_coconut.NamedTuple("PlaneBound", [("planeMinBound", 'Point'), ("planeMaxBound", 'Point')])):  #288 (line in Coconut source)
    """
    data PlaneBound = PlaneBound {_planeMinBound, _planeMaxBound :: !Point}
    -- the smallest rectangle around something. A Monoid
    """  #292 (line in Coconut source)

    __slots__ = ()  #288 (line in Coconut source)
    _coconut_is_data = True  #288 (line in Coconut source)
    __match_args__ = ('planeMinBound', 'planeMaxBound')  #288 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #288 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #288 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #288 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #288 (line in Coconut source)
    def __eq__(self, other):  #288 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #288 (line in Coconut source)
    def __hash__(self):  #288 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #288 (line in Coconut source)
    if not TYPE_CHECKING:  #288 (line in Coconut source)
        planeMinBound: Point  #288 (line in Coconut source)
        planeMaxBound: Point  #288 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #288 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #288 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #288 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #288 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #288 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (planeMinBound, planeMaxBound,) = _coconut.data_field_getters(2)  #288 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #288 (line in Coconut source)

    def __mappend__(self, other: PlaneBound) -> PlaneBound:  #294 (line in Coconut source)
        _coconut_match_to_0 = self, other  #295 (line in Coconut source)
        _coconut_match_check_5 = False  #295 (line in Coconut source)
        if TYPE_CHECKING:  #295 (line in Coconut source)
            _coconut.must_not_be_text(_coconut.matched_text((_coconut_match_to_0,)))  #295 (line in Coconut source)
            _coconut_match_set_name_low1 = _coconut_sentinel  #295 (line in Coconut source)
            _coconut_match_set_name_high1 = _coconut_sentinel  #295 (line in Coconut source)
            _coconut_match_set_name_low2 = _coconut_sentinel  #295 (line in Coconut source)
            _coconut_match_set_name_high2 = _coconut_sentinel  #295 (line in Coconut source)
            low1 = _coconut_sentinel  #295 (line in Coconut source)
            high1 = _coconut_sentinel  #295 (line in Coconut source)
            low2 = _coconut_sentinel  #295 (line in Coconut source)
            high2 = _coconut_sentinel  #295 (line in Coconut source)
        if (not TYPE_CHECKING and _coconut_type(_coconut_match_to_0) in _coconut_iterable_types or _coconut.isinstance(_coconut_match_to_0, _coconut.abc.Iterable) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_to_0, "ndim", 1) != 0)):  #295 (line in Coconut source)
            _coconut_match_temp_23 = _coconut.tuple(_coconut_match_to_0)  #295 (line in Coconut source)
            if _coconut.len(_coconut_match_temp_23) == 2:  #295 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_temp_23[0]  #295 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_temp_23[1]  #295 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_24, PlaneBound)) and (_coconut.isinstance(_coconut_match_temp_25, PlaneBound)):  #295 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_fields(_coconut_match_temp_24, PlaneBound, 'PlaneBound', 2)  # type: _coconut_matched_fields  #295 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_fields(_coconut_match_temp_25, PlaneBound, 'PlaneBound', 2)  # type: _coconut_matched_fields  #295 (line in Coconut source)
                    if (_coconut_match_temp_26 is not None) and (_coconut_match_temp_27 is not None):  #295 (line in Coconut source)
                        _coconut_match_set_name_low1 = _coconut_match_temp_26[0]  #295 (line in Coconut source)
                        _coconut_match_set_name_high1 = _coconut_match_temp_26[1]  #295 (line in Coconut source)
                        _coconut_match_set_name_low2 = _coconut_match_temp_27[0]  #295 (line in Coconut source)
                        _coconut_match_set_name_high2 = _coconut_match_temp_27[1]  #295 (line in Coconut source)
                        _coconut_match_check_5 = True  #295 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_26 is None:  #295 (line in Coconut source)
                        _coconut_match_check_5 = None  #295 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_24, PlaneBound, 'PlaneBound', 2, ())  #295 (line in Coconut source)
        if _coconut_match_check_5:  #295 (line in Coconut source)
            low1 = _coconut_match_set_name_low1  #295 (line in Coconut source)
            high1 = _coconut_match_set_name_high1  #295 (line in Coconut source)
            low2 = _coconut_match_set_name_low2  #295 (line in Coconut source)
            high2 = _coconut_match_set_name_high2  #295 (line in Coconut source)
        if _coconut_match_check_5 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_to_0, _coconut.list)) and (not _coconut.isinstance(_coconut_match_to_0, _coconut.abc.Sequence) or _coconut.isinstance(_coconut_match_to_0, _coconut.str_like_types))):  #295 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'PlaneBound(low1, high1), PlaneBound(low2, high2) = self, other\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #295 (line in Coconut source)
        if not _coconut_match_check_5:  #295 (line in Coconut source)
            raise _coconut_MatchError('PlaneBound(low1, high1), PlaneBound(low2, high2) = self, other', _coconut_match_to_0, (), not TYPE_CHECKING and _coconut_match_check_5 is None and _coconut_match_left_out_0)  #295 (line in Coconut source)
        elif TYPE_CHECKING:  #295 (line in Coconut source)
            assert (_coconut.isinstance(self, PlaneBound)) and (_coconut.isinstance(other, PlaneBound))  #295 (line in Coconut source)

        return PlaneBound(  #296 (line in Coconut source)
            V2(min(low1.x, low2.x), min(low1.y, low2.y)),  #297 (line in Coconut source)
            V2(max(high1.x, high2.x), max(high1.y, high2.y)))  #298 (line in Coconut source)


    @classmethod  #301 (line in Coconut source)
    def __mempty__(cls) -> PlaneBound:  #302 (line in Coconut source)
        return PlaneBound(  #302 (line in Coconut source)
            V2(float("inf"), float("inf")), V2(float("-inf"), float("-inf")))  #303 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('planeMinBound', 'planeMaxBound'))  #302 (line in Coconut source)

def boundWidth(bound: PlaneBound) -> float:  #307 (line in Coconut source)
    """
    boundWidth :: PlaneBound -> Float
    """  #310 (line in Coconut source)
    return bound.planeMaxBound.x - bound.planeMinBound.x  #311 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(boundWidth)  #307 (line in Coconut source)


def boundHeight(bound: PlaneBound) -> float:  #314 (line in Coconut source)
    """
    boundHeight :: PlaneBound -> Float
    """  #317 (line in Coconut source)
    return bound.planeMaxBound.y - bound.planeMinBound.y  #318 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(boundHeight)  #314 (line in Coconut source)


@_coconut_tco  #321 (line in Coconut source)
def boundLowerLeftCorner(bound: PlaneBound) -> Point:  #321 (line in Coconut source)
    """
    boundLowerLeftCorner :: PlaneBound -> Point
    """  #324 (line in Coconut source)
    return _coconut_tail_call_of(V2)(bound.planeMinBound.x, bound.planeMaxBound.y)  #325 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(boundLowerLeftCorner)  #321 (line in Coconut source)


if TYPE_CHECKING:  #328 (line in Coconut source)
    @_coconut_tco  #328 (line in Coconut source)
    def planeBounds(x: T.Any) -> PlaneBound:  #328 (line in Coconut source)
        """
    planeBounds :: PlaneBoundable a => a -> PlaneBound
    -- of a point, a primitive, or anything that has a list of those
    """  #328 (line in Coconut source)

        _coconut_case_instance_3 = _coconut.instance_of(V2, _coconut.typing.cast(V2, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #334 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_3):  #334 (line in Coconut source)
            _coconut_case_x_5 = x  #334 (line in Coconut source)
            return PlaneBound(_coconut_case_x_5, _coconut_case_x_5)  #334 (line in Coconut source)
        _coconut_case_x_6 = x  #335 (line in Coconut source)
        if (hasattr)(_coconut_case_x_6, "__planeBounds__"):  #335 (line in Coconut source)
            return _coconut_case_x_6.__planeBounds__()  #335 (line in Coconut source)
        if _coconut.isinstance(x, Bezier):  #336 (line in Coconut source)
            p = q = r = _coconut_sentinel  #336 (line in Coconut source)
            return planeBounds(  #336 (line in Coconut source)
                CubicBezier(p, p + (q - p) * (2 / 3), r + (q - r) * (2 / 3), r))  #337 (line in Coconut source)
        _coconut_case_item_0 = x  #339 (line in Coconut source)
        if _coconut.bool():  #339 (line in Coconut source)
            curve = points = _coconut_sentinel  #339 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, CubicBezier)  #339 (line in Coconut source)
            ends = [points[0], points[-1]]  #340 (line in Coconut source)
            extremes = [  #341 (line in Coconut source)
                t for i in (0, 1) for t in _extremes(*(tuple(point)[i] for point in points))]  #342 (line in Coconut source)
            return planeBounds(ends + [_at(curve, t) for t in extremes])  #344 (line in Coconut source)
        _coconut_case_x_7 = _coconut_sentinel  #345 (line in Coconut source)
        if (hasattr)(_coconut_case_x_7, "__toPrimitives__") and not (_coconut.isinstance)(_coconut_case_x_7, Primitive):  #347 (line in Coconut source)
            return planeBounds(_coconut_case_x_7.__toPrimitives__())  #348 (line in Coconut source)
        xs = _coconut_sentinel  #349 (line in Coconut source)
        return reduce(  #349 (line in Coconut source)
            lambda one, other: one.__mappend__(other),  #350 (line in Coconut source)
            map(planeBounds, xs),  #351 (line in Coconut source)
            PlaneBound.__mempty__())  #352 (line in Coconut source)


else:  #328 (line in Coconut source)
    @_coconut_tco  #328 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": 'PlaneBound'})  #328 (line in Coconut source)
    def planeBounds(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #328 (line in Coconut source)
        """
    planeBounds :: PlaneBoundable a => a -> PlaneBound
    -- of a point, a primitive, or anything that has a list of those
    """  #328 (line in Coconut source)
        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #328 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #328 (line in Coconut source)
        while True:  #328 (line in Coconut source)

            _coconut_match_check_6 = False  # type: _coconut.bool  #328 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #328 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #328 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #328 (line in Coconut source)
            if not _coconut_match_check_6:  #334 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #334 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #334 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #334 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_28, V2):  #334 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_28  #334 (line in Coconut source)
                        if not _coconut_match_kwargs:  #334 (line in Coconut source)
                            _coconut_match_check_6 = True  #334 (line in Coconut source)
                if _coconut_match_check_6:  #334 (line in Coconut source)
                    x = _coconut_match_set_name_x  #334 (line in Coconut source)

                    return PlaneBound(x, x)  #334 (line in Coconut source)

            if not _coconut_match_check_6:  #335 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #335 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #335 (line in Coconut source)
                    _coconut_match_temp_29 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #335 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_29  #335 (line in Coconut source)
                    if not _coconut_match_kwargs:  #335 (line in Coconut source)
                        _coconut_match_check_6 = True  #335 (line in Coconut source)
                if _coconut_match_check_6:  #335 (line in Coconut source)
                    x = _coconut_match_set_name_x  #335 (line in Coconut source)
                    if (hasattr)(x, "__planeBounds__"):  #335 (line in Coconut source)

                        return _coconut_tail_call_of(x.__planeBounds__)()  #335 (line in Coconut source)
                    else:  #335 (line in Coconut source)
                        _coconut_match_check_6 = False  #335 (line in Coconut source)

            if not _coconut_match_check_6:  #336 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #336 (line in Coconut source)
                if _coconut_match_args_len == 1:  #336 (line in Coconut source)
                    _coconut_match_temp_30 = _coconut_match_args[0]  #336 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_30, Bezier):  #336 (line in Coconut source)
                        _coconut_match_temp_31 = _coconut_match_temp_30 if _coconut_type(_coconut_match_temp_30) is Bezier and _coconut.len(_coconut_match_temp_30) == 3 else _coconut_match_data_fields(_coconut_match_temp_30, Bezier, 'Bezier', 3)  #336 (line in Coconut source)
                        if _coconut_match_temp_31 is not None:  #336 (line in Coconut source)
                            _coconut_match_set_name_p = _coconut_match_temp_31[0]  #336 (line in Coconut source)
                            _coconut_match_set_name_q = _coconut_match_temp_31[1]  #336 (line in Coconut source)
                            _coconut_match_set_name_r = _coconut_match_temp_31[2]  #336 (line in Coconut source)
                            if not _coconut_match_kwargs:  #336 (line in Coconut source)
                                _coconut_match_check_6 = True  #336 (line in Coconut source)
                if _coconut_match_check_6:  #336 (line in Coconut source)
                    p = _coconut_match_set_name_p  #336 (line in Coconut source)
                    q = _coconut_match_set_name_q  #336 (line in Coconut source)
                    r = _coconut_match_set_name_r  #336 (line in Coconut source)

                    try:  #336 (line in Coconut source)
                        _coconut_tre_check_0 = planeBounds is _coconut_recursive_func_0  #336 (line in Coconut source)
                    except _coconut.NameError:  #336 (line in Coconut source)
                        _coconut_tre_check_0 = False  #336 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #336 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(  #336 (line in Coconut source)
                            CubicBezier(p, p + (q - p) * (2 / 3), r + (q - r) * (2 / 3), r))  #337 (line in Coconut source)
                        continue  #336 (line in Coconut source)
                    else:  #336 (line in Coconut source)
                        return _coconut_tail_call_of(planeBounds)(  #336 (line in Coconut source)
                            CubicBezier(p, p + (q - p) * (2 / 3), r + (q - r) * (2 / 3), r))  #337 (line in Coconut source)


            if not _coconut_match_check_6:  #339 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #339 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("curve" in _coconut_match_kwargs)):  #339 (line in Coconut source)
                    _coconut_match_temp_32 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("curve")  #339 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_32, CubicBezier):  #339 (line in Coconut source)
                        _coconut_match_set_name_curve = _coconut_match_temp_32  #339 (line in Coconut source)
                        _coconut_match_temp_33 = _coconut_match_data_fields(_coconut_match_temp_32, CubicBezier, 'CubicBezier', 0, star=True)  #339 (line in Coconut source)
                        if _coconut_match_temp_33 is not None:  #339 (line in Coconut source)
                            _coconut_match_set_name_points = _coconut_match_temp_33[0:]  #339 (line in Coconut source)
                            if not _coconut_match_kwargs:  #339 (line in Coconut source)
                                _coconut_match_check_6 = True  #339 (line in Coconut source)
                if _coconut_match_check_6:  #339 (line in Coconut source)
                    curve = _coconut_match_set_name_curve  #339 (line in Coconut source)
                    points = _coconut_match_set_name_points  #339 (line in Coconut source)

                    ends = [points[0], points[-1]]  #340 (line in Coconut source)
                    extremes = [  #341 (line in Coconut source)
                        t for i in (0, 1) for t in _extremes(*(tuple(point)[i] for point in points))]  #342 (line in Coconut source)
                    return _coconut_tail_call_of(planeBounds)(ends + [_at(curve, t) for t in extremes])  #344 (line in Coconut source)

            if not _coconut_match_check_6:  #345 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #345 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #345 (line in Coconut source)
                    _coconut_match_temp_34 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #345 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_34  #345 (line in Coconut source)
                    if not _coconut_match_kwargs:  #345 (line in Coconut source)
                        _coconut_match_check_6 = True  #345 (line in Coconut source)
                if _coconut_match_check_6:  #345 (line in Coconut source)
                    x = _coconut_match_set_name_x  #345 (line in Coconut source)
                    if (hasattr)(x, "__toPrimitives__") and not (_coconut.isinstance)(x, Primitive):  #347 (line in Coconut source)

                        return _coconut_tail_call_of(planeBounds)(x.__toPrimitives__())  #348 (line in Coconut source)
                    else:  #347 (line in Coconut source)
                        _coconut_match_check_6 = False  #345 (line in Coconut source)

            if not _coconut_match_check_6:  #349 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #349 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("xs" in _coconut_match_kwargs)):  #349 (line in Coconut source)
                    _coconut_match_temp_35 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("xs")  #349 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_35  #349 (line in Coconut source)
                    if not _coconut_match_kwargs:  #349 (line in Coconut source)
                        _coconut_match_check_6 = True  #349 (line in Coconut source)
                if _coconut_match_check_6:  #349 (line in Coconut source)
                    xs = _coconut_match_set_name_xs  #349 (line in Coconut source)

                    return reduce(  #349 (line in Coconut source)
                        lambda one, other: one.__mappend__(other),  #350 (line in Coconut source)
                        map(planeBounds, xs),  #351 (line in Coconut source)
                        PlaneBound.__mempty__())  #352 (line in Coconut source)



            if _coconut_match_check_6 is False:  #328 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def planeBounds', _coconut_match_args, _coconut_match_kwargs)  #328 (line in Coconut source)
            return None  #328 (line in Coconut source)

    _coconut_recursive_func_0 = planeBounds  #328 (line in Coconut source)



def _at(curve: CubicBezier, t: float) -> Point:  #356 (line in Coconut source)
    _coconut_match_to_1 = curve  #357 (line in Coconut source)
    _coconut_match_check_7 = False  #357 (line in Coconut source)
    if TYPE_CHECKING:  #357 (line in Coconut source)
        _coconut_match_set_name_p = _coconut_sentinel  #357 (line in Coconut source)
        _coconut_match_set_name_q = _coconut_sentinel  #357 (line in Coconut source)
        _coconut_match_set_name_r = _coconut_sentinel  #357 (line in Coconut source)
        _coconut_match_set_name_s = _coconut_sentinel  #357 (line in Coconut source)
        p = _coconut_sentinel  #357 (line in Coconut source)
        q = _coconut_sentinel  #357 (line in Coconut source)
        r = _coconut_sentinel  #357 (line in Coconut source)
        s = _coconut_sentinel  #357 (line in Coconut source)
    if _coconut.isinstance(_coconut_match_to_1, CubicBezier):  #357 (line in Coconut source)
        _coconut_match_temp_36 = _coconut_match_to_1 if _coconut_type(_coconut_match_to_1) is CubicBezier and _coconut.len(_coconut_match_to_1) == 4 else _coconut_match_data_fields(_coconut_match_to_1, CubicBezier, 'CubicBezier', 4)  #357 (line in Coconut source)
        if _coconut_match_temp_36 is not None:  #357 (line in Coconut source)
            _coconut_match_set_name_p = _coconut_match_temp_36[0]  #357 (line in Coconut source)
            _coconut_match_set_name_q = _coconut_match_temp_36[1]  #357 (line in Coconut source)
            _coconut_match_set_name_r = _coconut_match_temp_36[2]  #357 (line in Coconut source)
            _coconut_match_set_name_s = _coconut_match_temp_36[3]  #357 (line in Coconut source)
            _coconut_match_check_7 = True  #357 (line in Coconut source)
    if _coconut_match_check_7:  #357 (line in Coconut source)
        p = _coconut_match_set_name_p  #357 (line in Coconut source)
        q = _coconut_match_set_name_q  #357 (line in Coconut source)
        r = _coconut_match_set_name_r  #357 (line in Coconut source)
        s = _coconut_match_set_name_s  #357 (line in Coconut source)
    if _coconut_match_check_7 is False:  #357 (line in Coconut source)
        raise _coconut_MatchError('CubicBezier(p, q, r, s) = curve', _coconut_match_to_1)  #357 (line in Coconut source)
    elif TYPE_CHECKING:  #357 (line in Coconut source)
        assert _coconut.isinstance(curve, CubicBezier)  #357 (line in Coconut source)

    return (  #358 (line in Coconut source)
        p * (1 - t)**3  #359 (line in Coconut source)
        + q * (3 * t * (1 - t)**2)  #360 (line in Coconut source)
        + r * (3 * t**2 * (1 - t))  #361 (line in Coconut source)
        + s * t**3)  #362 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_at)  #356 (line in Coconut source)


def _extremes(p: float, q: float, r: float, s: float) -> T.List[float]:  #366 (line in Coconut source)
    """When a coordinate of a curve turns around."""  #367 (line in Coconut source)
    a, b, c = s - 3 * r + 3 * q - p, 2 * (r - 2 * q + p), q - p  #368 (line in Coconut source)
    under = b**2 - 4 * a * c  #369 (line in Coconut source)
    roots = (  #370 (line in Coconut source)
        [] if under < 0  #371 (line in Coconut source)
        else ([-c / b,] if b else []) if abs(a) < 1e-9  #372 (line in Coconut source)
        else [(-b + sign * under**0.5) / (2 * a) for sign in (-1, 1)])  #373 (line in Coconut source)
    return [t for t in roots if 0 < t < 1]  #375 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_extremes)  #366 (line in Coconut source)


__all__ = [  #378 (line in Coconut source)
    "Point",  #379 (line in Coconut source)
    "Vector",  #380 (line in Coconut source)
    "Primitive",  #381 (line in Coconut source)
    "Line",  #382 (line in Coconut source)
    "Bezier",  #383 (line in Coconut source)
    "CubicBezier",  #384 (line in Coconut source)
    "PathCommand",  #385 (line in Coconut source)
    "PathLineTo",  #386 (line in Coconut source)
    "PathQuadraticBezierCurveTo",  #387 (line in Coconut source)
    "PathCubicBezierCurveTo",  #388 (line in Coconut source)
    "Path",  #389 (line in Coconut source)
    "Cap",  #390 (line in Coconut source)
    "CapStraight",  #391 (line in Coconut source)
    "CapRound",  #392 (line in Coconut source)
    "Join",  #393 (line in Coconut source)
    "JoinRound",  #394 (line in Coconut source)
    "JoinMiter",  #395 (line in Coconut source)
    "FillMethod",  #396 (line in Coconut source)
    "FillWinding",  #397 (line in Coconut source)
    "FillEvenOdd",  #398 (line in Coconut source)
    "Sampler",  #399 (line in Coconut source)
    "SamplerPad",  #400 (line in Coconut source)
    "SamplerRepeat",  #401 (line in Coconut source)
    "SamplerReflect",  #402 (line in Coconut source)
    "DashPattern",  #403 (line in Coconut source)
    "StrokeWidth",  #404 (line in Coconut source)
    "Shape",  #405 (line in Coconut source)
    "toPrimitives",  #406 (line in Coconut source)
    "listToPrims",  #407 (line in Coconut source)
    "toPrim",  #408 (line in Coconut source)
    "pathToPrimitives",  #409 (line in Coconut source)
    "transform",  #410 (line in Coconut source)
    "transformM",  #411 (line in Coconut source)
    "pointsOf",  #412 (line in Coconut source)
    "foldPoints",  #413 (line in Coconut source)
    "firstPointOf",  #414 (line in Coconut source)
    "lastPointOf",  #415 (line in Coconut source)
    "firstTangeantOf",  #416 (line in Coconut source)
    "lastTangeantOf",  #417 (line in Coconut source)
    "lineFromPath",  #418 (line in Coconut source)
    "bezierFromPath",  #419 (line in Coconut source)
    "cubicBezierFromPath",  #420 (line in Coconut source)
    "PlaneBound",  #421 (line in Coconut source)
    "boundWidth",  #422 (line in Coconut source)
    "boundHeight",  #423 (line in Coconut source)
    "boundLowerLeftCorner",  #424 (line in Coconut source)
    "planeBounds"]  #425 (line in Coconut source)
