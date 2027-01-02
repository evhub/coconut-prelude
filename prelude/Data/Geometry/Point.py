#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x7d84761e

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Data/Geometry/Point.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Geometry.Point: points, and how they lie to each other.

    Point2(3, 4) .-. Point2(1, 1)
    # V2(2, 3)
    Point2(1, 1) .+^ Vector2(2, 3)
    # Point2(3, 4)
    ccw(Point2(0, 0), Point2(1, 0), Point2(1, 1))
    # CCW()
    sortAround(origin(2), [Point2(0, 1), Point2(-1, 0), Point2(1, 0)])
    # [Point2(1, 0), Point2(0, 1), Point2(-1, 0)]

The coordinates of a Point2 are its x and y, which a pattern takes apart as in Haskell,
and a point of any dimension is made by `point(1, 2, 3)`. Everything here also takes
points with something extra (see prelude.Data.Ext), and gives those back; so there's no
need for the functions that have a prime after their names in Haskell.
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



if TYPE_CHECKING:  #19 (line in Coconut source)
    import typing as T  #19 (line in Coconut source)
else:  #19 (line in Coconut source)
    try:  #19 (line in Coconut source)
        T = _coconut.typing  #19 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #19 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #19 (line in Coconut source)
from functools import cmp_to_key  #20 (line in Coconut source)

from prelude.base.classes import fmap  #22 (line in Coconut source)
from prelude.base.deriving import deriving  #23 (line in Coconut source)
from prelude.base.deriving import Ord  #23 (line in Coconut source)
from prelude.base.deriving import Read  #23 (line in Coconut source)
from prelude.base.deriving import Enum  #23 (line in Coconut source)
from prelude.base.deriving import Bounded  #23 (line in Coconut source)
from prelude.base.foldable import toList  #24 (line in Coconut source)
from prelude.base.foldable import traverse  #24 (line in Coconut source)
from prelude.base.num import sqrt  #25 (line in Coconut source)
from prelude.base.types import EQ  #26 (line in Coconut source)
from prelude.base.types import GT  #26 (line in Coconut source)
from prelude.base.types import Just  #26 (line in Coconut source)
from prelude.base.types import LT  #26 (line in Coconut source)
from prelude.base.types import Maybe  #26 (line in Coconut source)
from prelude.base.types import nothing  #26 (line in Coconut source)
from prelude.base.types import Ordering  #26 (line in Coconut source)
from prelude.base.types import compare  #26 (line in Coconut source)
from prelude.Control.Lens.Lens import lens  #27 (line in Coconut source)
from prelude.Data.Ext import coreOf  #28 (line in Coconut source)
from prelude.Data.Ext import overCore  #28 (line in Coconut source)
from prelude.Data.Geometry.Vector import vectorFromList  #29 (line in Coconut source)
from prelude.Linear.Affine import _coconut_op_U2e_U2d_U2e  # NOQA (re-exported)  #30 (line in Coconut source)
from prelude.Linear.Affine import _coconut_op_U2e_U2b_U5e  # NOQA (re-exported)  #30 (line in Coconut source)
from prelude.Linear.Affine import _coconut_op_U2e_U2d_U5e  # NOQA (re-exported)  #30 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #33 (line in Coconut source)
class Point(_coconut.typing.Generic[_coconut_typevar_A_0]):  #33 (line in Coconut source)
    """
    newtype Point d r = Point (Vector d r)
    -- the base class of points, whatever their dimension
    """  #37 (line in Coconut source)
    __slots__ = ()  #38 (line in Coconut source)

    def _coords(self) -> T.Tuple[T.Any, ...]:  # type: ignore[arg-type]  #40 (line in Coconut source)
        return tuple(tuple.__iter__(self))  # type: ignore[arg-type]  #40 (line in Coconut source)


    @property  #42 (line in Coconut source)
    @_coconut_tco  #43 (line in Coconut source)
    def vector(self) -> T.Any:  #43 (line in Coconut source)
        return _coconut_tail_call_of(vectorFromList)(self._coords())  #43 (line in Coconut source)


    @_coconut_tco  #45 (line in Coconut source)
    def __toList__(self) -> _coconut.typing.Iterable[T.Any]:  #45 (line in Coconut source)
        return _coconut_tail_call_of(self._coords)()  #45 (line in Coconut source)


    @_coconut_tco  #47 (line in Coconut source)
    def __fmap__(self, func: T.Any) -> T.Any:  #47 (line in Coconut source)
        return _coconut_tail_call_of(point)(*map(func, self._coords()))  #47 (line in Coconut source)


    @_coconut_tco  #49 (line in Coconut source)
    def __traverse__(self, func: T.Any) -> T.Any:  #49 (line in Coconut source)
        return _coconut_tail_call_of(fmap)(  #49 (line in Coconut source)
            (lambda coords: point(*coords)), traverse(func, list(self._coords())))  #50 (line in Coconut source)


    @_coconut_tco  #53 (line in Coconut source)
    def __apart__(self, other: T.Any) -> T.Any:  #53 (line in Coconut source)
        return _coconut_tail_call_of(vectorFromList)(  #53 (line in Coconut source)
            map((_coconut_minus), self._coords(), other._coords()))  #54 (line in Coconut source)


    @_coconut_tco  #57 (line in Coconut source)
    def __moved__(self, v: T.Any) -> T.Any:  #57 (line in Coconut source)
        return _coconut_tail_call_of(point)(*map((_coconut.operator.add), self._coords(), toList(v)))  #57 (line in Coconut source)


    @_coconut_tco  #59 (line in Coconut source)
    def __add__(self, v: T.Any) -> T.Any:  #59 (line in Coconut source)
        return _coconut_tail_call_of(self.__moved__)(v)  #59 (line in Coconut source)


    @_coconut_tco  #61 (line in Coconut source)
    def __sub__(self, other: T.Any) -> T.Any:  #61 (line in Coconut source)
        if (_coconut.isinstance)(other, Point):  #62 (line in Coconut source)
            return _coconut_tail_call_of(self.__apart__)(other)  #62 (line in Coconut source)
        return _coconut_tail_call_of(point)(*map((_coconut_minus), self._coords(), toList(other)))  #63 (line in Coconut source)


    @_coconut_tco  #66 (line in Coconut source)
    def __intersect__(self, other: T.Any) -> T.Any:  #66 (line in Coconut source)
        if (_coconut.isinstance)(other, Point):  #67 (line in Coconut source)
            return _coconut_tail_call_of(_same)(self, other)  #67 (line in Coconut source)
        return None  #66 (line in Coconut source)


    def _component(self, name: str) -> T.Any:  #70 (line in Coconut source)
        return self._coords()["xyzw".index(name)]  #70 (line in Coconut source)


    @_coconut_tco  #72 (line in Coconut source)
    def _with_component(self, name: str, x: T.Any) -> T.Any:  #72 (line in Coconut source)
        return _coconut_tail_call_of(_with)(  #72 (line in Coconut source)
            self, "xyzw".index(name), x)  #73 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #72 (line in Coconut source)

_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #78 (line in Coconut source)
if TYPE_CHECKING:  #78 (line in Coconut source)
    class _coconut_data_fields_Point1(_coconut.typing.Tuple['_coconut_typevar_A_1'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_1]):  #78 (line in Coconut source)
        __match_args__ = ('x',)  #78 (line in Coconut source)
        def __new__(cls, x: '_coconut_typevar_A_1'):  #78 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #78 (line in Coconut source)
        @_coconut.property  #78 (line in Coconut source)
        def x(self) -> '_coconut_typevar_A_1':  #78 (line in Coconut source)
            raise _coconut.NotImplementedError()  #78 (line in Coconut source)
else:  #78 (line in Coconut source)
    class _coconut_data_fields_Point1(_coconut.NamedTuple("Point1", [("x", '_coconut_typevar_A_1')]), _coconut.typing.Generic[_coconut_typevar_A_1]):  #78 (line in Coconut source)
        __slots__ = ()  #78 (line in Coconut source)
@deriving(Ord, Read)  #77 (line in Coconut source)
class Point1(_coconut_data_fields_Point1[_coconut_typevar_A_1], Point[_coconut_typevar_A_1], _coconut.typing.Generic[_coconut_typevar_A_1]):  #78 (line in Coconut source)
    """
    pattern Point1 :: r -> Point 1 r
    """  #81 (line in Coconut source)


    __slots__ = ()  #78 (line in Coconut source)
    _coconut_is_data = True  #78 (line in Coconut source)
    __match_args__ = ('x',)  #78 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #78 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #78 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #78 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #78 (line in Coconut source)
    def __eq__(self, other):  #78 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #78 (line in Coconut source)
    def __hash__(self):  #78 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #78 (line in Coconut source)
    if not TYPE_CHECKING:  #78 (line in Coconut source)
        x: _coconut_typevar_A_1  #78 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #78 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #78 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #78 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #78 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #78 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #78 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #78 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #78 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #78 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #78 (line in Coconut source)
        __iter_getitem__ = None  #78 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x',))  #78 (line in Coconut source)

_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #85 (line in Coconut source)
if TYPE_CHECKING:  #85 (line in Coconut source)
    class _coconut_data_fields_Point2(_coconut.typing.Tuple['_coconut_typevar_A_2', '_coconut_typevar_A_2'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_2]):  #85 (line in Coconut source)
        __match_args__ = ('x', 'y')  #85 (line in Coconut source)
        def __new__(cls, x: '_coconut_typevar_A_2', y: '_coconut_typevar_A_2'):  #85 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #85 (line in Coconut source)
        @_coconut.property  #85 (line in Coconut source)
        def x(self) -> '_coconut_typevar_A_2':  #85 (line in Coconut source)
            raise _coconut.NotImplementedError()  #85 (line in Coconut source)
        @_coconut.property  #85 (line in Coconut source)
        def y(self) -> '_coconut_typevar_A_2':  #85 (line in Coconut source)
            raise _coconut.NotImplementedError()  #85 (line in Coconut source)
else:  #85 (line in Coconut source)
    class _coconut_data_fields_Point2(_coconut.NamedTuple("Point2", [("x", '_coconut_typevar_A_2'), ("y", '_coconut_typevar_A_2')]), _coconut.typing.Generic[_coconut_typevar_A_2]):  #85 (line in Coconut source)
        __slots__ = ()  #85 (line in Coconut source)
@deriving(Ord, Read)  #84 (line in Coconut source)
class Point2(_coconut_data_fields_Point2[_coconut_typevar_A_2], Point[_coconut_typevar_A_2], _coconut.typing.Generic[_coconut_typevar_A_2]):  #85 (line in Coconut source)
    """
    pattern Point2 :: r -> r -> Point 2 r
    """  #88 (line in Coconut source)


    __slots__ = ()  #85 (line in Coconut source)
    _coconut_is_data = True  #85 (line in Coconut source)
    __match_args__ = ('x', 'y')  #85 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #85 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #85 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #85 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #85 (line in Coconut source)
    def __eq__(self, other):  #85 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #85 (line in Coconut source)
    def __hash__(self):  #85 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #85 (line in Coconut source)
    if not TYPE_CHECKING:  #85 (line in Coconut source)
        x: _coconut_typevar_A_2  #85 (line in Coconut source)
        y: _coconut_typevar_A_2  #85 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #85 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #85 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #85 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #85 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #85 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #85 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x, y,) = _coconut.data_field_getters(2)  #85 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #85 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #85 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #85 (line in Coconut source)
        __iter_getitem__ = None  #85 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x', 'y'))  #85 (line in Coconut source)

_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #92 (line in Coconut source)
if TYPE_CHECKING:  #92 (line in Coconut source)
    class _coconut_data_fields_Point3(_coconut.typing.Tuple['_coconut_typevar_A_3', '_coconut_typevar_A_3', '_coconut_typevar_A_3'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_3]):  #92 (line in Coconut source)
        __match_args__ = ('x', 'y', 'z')  #92 (line in Coconut source)
        def __new__(cls, x: '_coconut_typevar_A_3', y: '_coconut_typevar_A_3', z: '_coconut_typevar_A_3'):  #92 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #92 (line in Coconut source)
        @_coconut.property  #92 (line in Coconut source)
        def x(self) -> '_coconut_typevar_A_3':  #92 (line in Coconut source)
            raise _coconut.NotImplementedError()  #92 (line in Coconut source)
        @_coconut.property  #92 (line in Coconut source)
        def y(self) -> '_coconut_typevar_A_3':  #92 (line in Coconut source)
            raise _coconut.NotImplementedError()  #92 (line in Coconut source)
        @_coconut.property  #92 (line in Coconut source)
        def z(self) -> '_coconut_typevar_A_3':  #92 (line in Coconut source)
            raise _coconut.NotImplementedError()  #92 (line in Coconut source)
else:  #92 (line in Coconut source)
    class _coconut_data_fields_Point3(_coconut.NamedTuple("Point3", [("x", '_coconut_typevar_A_3'), ("y", '_coconut_typevar_A_3'), ("z", '_coconut_typevar_A_3')]), _coconut.typing.Generic[_coconut_typevar_A_3]):  #92 (line in Coconut source)
        __slots__ = ()  #92 (line in Coconut source)
@deriving(Ord, Read)  #91 (line in Coconut source)
class Point3(_coconut_data_fields_Point3[_coconut_typevar_A_3], Point[_coconut_typevar_A_3], _coconut.typing.Generic[_coconut_typevar_A_3]):  #92 (line in Coconut source)
    """
    pattern Point3 :: r -> r -> r -> Point 3 r
    """  #95 (line in Coconut source)


    __slots__ = ()  #92 (line in Coconut source)
    _coconut_is_data = True  #92 (line in Coconut source)
    __match_args__ = ('x', 'y', 'z')  #92 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #92 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #92 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #92 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #92 (line in Coconut source)
    def __eq__(self, other):  #92 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #92 (line in Coconut source)
    def __hash__(self):  #92 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #92 (line in Coconut source)
    if not TYPE_CHECKING:  #92 (line in Coconut source)
        x: _coconut_typevar_A_3  #92 (line in Coconut source)
        y: _coconut_typevar_A_3  #92 (line in Coconut source)
        z: _coconut_typevar_A_3  #92 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #92 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #92 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #92 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #92 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #92 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #92 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x, y, z,) = _coconut.data_field_getters(3)  #92 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #92 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #92 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #92 (line in Coconut source)
        __iter_getitem__ = None  #92 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x', 'y', 'z'))  #92 (line in Coconut source)

_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #99 (line in Coconut source)
if TYPE_CHECKING:  #99 (line in Coconut source)
    class _coconut_data_fields_Point4(_coconut.typing.Tuple['_coconut_typevar_A_4', '_coconut_typevar_A_4', '_coconut_typevar_A_4', '_coconut_typevar_A_4'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_4]):  #99 (line in Coconut source)
        __match_args__ = ('x', 'y', 'z', 'w')  #99 (line in Coconut source)
        def __new__(cls, x: '_coconut_typevar_A_4', y: '_coconut_typevar_A_4', z: '_coconut_typevar_A_4', w: '_coconut_typevar_A_4'):  #99 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #99 (line in Coconut source)
        @_coconut.property  #99 (line in Coconut source)
        def x(self) -> '_coconut_typevar_A_4':  #99 (line in Coconut source)
            raise _coconut.NotImplementedError()  #99 (line in Coconut source)
        @_coconut.property  #99 (line in Coconut source)
        def y(self) -> '_coconut_typevar_A_4':  #99 (line in Coconut source)
            raise _coconut.NotImplementedError()  #99 (line in Coconut source)
        @_coconut.property  #99 (line in Coconut source)
        def z(self) -> '_coconut_typevar_A_4':  #99 (line in Coconut source)
            raise _coconut.NotImplementedError()  #99 (line in Coconut source)
        @_coconut.property  #99 (line in Coconut source)
        def w(self) -> '_coconut_typevar_A_4':  #99 (line in Coconut source)
            raise _coconut.NotImplementedError()  #99 (line in Coconut source)
else:  #99 (line in Coconut source)
    class _coconut_data_fields_Point4(_coconut.NamedTuple("Point4", [("x", '_coconut_typevar_A_4'), ("y", '_coconut_typevar_A_4'), ("z", '_coconut_typevar_A_4'), ("w", '_coconut_typevar_A_4')]), _coconut.typing.Generic[_coconut_typevar_A_4]):  #99 (line in Coconut source)
        __slots__ = ()  #99 (line in Coconut source)
@deriving(Ord, Read)  #98 (line in Coconut source)
class Point4(_coconut_data_fields_Point4[_coconut_typevar_A_4], Point[_coconut_typevar_A_4], _coconut.typing.Generic[_coconut_typevar_A_4]):  #99 (line in Coconut source)
    """
    pattern Point4 :: r -> r -> r -> r -> Point 4 r
    """  #102 (line in Coconut source)


    __slots__ = ()  #99 (line in Coconut source)
    _coconut_is_data = True  #99 (line in Coconut source)
    __match_args__ = ('x', 'y', 'z', 'w')  #99 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #99 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #99 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #99 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #99 (line in Coconut source)
    def __eq__(self, other):  #99 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #99 (line in Coconut source)
    def __hash__(self):  #99 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #99 (line in Coconut source)
    if not TYPE_CHECKING:  #99 (line in Coconut source)
        x: _coconut_typevar_A_4  #99 (line in Coconut source)
        y: _coconut_typevar_A_4  #99 (line in Coconut source)
        z: _coconut_typevar_A_4  #99 (line in Coconut source)
        w: _coconut_typevar_A_4  #99 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #99 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #99 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #99 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #99 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #99 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #99 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x, y, z, w,) = _coconut.data_field_getters(4)  #99 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #99 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #99 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #99 (line in Coconut source)
        __iter_getitem__ = None  #99 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x', 'y', 'z', 'w'))  #99 (line in Coconut source)

_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #106 (line in Coconut source)
if TYPE_CHECKING:  #106 (line in Coconut source)
    class _coconut_data_fields_PointN(_coconut.typing.Tuple['_coconut_typevar_A_5', ...], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_5]):  #106 (line in Coconut source)
        __match_args__ = ()  #106 (line in Coconut source)
        def __new__(cls, *coords: '_coconut_typevar_A_5'):  #106 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #106 (line in Coconut source)
        @_coconut.property  #106 (line in Coconut source)
        def coords(self) -> '_coconut.typing.Tuple[_coconut_typevar_A_5, ...]':  #106 (line in Coconut source)
            raise _coconut.NotImplementedError()  #106 (line in Coconut source)
else:  #106 (line in Coconut source)
    class _coconut_data_fields_PointN(_coconut.NamedTuple("PointN", [("coords", '_coconut.typing.Tuple[_coconut_typevar_A_5, ...]')]), _coconut.typing.Generic[_coconut_typevar_A_5]):  #106 (line in Coconut source)
        __slots__ = ()  #106 (line in Coconut source)
    _coconut_data_fields_PointN.coords = _coconut.data_star_field_getter(0, "coords")  #106 (line in Coconut source)
@deriving(Ord)  #105 (line in Coconut source)
class PointN(_coconut_data_fields_PointN[_coconut_typevar_A_5], Point[_coconut_typevar_A_5], _coconut.typing.Generic[_coconut_typevar_A_5]):  #106 (line in Coconut source)
    """
    A point of more than four dimensions.
    """  #109 (line in Coconut source)


    __slots__ = ()  #106 (line in Coconut source)
    _coconut_is_data = True  #106 (line in Coconut source)
    if TYPE_CHECKING:  #106 (line in Coconut source)
        _coconut_data_starred = True  #106 (line in Coconut source)
    else:  #106 (line in Coconut source)
        __match_args__ = ()  #106 (line in Coconut source)

    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #106 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #106 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #106 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #106 (line in Coconut source)
    def __eq__(self, other):  #106 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #106 (line in Coconut source)
    def __hash__(self):  #106 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #106 (line in Coconut source)
    if not TYPE_CHECKING:  #106 (line in Coconut source)
        coords: _coconut.typing.Tuple[_coconut_typevar_A_5, ...]  #106 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #106 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #106 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #106 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #106 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #106 (line in Coconut source)
        __iter_getitem__ = None  #106 (line in Coconut source)
    def __new__(cls, *coords: _coconut_typevar_A_5):  #106 (line in Coconut source)
        return _coconut.tuple.__new__(cls, coords)  #106 (line in Coconut source)
    _coconut_data_star_field = "coords"  #106 (line in Coconut source)
    if not TYPE_CHECKING:  #106 (line in Coconut source)
        def __repr__(self):  #106 (line in Coconut source)
            return self.__class__.__name__ + "(*coords=%r)" % (_coconut_tuple_getitem(self, _coconut_all_fields),)  #106 (line in Coconut source)
        @_coconut.classmethod  #106 (line in Coconut source)
        def _make(cls, iterable, *, new=_coconut.tuple.__new__, len=None):  #106 (line in Coconut source)
            return new(cls, iterable)  #106 (line in Coconut source)
        def _asdict(self):  #106 (line in Coconut source)
            return _coconut.OrderedDict([("coords", _coconut_tuple_getitem(self, _coconut_all_fields))])  #106 (line in Coconut source)
        def _replace(_self, **kwds):  #106 (line in Coconut source)
            result = _self._make(kwds.pop("coords", _coconut_tuple_getitem(_self, _coconut_all_fields)))  #106 (line in Coconut source)
            if kwds:  #106 (line in Coconut source)
                raise _coconut.TypeError("Got unexpected field names: " + _coconut.repr(_coconut.list(kwds)))  #106 (line in Coconut source)
            return result  #106 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('coords',))  #106 (line in Coconut source)

_KINDS: T.Any = (PointN, Point1, Point2, Point3, Point4)  #112 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #112 (line in Coconut source)


@_coconut_tco  #115 (line in Coconut source)
def point(*coords: T.Any) -> T.Any:  #115 (line in Coconut source)
    """
    The point with these coordinates, whose type depends on how many there are.
    """  #118 (line in Coconut source)
    return _coconut_tail_call_of((_KINDS[len(coords)] if len(coords) <= 4 else PointN))(*coords)  #119 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(point)  #115 (line in Coconut source)


@_coconut_tco  #122 (line in Coconut source)
def pointAtVector(v: T.Any) -> T.Any:  #122 (line in Coconut source)
    """
    Point :: Vector d r -> Point d r
    -- the point that's at a vector from the origin
    """  #126 (line in Coconut source)
    return _coconut_tail_call_of(point)(*toList(v))  #127 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pointAtVector)  #122 (line in Coconut source)


@_coconut_tco  #130 (line in Coconut source)
def origin(dimensions: int) -> T.Any:  #130 (line in Coconut source)
    """
    origin :: (Arity d, Num r) => Point d r
    """  #133 (line in Coconut source)
    return _coconut_tail_call_of(point)(*([0,] * dimensions))  #134 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(origin)  #130 (line in Coconut source)


@_coconut_tco  #137 (line in Coconut source)
def pointFromList(dimensions: int, coords: _coconut.typing.Iterable[T.Any]) -> Maybe[T.Any]:  #137 (line in Coconut source)
    """
    pointFromList :: Arity d => [r] -> Maybe (Point d r)
    -- nothing if there are fewer or more of them than that
    """  #141 (line in Coconut source)
    _coconut_where_found_0 = list(coords)  #143 (line in Coconut source)


    if len(_coconut_where_found_0) == dimensions:  #142 (line in Coconut source)
        return _coconut_tail_call_of(Just)(point(*_coconut_where_found_0))  #142 (line in Coconut source)
    return nothing  #142 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(pointFromList)  #137 (line in Coconut source)


@_coconut_tco  #146 (line in Coconut source)
def projectPoint(dimensions: int, p: T.Any) -> T.Any:  #146 (line in Coconut source)
    """
    projectPoint :: (Arity i, Arity d, i <= d) => Point d r -> Point i r
    -- the point's first few coordinates
    """  #150 (line in Coconut source)
    return _coconut_tail_call_of(point)(*p._coords()[:dimensions])  #151 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(projectPoint)  #146 (line in Coconut source)


@_coconut_tco  #154 (line in Coconut source)
def _same(p: T.Any, q: T.Any) -> T.Any:  #154 (line in Coconut source)
    from prelude.Data.Intersection import NoIntersection  #155 (line in Coconut source)

    if p == q:  #157 (line in Coconut source)
        return p  #157 (line in Coconut source)
    return _coconut_tail_call_of(NoIntersection)()  #157 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_same)  #154 (line in Coconut source)


@_coconut_tco  #160 (line in Coconut source)
def _with(p: T.Any, i: int, x: T.Any) -> T.Any:  #160 (line in Coconut source)
    return _coconut_tail_call_of(point)(  #160 (line in Coconut source)
        *p._coords()[:i], x, *p._coords()[i + 1:])  #161 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with)  #160 (line in Coconut source)


@_coconut_tco  #165 (line in Coconut source)
def coord(i: int) -> T.Any:  #165 (line in Coconut source)
    """
    coord :: (1 <= i, i <= d, KnownNat i, Arity d) => Lens' (Point d r) r
    -- a coordinate, counted from 1, as a lens
    """  #169 (line in Coconut source)
    return _coconut_tail_call_of(lens)((lambda p: p._coords()[i - 1]), lambda p, x: _with(p, i - 1, x))  #170 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(coord)  #165 (line in Coconut source)


unsafeCoord = coord  #173 (line in Coconut source)

xCoord = coord(1)  #175 (line in Coconut source)

yCoord = coord(2)  #177 (line in Coconut source)

zCoord = coord(3)  #179 (line in Coconut source)

vector_ = lens(((lambda _coconut_obj: _coconut_obj.vector) if TYPE_CHECKING else _coconut.operator.attrgetter("vector")), lambda _, v: pointAtVector(v))  #181 (line in Coconut source)


def squaredEuclideanDist(p: T.Any, q: T.Any) -> T.Any:  #184 (line in Coconut source)
    """
    squaredEuclideanDist :: (Num r, Arity d) => Point d r -> Point d r -> r
    """  #187 (line in Coconut source)
    return sum(((a - b) * (a - b) for a, b in zip(coreOf(p)._coords(), coreOf(q)._coords())))  #188 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(squaredEuclideanDist)  #184 (line in Coconut source)


@_coconut_tco  #191 (line in Coconut source)
def euclideanDist(p: T.Any, q: T.Any) -> T.Any:  #191 (line in Coconut source)
    """
    euclideanDist :: (Floating r, Arity d) => Point d r -> Point d r -> r
    """  #194 (line in Coconut source)
    return _coconut_tail_call_of(sqrt)(squaredEuclideanDist(p, q))  #195 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(euclideanDist)  #191 (line in Coconut source)


@_coconut_tco  #198 (line in Coconut source)
def cmpByDistanceTo(center: T.Any, p: T.Any, q: T.Any) -> Ordering:  #198 (line in Coconut source)
    """
    cmpByDistanceTo :: (Ord r, Num r, Arity d) => Point d r -> Point d r -> Point d r -> Ordering
    -- which of two points is closer to the first one
    """  #202 (line in Coconut source)
    return _coconut_tail_call_of(compare)(squaredEuclideanDist(center, p), squaredEuclideanDist(center, q))  #203 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cmpByDistanceTo)  #198 (line in Coconut source)


@_coconut_tco  #206 (line in Coconut source)
def cmpInDirection(direction: T.Any, p: T.Any, q: T.Any) -> Ordering:  #206 (line in Coconut source)
    """
    cmpInDirection :: (Ord r, Num r) => Vector 2 r -> Point 2 r -> Point 2 r -> Ordering
    -- which of two points is further in a direction
    """  #210 (line in Coconut source)
    return _coconut_tail_call_of(compare)(_along(direction, p), _along(direction, q))  #211 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cmpInDirection)  #206 (line in Coconut source)


def _along(v: T.Any, p: T.Any) -> T.Any:  #214 (line in Coconut source)
    return sum(  #214 (line in Coconut source)
        (a * b for a, b in zip(toList(v), coreOf(p)._coords())))  #215 (line in Coconut source)


# Orientation.


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_along)  #214 (line in Coconut source)


@deriving(Ord, Read)  #222 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('CCW_'))  #223 (line in Coconut source)
class _coconut_union_CCW_(_coconut.union_base):  #223 (line in Coconut source)
    """
    data CCW = CW | CoLinear | CCW
    -- which way a path turns: clockwise, not at all, or counterclockwise
    """  #227 (line in Coconut source)
    __slots__ = ()  #223 (line in Coconut source)
    if TYPE_CHECKING:  #223 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[CW], _coconut.typing.Type[CoLinear], _coconut.typing.Type[CCW]], ...]]'  #223 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_CCW_]]'  #223 (line in Coconut source)
    else:  #223 (line in Coconut source)
        _coconut_union_variants = ('CW', 'CoLinear', 'CCW')  #223 (line in Coconut source)
class CW(_coconut_union_CCW_, _coconut.collections.namedtuple("CW", ()), _coconut.union_variant):  #228 (line in Coconut source)
    __slots__ = ()  #228 (line in Coconut source)
    _coconut_is_data = True  #228 (line in Coconut source)
    __match_args__ = ()  #228 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #228 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #228 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #228 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #228 (line in Coconut source)
    def __eq__(self, other):  #228 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #228 (line in Coconut source)
    def __hash__(self):  #228 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #228 (line in Coconut source)
    if not TYPE_CHECKING:  #228 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #228 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #228 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #228 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #228 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #228 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #228 (line in Coconut source)

class CoLinear(_coconut_union_CCW_, _coconut.collections.namedtuple("CoLinear", ()), _coconut.union_variant):  #229 (line in Coconut source)
    __slots__ = ()  #229 (line in Coconut source)
    _coconut_is_data = True  #229 (line in Coconut source)
    __match_args__ = ()  #229 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #229 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #229 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #229 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #229 (line in Coconut source)
    def __eq__(self, other):  #229 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #229 (line in Coconut source)
    def __hash__(self):  #229 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #229 (line in Coconut source)
    if not TYPE_CHECKING:  #229 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #229 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #229 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #229 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #229 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #229 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #229 (line in Coconut source)

class CCW(_coconut_union_CCW_, _coconut.collections.namedtuple("CCW", ()), _coconut.union_variant):  #230 (line in Coconut source)
    __slots__ = ()  #230 (line in Coconut source)
    _coconut_is_data = True  #230 (line in Coconut source)
    __match_args__ = ()  #230 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #230 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #230 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #230 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #230 (line in Coconut source)
    def __eq__(self, other):  #230 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #230 (line in Coconut source)
    def __hash__(self):  #230 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #230 (line in Coconut source)
    if not TYPE_CHECKING:  #230 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #230 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #230 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #230 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #230 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #230 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #230 (line in Coconut source)



if TYPE_CHECKING:  #223 (line in Coconut source)
    CCW_: _coconut.typing.TypeAlias = CW | CoLinear | CCW  #223 (line in Coconut source)
else:  #223 (line in Coconut source)
    _coconut_union_CCW_.__union_variants__ = (CW, CoLinear, CCW)  #223 (line in Coconut source)
    _coconut_union_CCW_.__union__ = _coconut_union_CCW_  #223 (line in Coconut source)
    CCW_ = _coconut_union_CCW_  #223 (line in Coconut source)

def turn(p: T.Any, q: T.Any, r: T.Any) -> T.Any:  #233 (line in Coconut source)
    """
    A number that's positive if going from p by way of q to r turns left, and negative if
    it turns right. It's twice the area of the triangle.
    """  #237 (line in Coconut source)
    a, b, c = coreOf(p), coreOf(q), coreOf(r)  #238 (line in Coconut source)
    return (b.x - a.x) * (c.y - a.y) - (b.y - a.y) * (c.x - a.x)  #239 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(turn)  #233 (line in Coconut source)


def ccw(p: T.Any, q: T.Any, r: T.Any) -> CCW_:  #242 (line in Coconut source)
    """
    ccw :: (Ord r, Num r) => Point 2 r -> Point 2 r -> Point 2 r -> CCW
    -- which way a path that goes from p by way of q to r turns
    """  #246 (line in Coconut source)
    _coconut_where_turned_0 = turn(p, q, r)  #248 (line in Coconut source)


    return (CCW() if _coconut_where_turned_0 > 0 else CW() if _coconut_where_turned_0 < 0 else CoLinear())  #247 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(ccw)  #242 (line in Coconut source)


def isCoLinear(p: T.Any, q: T.Any, r: T.Any) -> bool:  #251 (line in Coconut source)
    """
    isCoLinear :: (Eq r, Num r) => Point 2 r -> Point 2 r -> Point 2 r -> Bool
    """  #254 (line in Coconut source)
    return turn(p, q, r) == 0  #255 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isCoLinear)  #251 (line in Coconut source)


def _half(start: T.Any, v: T.Any) -> int:  #258 (line in Coconut source)
    """
    Where a direction is when going around from another one: 0 if it has no length, 1 if
    it's the same, 2 in the next half turn, 3 opposite, and 4 after that.
    """  #262 (line in Coconut source)
    side = start.x * v.y - start.y * v.x  #263 (line in Coconut source)
    ahead = start.x * v.x + start.y * v.y  #264 (line in Coconut source)
    return (  #265 (line in Coconut source)
        2 if side > 0  #266 (line in Coconut source)
        else 4 if side < 0  #267 (line in Coconut source)
        else 1 if ahead > 0  #268 (line in Coconut source)
        else 3 if ahead < 0  #269 (line in Coconut source)
        else 0)  #270 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_half)  #258 (line in Coconut source)


@_coconut_tco  #274 (line in Coconut source)
def ccwCmpAroundWith(start: T.Any, center: T.Any, p: T.Any, q: T.Any) -> Ordering:  #274 (line in Coconut source)
    """
    ccwCmpAroundWith :: (Ord r, Num r) => Vector 2 r -> Point 2 r -> Point 2 r -> Point 2 r -> Ordering
    -- which of two points comes first when going counterclockwise around the center, from
    -- the direction that's given
    """  #279 (line in Coconut source)
    u, v = coreOf(p) - coreOf(center), coreOf(q) - coreOf(center)  #280 (line in Coconut source)
    i, j = _half(start, u), _half(start, v)  #281 (line in Coconut source)
    side = u.x * v.y - u.y * v.x  #282 (line in Coconut source)
    if i != j:  #283 (line in Coconut source)
        return _coconut_tail_call_of(compare)(i, j)  #283 (line in Coconut source)
    if side > 0:  #283 (line in Coconut source)
        return _coconut_tail_call_of(LT)()  #283 (line in Coconut source)
    if side < 0:  #283 (line in Coconut source)
        return _coconut_tail_call_of(GT)()  #283 (line in Coconut source)
    return _coconut_tail_call_of(EQ)()  #283 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ccwCmpAroundWith)  #274 (line in Coconut source)


@_coconut_tco  #286 (line in Coconut source)
def cwCmpAroundWith(start: T.Any, center: T.Any, p: T.Any, q: T.Any) -> Ordering:  #286 (line in Coconut source)
    """
    cwCmpAroundWith :: (Ord r, Num r) => Vector 2 r -> Point 2 r -> Point 2 r -> Point 2 r -> Ordering
    -- the opposite order
    """  #290 (line in Coconut source)
    return _coconut_tail_call_of(ccwCmpAroundWith)(start, center, q, p)  #291 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cwCmpAroundWith)  #286 (line in Coconut source)


@_coconut_tco  #294 (line in Coconut source)
def ccwCmpAround(center: T.Any, p: T.Any, q: T.Any) -> Ordering:  #294 (line in Coconut source)
    """
    ccwCmpAround :: (Num r, Ord r) => Point 2 r -> Point 2 r -> Point 2 r -> Ordering
    -- starting to the right of the center
    """  #298 (line in Coconut source)
    return _coconut_tail_call_of(ccwCmpAroundWith)(point(1, 0), center, p, q)  #299 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ccwCmpAround)  #294 (line in Coconut source)


@_coconut_tco  #302 (line in Coconut source)
def cwCmpAround(center: T.Any, p: T.Any, q: T.Any) -> Ordering:  #302 (line in Coconut source)
    """
    cwCmpAround :: (Num r, Ord r) => Point 2 r -> Point 2 r -> Point 2 r -> Ordering
    """  #305 (line in Coconut source)
    return _coconut_tail_call_of(ccwCmpAround)(center, q, p)  #306 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cwCmpAround)  #302 (line in Coconut source)


def _sign(order: Ordering) -> int:  #309 (line in Coconut source)
    return (-1 if (isinstance)(order, LT) else 1 if (isinstance)(order, GT) else 0)  #310 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sign)  #309 (line in Coconut source)


def sortedBy(cmp: _coconut.typing.Callable[[T.Any, T.Any], Ordering], xs: _coconut.typing.Iterable[T.Any]) -> T.List[T.Any]:  #314 (line in Coconut source)
    """
    sortBy :: (a -> a -> Ordering) -> [a] -> [a]
    """  #317 (line in Coconut source)
    return sorted(xs, key=cmp_to_key(lambda x, y: _sign(cmp(x, y))))  #318 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sortedBy)  #314 (line in Coconut source)


@_coconut_tco  #321 (line in Coconut source)
def sortAroundWith(start: T.Any, center: T.Any, points: _coconut.typing.Iterable[T.Any]) -> T.List[T.Any]:  #321 (line in Coconut source)
    """
    The points in the order that they're in when going counterclockwise around the center
    from a direction, those that are closer first.
    """  #325 (line in Coconut source)
    return _coconut_tail_call_of(sortedBy)(  #326 (line in Coconut source)
        lambda p, q: _then(  #327 (line in Coconut source)
            ccwCmpAroundWith(start, center, p, q), cmpByDistanceTo(center, p, q)),  #328 (line in Coconut source)
        points)  #330 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sortAroundWith)  #321 (line in Coconut source)


def _then(first: Ordering, second: Ordering) -> Ordering:  #334 (line in Coconut source)
    return (second if (isinstance)(first, EQ) else first)  #335 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_then)  #334 (line in Coconut source)


@_coconut_tco  #339 (line in Coconut source)
def sortAround(center: T.Any, points: _coconut.typing.Iterable[T.Any]) -> T.List[T.Any]:  #339 (line in Coconut source)
    """
    sortAround :: (Ord r, Num r) => Point 2 r -> [Point 2 r] -> [Point 2 r]
    -- from the right of the center
    """  #343 (line in Coconut source)
    return _coconut_tail_call_of(sortAroundWith)(point(1, 0), center, points)  #344 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sortAround)  #339 (line in Coconut source)


def insertIntoCyclicOrder(center: T.Any, p: T.Any, points: _coconut.typing.Iterable[T.Any]) -> T.List[T.Any]:  #347 (line in Coconut source)
    """
    insertIntoCyclicOrder :: (Ord r, Num r) => Point 2 r :+ q -> Point 2 r :+ p -> CList (Point 2 r :+ p) -> CList (Point 2 r :+ p)
    -- points that are in order around the center, from wherever, with one more in its place
    """  #351 (line in Coconut source)
    given = list(points)  #352 (line in Coconut source)
    places = [  #353 (line in Coconut source)
        i  #354 (line in Coconut source)
        for i in range(len(given))  #355 (line in Coconut source)
        if _between(center, given[i - 1], p, given[i])]  #356 (line in Coconut source)
    i = places[0] if places else 0  #358 (line in Coconut source)
    return [*given[:i], p, *given[i:]]  #359 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insertIntoCyclicOrder)  #347 (line in Coconut source)


def _between(center: T.Any, before: T.Any, p: T.Any, after: T.Any) -> bool:  #362 (line in Coconut source)
    _coconut_where_start_0 = coreOf(before) - coreOf(center)  #368 (line in Coconut source)


    return (_sign(_around(_coconut_where_start_0, center, before, p)) <= 0  #363 (line in Coconut source)
        and _sign(_around(_coconut_where_start_0, center, p, after)) < 0  #364 (line in Coconut source)
        or _sign(_around(_coconut_where_start_0, center, before, after)) >= 0  #365 (line in Coconut source)
        and _sign(_around(_coconut_where_start_0, center, before, p)) <= 0)  #366 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_between)  #362 (line in Coconut source)


@_coconut_tco  #371 (line in Coconut source)
def _around(start: T.Any, center: T.Any, p: T.Any, q: T.Any) -> Ordering:  #371 (line in Coconut source)
    return _coconut_tail_call_of(_then)(  #371 (line in Coconut source)
        ccwCmpAroundWith(start, center, p, q), cmpByDistanceTo(center, p, q))  #372 (line in Coconut source)


# Quadrants.


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_around)  #371 (line in Coconut source)


@deriving(Ord, Read, Enum, Bounded)  #379 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('Quadrant'))  #380 (line in Coconut source)
class _coconut_union_Quadrant(_coconut.union_base):  #380 (line in Coconut source)
    """
    data Quadrant = TopRight | TopLeft | BottomLeft | BottomRight
    """  #383 (line in Coconut source)
    __slots__ = ()  #380 (line in Coconut source)
    if TYPE_CHECKING:  #380 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[TopRight], _coconut.typing.Type[TopLeft], _coconut.typing.Type[BottomLeft], _coconut.typing.Type[BottomRight]], ...]]'  #380 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Quadrant]]'  #380 (line in Coconut source)
    else:  #380 (line in Coconut source)
        _coconut_union_variants = ('TopRight', 'TopLeft', 'BottomLeft', 'BottomRight')  #380 (line in Coconut source)
class TopRight(_coconut_union_Quadrant, _coconut.collections.namedtuple("TopRight", ()), _coconut.union_variant):  #384 (line in Coconut source)
    __slots__ = ()  #384 (line in Coconut source)
    _coconut_is_data = True  #384 (line in Coconut source)
    __match_args__ = ()  #384 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #384 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #384 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #384 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #384 (line in Coconut source)
    def __eq__(self, other):  #384 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #384 (line in Coconut source)
    def __hash__(self):  #384 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #384 (line in Coconut source)
    if not TYPE_CHECKING:  #384 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #384 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #384 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #384 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #384 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #384 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #384 (line in Coconut source)

class TopLeft(_coconut_union_Quadrant, _coconut.collections.namedtuple("TopLeft", ()), _coconut.union_variant):  #385 (line in Coconut source)
    __slots__ = ()  #385 (line in Coconut source)
    _coconut_is_data = True  #385 (line in Coconut source)
    __match_args__ = ()  #385 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #385 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #385 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #385 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #385 (line in Coconut source)
    def __eq__(self, other):  #385 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #385 (line in Coconut source)
    def __hash__(self):  #385 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #385 (line in Coconut source)
    if not TYPE_CHECKING:  #385 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #385 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #385 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #385 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #385 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #385 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #385 (line in Coconut source)

class BottomLeft(_coconut_union_Quadrant, _coconut.collections.namedtuple("BottomLeft", ()), _coconut.union_variant):  #386 (line in Coconut source)
    __slots__ = ()  #386 (line in Coconut source)
    _coconut_is_data = True  #386 (line in Coconut source)
    __match_args__ = ()  #386 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #386 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #386 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #386 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #386 (line in Coconut source)
    def __eq__(self, other):  #386 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #386 (line in Coconut source)
    def __hash__(self):  #386 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #386 (line in Coconut source)
    if not TYPE_CHECKING:  #386 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #386 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #386 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #386 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #386 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #386 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #386 (line in Coconut source)

class BottomRight(_coconut_union_Quadrant, _coconut.collections.namedtuple("BottomRight", ()), _coconut.union_variant):  #387 (line in Coconut source)
    __slots__ = ()  #387 (line in Coconut source)
    _coconut_is_data = True  #387 (line in Coconut source)
    __match_args__ = ()  #387 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #387 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #387 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #387 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #387 (line in Coconut source)
    def __eq__(self, other):  #387 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #387 (line in Coconut source)
    def __hash__(self):  #387 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #387 (line in Coconut source)
    if not TYPE_CHECKING:  #387 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #387 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #387 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #387 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #387 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #387 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #387 (line in Coconut source)



if TYPE_CHECKING:  #380 (line in Coconut source)
    Quadrant: _coconut.typing.TypeAlias = TopRight | TopLeft | BottomLeft | BottomRight  #380 (line in Coconut source)
else:  #380 (line in Coconut source)
    _coconut_union_Quadrant.__union_variants__ = (TopRight, TopLeft, BottomLeft, BottomRight)  #380 (line in Coconut source)
    _coconut_union_Quadrant.__union__ = _coconut_union_Quadrant  #380 (line in Coconut source)
    Quadrant = _coconut_union_Quadrant  #380 (line in Coconut source)

def quadrantWith(center: T.Any, p: T.Any) -> Quadrant:  #390 (line in Coconut source)
    """
    quadrantWith :: (Ord r, 1 <= d, 2 <= d, Arity d) => Point d r :+ q -> Point d r :+ p -> Quadrant
    -- which quadrant a point is in, as seen from the center. A point on the line between
    -- two of them is in the one that's clockwise of it, except on the right side, where
    -- it's in TopRight
    """  #396 (line in Coconut source)
    _coconut_where_dx_0 = coreOf(p).x - coreOf(center).x  #403 (line in Coconut source)
    _coconut_where_dy_0 = coreOf(p).y - coreOf(center).y  #404 (line in Coconut source)


    return (  #397 (line in Coconut source)
        TopRight() if (_coconut_where_dx_0 > 0 and _coconut_where_dy_0 >= 0) or (_coconut_where_dx_0 == 0 and _coconut_where_dy_0 == 0)  #398 (line in Coconut source)
        else TopLeft() if _coconut_where_dy_0 > 0  #399 (line in Coconut source)
        else BottomLeft() if _coconut_where_dx_0 < 0  #400 (line in Coconut source)
        else BottomRight())  #401 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(quadrantWith)  #390 (line in Coconut source)


@_coconut_tco  #407 (line in Coconut source)
def quadrant(p: T.Any) -> Quadrant:  #407 (line in Coconut source)
    """
    quadrant :: (Ord r, Num r, 1 <= d, 2 <= d, Arity d) => Point d r :+ p -> Quadrant
    """  #410 (line in Coconut source)
    return _coconut_tail_call_of(quadrantWith)(point(0, 0), p)  #411 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(quadrant)  #407 (line in Coconut source)


def partitionIntoQuadrants(  #414 (line in Coconut source)
    center: T.Any,  #415 (line in Coconut source)
    points: _coconut.typing.Iterable[T.Any]) -> (  #416 (line in Coconut source)
    _coconut.typing.Tuple[T.List[T.Any], T.List[T.Any], T.List[T.Any], T.List[T.Any]]):  #417 (line in Coconut source)
    """
    partitionIntoQuadrants :: (Ord r, 1 <= d, 2 <= d, Arity d) => Point d r :+ q -> [Point d r :+ p] -> ([Point d r :+ p], [Point d r :+ p], [Point d r :+ p], [Point d r :+ p])
    -- those at the top left, top right, bottom left, and bottom right of the center.
    -- What's neither above nor below counts as above, and what's straight above or below
    -- as right of it
    """  #423 (line in Coconut source)
    c = coreOf(center)  #424 (line in Coconut source)
    given = [(p, coreOf(p).x < c.x, coreOf(p).y < c.y) for p in points]  #425 (line in Coconut source)
    return (  #426 (line in Coconut source)
        [p for p, left, low in given if left and not low],  #427 (line in Coconut source)
        [p for p, left, low in given if not left and not low],  #428 (line in Coconut source)
        [p for p, left, low in given if left and low],  #429 (line in Coconut source)
        [p for p, left, low in given if not left and low])  #430 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(partitionIntoQuadrants)  #414 (line in Coconut source)


@_coconut_tco  #434 (line in Coconut source)
def pmap(func: _coconut.typing.Callable[[T.Any], T.Any], x: T.Any) -> T.Any:  #434 (line in Coconut source)
    """
    pmap :: PointFunctor g => (Point (Dimension (g r)) r -> Point (Dimension (g s)) s) -> g r -> g s
    -- applies a function to every point that something is made from, by its `__pmap__`
    """  #438 (line in Coconut source)
    if (_coconut.isinstance)(coreOf(x), Point):  #439 (line in Coconut source)
        return _coconut_tail_call_of(overCore)(func, x)  #439 (line in Coconut source)
    return _coconut_tail_call_of(x.__pmap__)(func)  #439 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pmap)  #434 (line in Coconut source)


__all__ = [  #442 (line in Coconut source)
    "BottomLeft",  #443 (line in Coconut source)
    "BottomRight",  #444 (line in Coconut source)
    "CCW",  #445 (line in Coconut source)
    "ccw",  #446 (line in Coconut source)
    "CCW_",  #447 (line in Coconut source)
    "ccwCmpAround",  #448 (line in Coconut source)
    "ccwCmpAroundWith",  #449 (line in Coconut source)
    "cmpByDistanceTo",  #450 (line in Coconut source)
    "cmpInDirection",  #451 (line in Coconut source)
    "CoLinear",  #452 (line in Coconut source)
    "coord",  #453 (line in Coconut source)
    "CW",  #454 (line in Coconut source)
    "cwCmpAround",  #455 (line in Coconut source)
    "cwCmpAroundWith",  #456 (line in Coconut source)
    "euclideanDist",  #457 (line in Coconut source)
    "insertIntoCyclicOrder",  #458 (line in Coconut source)
    "isCoLinear",  #459 (line in Coconut source)
    "origin",  #460 (line in Coconut source)
    "partitionIntoQuadrants",  #461 (line in Coconut source)
    "pmap",  #462 (line in Coconut source)
    "Point",  #463 (line in Coconut source)
    "point",  #464 (line in Coconut source)
    "Point1",  #465 (line in Coconut source)
    "Point2",  #466 (line in Coconut source)
    "Point3",  #467 (line in Coconut source)
    "Point4",  #468 (line in Coconut source)
    "pointAtVector",  #469 (line in Coconut source)
    "pointFromList",  #470 (line in Coconut source)
    "PointN",  #471 (line in Coconut source)
    "projectPoint",  #472 (line in Coconut source)
    "Quadrant",  #473 (line in Coconut source)
    "quadrant",  #474 (line in Coconut source)
    "quadrantWith",  #475 (line in Coconut source)
    "sortAround",  #476 (line in Coconut source)
    "sortAroundWith",  #477 (line in Coconut source)
    "sortedBy",  #478 (line in Coconut source)
    "squaredEuclideanDist",  #479 (line in Coconut source)
    "TopLeft",  #480 (line in Coconut source)
    "TopRight",  #481 (line in Coconut source)
    "turn",  #482 (line in Coconut source)
    "unsafeCoord",  #483 (line in Coconut source)
    "vector_",  #484 (line in Coconut source)
    "xCoord",  #485 (line in Coconut source)
    "yCoord",  #486 (line in Coconut source)
    "zCoord"]  #487 (line in Coconut source)
