#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x70f3f48a

# Compiled with Coconut version 3.4.0-post_dev140
# This file was compiled from ../../../prelude-source/Data/KdMap/Static.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.KdMap.Static (the kdt package): a map from points, in any number of
dimensions, that finds the nearest ones to another point, or those in some
range, without looking at all of them.

    data Place(lat: float, lon: float)

    places = build(tuple, [(Place(52.5, 13.4), "Berlin"), (Place(48.9, 2.4), "Paris")])
    nearest(places, Place(50, 4))      # (Place(48.9, 2.4), "Paris")
    kNearest(places, 2, Place(50, 4))  # both, the nearest first

The first argument is a function to a point's coordinates, for which tuple is
enough if it has nothing else in it. Another distance than the usual one can be
given to buildWithDist. It has to be squared, and never less than the square of
the difference along any one axis.

Import it qualified. Many points at the same place are no problem, and neither
are those that insertUnbalanced adds in order, except that looking for them
gets slow; Data.KdMap.Dynamic is for adding many.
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



if TYPE_CHECKING:  #22 (line in Coconut source)
    import typing as T  #22 (line in Coconut source)
else:  #22 (line in Coconut source)
    try:  #22 (line in Coconut source)
        T = _coconut.typing  #22 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #22 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #22 (line in Coconut source)

from prelude.base.classes import fmap  #24 (line in Coconut source)
from prelude.base.foldable import mapM  #25 (line in Coconut source)
from prelude.base.show import show  #26 (line in Coconut source)
from prelude.base.types import error  #27 (line in Coconut source)

#: type PointAsListFn a p = p -> [a]
_coconut_typevar_P_0 = _coconut.typing.TypeVar("_coconut_typevar_P_0", infer_variance=True)  #30 (line in Coconut source)
if TYPE_CHECKING:  #30 (line in Coconut source)
    PointAsListFn = _coconut.TypeAliasType("PointAsListFn", '_coconut.typing.Callable[[_coconut_typevar_P_0], _coconut.typing.Iterable[T.Any]]', type_params=(_coconut_typevar_P_0,))  # type: _coconut.typing.TypeAlias  #30 (line in Coconut source)
else:  #30 (line in Coconut source)
    PointAsListFn = _coconut_type_alias('PointAsListFn', '_coconut.typing.Callable[[_coconut_typevar_P_0], _coconut.typing.Iterable[T.Any]]', _coconut.globals(), None, None, (_coconut_typevar_P_0,))  #30 (line in Coconut source)


#: type SquaredDistanceFn a p = p -> p -> a
_coconut_typevar_P_1 = _coconut.typing.TypeVar("_coconut_typevar_P_1", infer_variance=True)  #33 (line in Coconut source)
if TYPE_CHECKING:  #33 (line in Coconut source)
    SquaredDistanceFn = _coconut.TypeAliasType("SquaredDistanceFn", '_coconut.typing.Callable[[_coconut_typevar_P_1, _coconut_typevar_P_1], T.Any]', type_params=(_coconut_typevar_P_1,))  # type: _coconut.typing.TypeAlias  #33 (line in Coconut source)
else:  #33 (line in Coconut source)
    SquaredDistanceFn = _coconut_type_alias('SquaredDistanceFn', '_coconut.typing.Callable[[_coconut_typevar_P_1, _coconut_typevar_P_1], T.Any]', _coconut.globals(), None, None, (_coconut_typevar_P_1,))  #33 (line in Coconut source)



class _Node(_coconut.NamedTuple("_Node", [("i", 'int'), ("axisValue", 'T.Any'), ("left", '_coconut.typing.Optional[_Node]'), ("right", '_coconut.typing.Optional[_Node]')])):  #36 (line in Coconut source)
    """
    A point, by its position in the map. Those on its left are nowhere above
    it along one axis, and those on its right nowhere below, and the axis is
    another one for each level.
    """  #41 (line in Coconut source)


    __slots__ = ()  #36 (line in Coconut source)
    _coconut_is_data = True  #36 (line in Coconut source)
    __match_args__ = ('i', 'axisValue', 'left', 'right')  #36 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #36 (line in Coconut source)
    def __eq__(self, other):  #36 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #36 (line in Coconut source)
    def __hash__(self):  #36 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #36 (line in Coconut source)
    if not TYPE_CHECKING:  #36 (line in Coconut source)
        i: int  #36 (line in Coconut source)
        axisValue: T.Any  #36 (line in Coconut source)
        left: _coconut.typing.Optional[_Node]  #36 (line in Coconut source)
        right: _coconut.typing.Optional[_Node]  #36 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #36 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #36 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #36 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #36 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #36 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (i, axisValue, left, right,) = _coconut.data_field_getters(4)  #36 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #36 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('i', 'axisValue', 'left', 'right'))  #36 (line in Coconut source)

_coconut_typevar_P_2 = _coconut.typing.TypeVar("_coconut_typevar_P_2", infer_variance=True)  #44 (line in Coconut source)
_coconut_typevar_V_0 = _coconut.typing.TypeVar("_coconut_typevar_V_0", infer_variance=True)  #44 (line in Coconut source)
_coconut_typevar_W_0 = _coconut.typing.TypeVar("_coconut_typevar_W_0", infer_variance=True)  #56 (line in Coconut source)
if TYPE_CHECKING:  #44 (line in Coconut source)
    class _coconut_data_fields_KdMap(_coconut.typing.Tuple['PointAsListFn[_coconut_typevar_P_2]', 'SquaredDistanceFn[_coconut_typevar_P_2]', 'T.List[_coconut_typevar_P_2]', 'T.List[_coconut_typevar_V_0]', '_coconut.typing.Optional[_Node]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_P_2, _coconut_typevar_V_0]):  #44 (line in Coconut source)
        __match_args__ = ('pointAsList', 'distSqr', 'points', 'values', 'root')  #44 (line in Coconut source)
        def __new__(cls,  #44 (line in Coconut source)
            pointAsList: 'PointAsListFn[_coconut_typevar_P_2]',  #45 (line in Coconut source)
            distSqr: 'SquaredDistanceFn[_coconut_typevar_P_2]',  #46 (line in Coconut source)
            points: 'T.List[_coconut_typevar_P_2]',  #47 (line in Coconut source)
            values: 'T.List[_coconut_typevar_V_0]',  #48 (line in Coconut source)
            root: '_coconut.typing.Optional[_Node]'):  #49 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #44 (line in Coconut source)
        @_coconut.property  #44 (line in Coconut source)
        def pointAsList(self) -> 'PointAsListFn[_coconut_typevar_P_2]':  #44 (line in Coconut source)
            raise _coconut.NotImplementedError()  #44 (line in Coconut source)
        @_coconut.property  #44 (line in Coconut source)
        def distSqr(self) -> 'SquaredDistanceFn[_coconut_typevar_P_2]':  #44 (line in Coconut source)
            raise _coconut.NotImplementedError()  #44 (line in Coconut source)
        @_coconut.property  #44 (line in Coconut source)
        def points(self) -> 'T.List[_coconut_typevar_P_2]':  #44 (line in Coconut source)
            raise _coconut.NotImplementedError()  #44 (line in Coconut source)
        @_coconut.property  #44 (line in Coconut source)
        def values(self) -> 'T.List[_coconut_typevar_V_0]':  #44 (line in Coconut source)
            raise _coconut.NotImplementedError()  #44 (line in Coconut source)
        @_coconut.property  #44 (line in Coconut source)
        def root(self) -> '_coconut.typing.Optional[_Node]':  #44 (line in Coconut source)
            raise _coconut.NotImplementedError()  #44 (line in Coconut source)
else:  #44 (line in Coconut source)
    class _coconut_data_fields_KdMap(_coconut.NamedTuple("KdMap", [("pointAsList", 'PointAsListFn[_coconut_typevar_P_2]'), ("distSqr", 'SquaredDistanceFn[_coconut_typevar_P_2]'), ("points", 'T.List[_coconut_typevar_P_2]'), ("values", 'T.List[_coconut_typevar_V_0]'), ("root", '_coconut.typing.Optional[_Node]')]), _coconut.typing.Generic[_coconut_typevar_P_2, _coconut_typevar_V_0]):  #44 (line in Coconut source)
        __slots__ = ()  #44 (line in Coconut source)
class KdMap(_coconut_data_fields_KdMap[_coconut_typevar_P_2, _coconut_typevar_V_0], _coconut.typing.Generic[_coconut_typevar_P_2, _coconut_typevar_V_0]):  #44 (line in Coconut source)
    """
    data KdMap a p v
    -- Functor, Foldable, and Traversable over the values
    """  #54 (line in Coconut source)

    __slots__ = ()  #44 (line in Coconut source)
    _coconut_is_data = True  #44 (line in Coconut source)
    __match_args__ = ('pointAsList', 'distSqr', 'points', 'values', 'root')  #44 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #44 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #44 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #44 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #44 (line in Coconut source)
    def __eq__(self, other):  #44 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #44 (line in Coconut source)
    def __hash__(self):  #44 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #44 (line in Coconut source)
    if not TYPE_CHECKING:  #44 (line in Coconut source)
        pointAsList: PointAsListFn[_coconut_typevar_P_2]  #44 (line in Coconut source)
        distSqr: SquaredDistanceFn[_coconut_typevar_P_2]  #44 (line in Coconut source)
        points: T.List[_coconut_typevar_P_2]  #44 (line in Coconut source)
        values: T.List[_coconut_typevar_V_0]  #44 (line in Coconut source)
        root: _coconut.typing.Optional[_Node]  #44 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #44 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #44 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #44 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #44 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #44 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (pointAsList, distSqr, points, values, root,) = _coconut.data_field_getters(5)  #44 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #44 (line in Coconut source)

    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_V_0], _coconut_typevar_W_0]) -> KdMap[_coconut_typevar_P_2, _coconut_typevar_W_0]:  #56 (line in Coconut source)
        return T.cast(T.Any, self)._replace(values=[func(v) for v in self.values])  #57 (line in Coconut source)


    def __toList__(self) -> T.List[_coconut_typevar_V_0]:  #59 (line in Coconut source)
        return self.values  #59 (line in Coconut source)


    @_coconut_tco  #61 (line in Coconut source)
    def __traverse__(self, func: T.Any) -> T.Any:  #61 (line in Coconut source)
        return _coconut_tail_call_of(fmap)(  #61 (line in Coconut source)
            lambda values: self._replace(values=list(values)), mapM(func, self.values))  #62 (line in Coconut source)


    def __show__(self) -> str:  #65 (line in Coconut source)
        return f"KdMap {show(assocs(self))}"  #65 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('pointAsList', 'distSqr', 'points', 'values', 'root'))  #65 (line in Coconut source)

_coconut_typevar_P_3 = _coconut.typing.TypeVar("_coconut_typevar_P_3", infer_variance=True)  #68 (line in Coconut source)

def defaultSqrDist(pointAsList: PointAsListFn[_coconut_typevar_P_3]) -> SquaredDistanceFn[_coconut_typevar_P_3]:  #68 (line in Coconut source)
    """
    defaultSqrDist :: Num a => PointAsListFn a p -> SquaredDistanceFn a p
    """  #71 (line in Coconut source)
    return lambda p, q: sum([(a - b)**2 for a, b in zip(pointAsList(p), pointAsList(q))])  #72 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(defaultSqrDist)  #68 (line in Coconut source)


_coconut_typevar_P_4 = _coconut.typing.TypeVar("_coconut_typevar_P_4", infer_variance=True)  #75 (line in Coconut source)

def emptyWithDist(  #75 (line in Coconut source)
    pointAsList: PointAsListFn[_coconut_typevar_P_4],  #76 (line in Coconut source)
    distSqr: SquaredDistanceFn[_coconut_typevar_P_4]  #77 (line in Coconut source)
    ) -> KdMap[_coconut_typevar_P_4, T.Any]:  #78 (line in Coconut source)
    """
    emptyWithDist :: Real a => PointAsListFn a p -> SquaredDistanceFn a p -> KdMap a p v
    """  #81 (line in Coconut source)
    return KdMap(pointAsList, distSqr, [], [], None)  #82 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(emptyWithDist)  #75 (line in Coconut source)


_coconut_typevar_P_5 = _coconut.typing.TypeVar("_coconut_typevar_P_5", infer_variance=True)  #85 (line in Coconut source)

@_coconut_tco  #88 (line in Coconut source)
def empty(pointAsList: PointAsListFn[_coconut_typevar_P_5]) -> KdMap[_coconut_typevar_P_5, T.Any]:  #85 (line in Coconut source)
    """
    empty :: Real a => PointAsListFn a p -> KdMap a p v
    """  #88 (line in Coconut source)
    return _coconut_tail_call_of(emptyWithDist)(pointAsList, defaultSqrDist(pointAsList))  #89 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(empty)  #85 (line in Coconut source)


_coconut_typevar_P_6 = _coconut.typing.TypeVar("_coconut_typevar_P_6", infer_variance=True)  #92 (line in Coconut source)
_coconut_typevar_V_1 = _coconut.typing.TypeVar("_coconut_typevar_V_1", infer_variance=True)  #92 (line in Coconut source)

@_coconut_tco  #99 (line in Coconut source)
def singletonWithDist(  #92 (line in Coconut source)
    pointAsList: PointAsListFn[_coconut_typevar_P_6],  #93 (line in Coconut source)
    distSqr: SquaredDistanceFn[_coconut_typevar_P_6],  #94 (line in Coconut source)
    pair: (_coconut.typing.Tuple[_coconut_typevar_P_6, _coconut_typevar_V_1])  #95 (line in Coconut source)
    ) -> KdMap[_coconut_typevar_P_6, _coconut_typevar_V_1]:  #96 (line in Coconut source)
    """
    singletonWithDist :: Real a => PointAsListFn a p -> SquaredDistanceFn a p -> (p, v) -> KdMap a p v
    """  #99 (line in Coconut source)
    return _coconut_tail_call_of(buildWithDist)(pointAsList, distSqr, [pair,])  #100 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(singletonWithDist)  #92 (line in Coconut source)


_coconut_typevar_P_7 = _coconut.typing.TypeVar("_coconut_typevar_P_7", infer_variance=True)  #103 (line in Coconut source)
_coconut_typevar_V_2 = _coconut.typing.TypeVar("_coconut_typevar_V_2", infer_variance=True)  #103 (line in Coconut source)

@_coconut_tco  #106 (line in Coconut source)
def singleton(pointAsList: PointAsListFn[_coconut_typevar_P_7], pair: (_coconut.typing.Tuple[_coconut_typevar_P_7, _coconut_typevar_V_2])) -> KdMap[_coconut_typevar_P_7, _coconut_typevar_V_2]:  #103 (line in Coconut source)
    """
    singleton :: Real a => PointAsListFn a p -> (p, v) -> KdMap a p v
    """  #106 (line in Coconut source)
    return _coconut_tail_call_of(build)(pointAsList, [pair,])  #107 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(singleton)  #103 (line in Coconut source)


_coconut_typevar_P_8 = _coconut.typing.TypeVar("_coconut_typevar_P_8", infer_variance=True)  #110 (line in Coconut source)
_coconut_typevar_V_3 = _coconut.typing.TypeVar("_coconut_typevar_V_3", infer_variance=True)  #110 (line in Coconut source)

def buildWithDist(  #110 (line in Coconut source)
    pointAsList: PointAsListFn[_coconut_typevar_P_8],  #111 (line in Coconut source)
    distSqr: SquaredDistanceFn[_coconut_typevar_P_8],  #112 (line in Coconut source)
    pairs: _coconut.typing.Iterable[(_coconut.typing.Tuple[_coconut_typevar_P_8, _coconut_typevar_V_3])]  #113 (line in Coconut source)
    ) -> KdMap[_coconut_typevar_P_8, _coconut_typevar_V_3]:  #114 (line in Coconut source)
    """
    buildWithDist :: Real a => PointAsListFn a p -> SquaredDistanceFn a p -> [(p, v)] -> KdMap a p v
    """  #117 (line in Coconut source)
    _coconut_where_items_0 = list(pairs)  #119 (line in Coconut source)
    _coconut_where_points_0 = [p for p, _ in _coconut_where_items_0]  #120 (line in Coconut source)
    _coconut_where_root_0 = _balanced(  #121 (line in Coconut source)
        [tuple(pointAsList(p)) for p in _coconut_where_points_0], 0, list(range(len(_coconut_where_points_0))))  #122 (line in Coconut source)


    return KdMap(pointAsList, distSqr, _coconut_where_points_0, [v for _, v in _coconut_where_items_0], _coconut_where_root_0)  #118 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(buildWithDist)  #110 (line in Coconut source)


_coconut_typevar_P_9 = _coconut.typing.TypeVar("_coconut_typevar_P_9", infer_variance=True)  #126 (line in Coconut source)
_coconut_typevar_V_4 = _coconut.typing.TypeVar("_coconut_typevar_V_4", infer_variance=True)  #126 (line in Coconut source)

@_coconut_tco  #130 (line in Coconut source)
def build(pointAsList: PointAsListFn[_coconut_typevar_P_9], pairs: _coconut.typing.Iterable[(_coconut.typing.Tuple[_coconut_typevar_P_9, _coconut_typevar_V_4])]) -> KdMap[_coconut_typevar_P_9, _coconut_typevar_V_4]:  #126 (line in Coconut source)
    """
    build :: Real a => PointAsListFn a p -> [(p, v)] -> KdMap a p v
    -- from pairs of points and values
    """  #130 (line in Coconut source)
    return _coconut_tail_call_of(buildWithDist)(pointAsList, defaultSqrDist(pointAsList), pairs)  #131 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(build)  #126 (line in Coconut source)


if TYPE_CHECKING:  #134 (line in Coconut source)
    def _balanced(axes: T.List[T.Tuple[T.Any, ...]], depth: int, members: T.List[int]) -> _coconut.typing.Optional[_Node]:  #134 (line in Coconut source)
        """A tree of some points, given the coordinates of all of them."""  #134 (line in Coconut source)

        _coconut.must_not_be_text(_coconut.matched_text((members,)))  #137 (line in Coconut source)
        if _coconut.isinstance(members, _coconut.abc.Sequence) and _coconut.len(members) == 0:  #137 (line in Coconut source)
            return None  #137 (line in Coconut source)
        _coconut_where_axis_0 = depth % len(axes[members[0]])  #145 (line in Coconut source)
        _coconut_where_ordered_0 = sorted(members, key=lambda i: axes[i][_coconut_where_axis_0])  #146 (line in Coconut source)
        _coconut_where_middle_0 = len(members) // 2  #147 (line in Coconut source)


        return _Node(_coconut_where_ordered_0[_coconut_where_middle_0],  #139 (line in Coconut source)
            axes[_coconut_where_ordered_0[_coconut_where_middle_0]][_coconut_where_axis_0],  #141 (line in Coconut source)
            _balanced(axes, depth + 1, _coconut_where_ordered_0[:_coconut_where_middle_0]),  #142 (line in Coconut source)
            _balanced(axes, depth + 1, _coconut_where_ordered_0[_coconut_where_middle_0 + 1:]))  #143 (line in Coconut source)

else:  #134 (line in Coconut source)
    @_coconut_match_params('0 axes, depth, members', {"axes": 'T.List[T.Tuple[T.Any, ...]]', "depth": 'int', "members": 'T.List[int]', "return": '_coconut.typing.Optional[_Node]'})  #134 (line in Coconut source)
    def _balanced(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #134 (line in Coconut source)
        """A tree of some points, given the coordinates of all of them."""  #134 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #134 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #134 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #134 (line in Coconut source)
        if not _coconut_match_check_0:  #137 (line in Coconut source)
            if _coconut_match_args_len == 3:  #137 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[2]  #137 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 0):  #137 (line in Coconut source)
                    if not _coconut_match_kwargs:  #137 (line in Coconut source)
                        _coconut_match_check_0 = True  #137 (line in Coconut source)
            if _coconut_match_check_0:  #137 (line in Coconut source)
                if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #137 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(_, _, [])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #137 (line in Coconut source)

                return None  #137 (line in Coconut source)

        if not _coconut_match_check_0:  #138 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("axes" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("depth" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("members" in _coconut_match_kwargs)):  #138 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("axes")  #138 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("depth")  #138 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("members")  #138 (line in Coconut source)
                _coconut_match_set_name_axes = _coconut_match_temp_1  #138 (line in Coconut source)
                _coconut_match_set_name_depth = _coconut_match_temp_2  #138 (line in Coconut source)
                _coconut_match_set_name_members = _coconut_match_temp_3  #138 (line in Coconut source)
                if not _coconut_match_kwargs:  #138 (line in Coconut source)
                    _coconut_match_check_0 = True  #138 (line in Coconut source)
            if _coconut_match_check_0:  #138 (line in Coconut source)
                axes = _coconut_match_set_name_axes  #138 (line in Coconut source)
                depth = _coconut_match_set_name_depth  #138 (line in Coconut source)
                members = _coconut_match_set_name_members  #138 (line in Coconut source)

                _coconut_where_axis_0 = depth % len(axes[members[0]])  #145 (line in Coconut source)
                _coconut_where_ordered_0 = sorted(members, key=lambda i: axes[i][_coconut_where_axis_0])  #146 (line in Coconut source)
                _coconut_where_middle_0 = len(members) // 2  #147 (line in Coconut source)


                return _Node(_coconut_where_ordered_0[_coconut_where_middle_0],  #139 (line in Coconut source)
                    axes[_coconut_where_ordered_0[_coconut_where_middle_0]][_coconut_where_axis_0],  #141 (line in Coconut source)
                    _balanced(axes, depth + 1, _coconut_where_ordered_0[:_coconut_where_middle_0]),  #142 (line in Coconut source)
                    _balanced(axes, depth + 1, _coconut_where_ordered_0[_coconut_where_middle_0 + 1:]))  #143 (line in Coconut source)


        if _coconut_match_check_0 is False:  #134 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _balanced', _coconut_match_args, _coconut_match_kwargs)  #134 (line in Coconut source)




_coconut_typevar_P_10 = _coconut.typing.TypeVar("_coconut_typevar_P_10", infer_variance=True)  #150 (line in Coconut source)
_coconut_typevar_V_5 = _coconut.typing.TypeVar("_coconut_typevar_V_5", infer_variance=True)  #150 (line in Coconut source)
_coconut_typevar_Q_0 = _coconut.typing.TypeVar("_coconut_typevar_Q_0", infer_variance=True)  #150 (line in Coconut source)
_coconut_typevar_W_1 = _coconut.typing.TypeVar("_coconut_typevar_W_1", infer_variance=True)  #150 (line in Coconut source)

@_coconut_tco  #153 (line in Coconut source)
def insertUnbalanced(kdm: KdMap[_coconut_typevar_P_10, _coconut_typevar_V_5], p: _coconut_typevar_Q_0, v: _coconut_typevar_W_1) -> KdMap[_coconut.Union[_coconut_typevar_P_10, _coconut_typevar_Q_0], _coconut.Union[_coconut_typevar_V_5, _coconut_typevar_W_1]]:  #150 (line in Coconut source)
    """
    insertUnbalanced :: Real a => KdMap a p v -> p -> v -> KdMap a p v
    """  #153 (line in Coconut source)
    return _coconut_tail_call_of(batchInsertUnbalanced)(kdm, [(p, v),])  #154 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insertUnbalanced)  #150 (line in Coconut source)


_coconut_typevar_P_11 = _coconut.typing.TypeVar("_coconut_typevar_P_11", infer_variance=True)  #157 (line in Coconut source)
_coconut_typevar_V_6 = _coconut.typing.TypeVar("_coconut_typevar_V_6", infer_variance=True)  #157 (line in Coconut source)
_coconut_typevar_Q_1 = _coconut.typing.TypeVar("_coconut_typevar_Q_1", infer_variance=True)  #157 (line in Coconut source)
_coconut_typevar_W_2 = _coconut.typing.TypeVar("_coconut_typevar_W_2", infer_variance=True)  #157 (line in Coconut source)

def batchInsertUnbalanced(  #157 (line in Coconut source)
    kdm: KdMap[_coconut_typevar_P_11, _coconut_typevar_V_6],  #158 (line in Coconut source)
    pairs: _coconut.typing.Iterable[(_coconut.typing.Tuple[_coconut_typevar_Q_1, _coconut_typevar_W_2])]  #159 (line in Coconut source)
    ) -> KdMap[_coconut.Union[_coconut_typevar_P_11, _coconut_typevar_Q_1], _coconut.Union[_coconut_typevar_V_6, _coconut_typevar_W_2]]:  #160 (line in Coconut source)
    """
    batchInsertUnbalanced :: Real a => KdMap a p v -> [(p, v)] -> KdMap a p v
    """  #163 (line in Coconut source)
    _coconut_where_items_1 = list(pairs)  #173 (line in Coconut source)
    _coconut_where_points_1 = [*kdm.points, *[p for p, _ in _coconut_where_items_1]]  #174 (line in Coconut source)


    return T.cast(T.Any, kdm)._replace(  #164 (line in Coconut source)
        points=_coconut_where_points_1,  #165 (line in Coconut source)
        values=[*kdm.values, *[v for _, v in _coconut_where_items_1]],  #166 (line in Coconut source)
        root=reduce(  #167 (line in Coconut source)
            lambda root, i: _with_leaf(tuple(kdm.pointAsList(_coconut_where_points_1[i])), i, root, 0, None),  #168 (line in Coconut source)
            range(size(kdm), len(_coconut_where_points_1)),  #169 (line in Coconut source)
            kdm.root))  #170 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(batchInsertUnbalanced)  #157 (line in Coconut source)


@_coconut_tco  #177 (line in Coconut source)
def _with_leaf(  #177 (line in Coconut source)
    axes: T.Tuple[T.Any, ...],  #178 (line in Coconut source)
    i: int,  #179 (line in Coconut source)
    node: _coconut.typing.Optional[_Node],  #180 (line in Coconut source)
    depth: int,  #181 (line in Coconut source)
    above: T.Any  #182 (line in Coconut source)
    ) -> _Node:  #183 (line in Coconut source)
    """Goes down to where a point belongs, noting the way: (node, whether to the left, above)."""  #184 (line in Coconut source)
    while True:  #177 (line in Coconut source)
        here = axes[depth % len(axes)]  #185 (line in Coconut source)
        if node is None:  #186 (line in Coconut source)
            return _coconut_tail_call_of(_rebuilt)(_Node(i, here, None, None), above)  #187 (line in Coconut source)
        to_left = here <= node.axisValue  #188 (line in Coconut source)
        try:  #189 (line in Coconut source)
            _coconut_tre_check_0 = _with_leaf is _coconut_recursive_func_0  #189 (line in Coconut source)
        except _coconut.NameError:  #189 (line in Coconut source)
            _coconut_tre_check_0 = False  #189 (line in Coconut source)
        if not TYPE_CHECKING and _coconut_tre_check_0:  #189 (line in Coconut source)
            (axes, i, node, depth, above,) = (  #189 (line in Coconut source)
                axes, i, node.left if to_left else node.right, depth + 1, (node, to_left, above),)  #190 (line in Coconut source)
            continue  #189 (line in Coconut source)
        else:  #189 (line in Coconut source)
            return _coconut_tail_call_of(_with_leaf)(  #189 (line in Coconut source)
                axes, i, node.left if to_left else node.right, depth + 1, (node, to_left, above))  #190 (line in Coconut source)
        return None  #177 (line in Coconut source)


_coconut_recursive_func_0 = _with_leaf  #177 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_leaf)  #177 (line in Coconut source)


@_coconut_tco  #194 (line in Coconut source)
def _rebuilt(node: _Node, above: T.Any) -> _Node:  #194 (line in Coconut source)
    while True:  #194 (line in Coconut source)
        if above is None:  #195 (line in Coconut source)
            return node  #196 (line in Coconut source)
        parent, to_left, rest = above  #197 (line in Coconut source)
        try:  #198 (line in Coconut source)
            _coconut_tre_check_0 = _rebuilt is _coconut_recursive_func_1  #198 (line in Coconut source)
        except _coconut.NameError:  #198 (line in Coconut source)
            _coconut_tre_check_0 = False  #198 (line in Coconut source)
        if not TYPE_CHECKING and _coconut_tre_check_0:  #198 (line in Coconut source)
            (node, above,) = (  #198 (line in Coconut source)
                parent._replace(left=node) if to_left else parent._replace(right=node), rest,)  #199 (line in Coconut source)
            continue  #198 (line in Coconut source)
        else:  #198 (line in Coconut source)
            return _coconut_tail_call_of(_rebuilt)(  #198 (line in Coconut source)
                parent._replace(left=node) if to_left else parent._replace(right=node), rest)  #199 (line in Coconut source)
        return None  #194 (line in Coconut source)





_coconut_recursive_func_1 = _rebuilt  #194 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_rebuilt)  #194 (line in Coconut source)


# Looking for points:
_coconut_typevar_P_12 = _coconut.typing.TypeVar("_coconut_typevar_P_12", infer_variance=True)  #206 (line in Coconut source)
_coconut_typevar_V_7 = _coconut.typing.TypeVar("_coconut_typevar_V_7", infer_variance=True)  #206 (line in Coconut source)

def _pair(kdm: KdMap[_coconut_typevar_P_12, _coconut_typevar_V_7], i: int) -> (_coconut.typing.Tuple[_coconut_typevar_P_12, _coconut_typevar_V_7]):  #206 (line in Coconut source)
    return (kdm.points[i], kdm.values[i])  #206 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_pair)  #206 (line in Coconut source)


_coconut_typevar_P_13 = _coconut.typing.TypeVar("_coconut_typevar_P_13", infer_variance=True)  #209 (line in Coconut source)
_coconut_typevar_V_8 = _coconut.typing.TypeVar("_coconut_typevar_V_8", infer_variance=True)  #209 (line in Coconut source)

@_coconut_tco  #213 (line in Coconut source)
def nearest(kdm: KdMap[_coconut_typevar_P_13, _coconut_typevar_V_8], query: T.Any) -> (_coconut.typing.Tuple[_coconut_typevar_P_13, _coconut_typevar_V_8]):  #209 (line in Coconut source)
    """
    nearest :: Real a => KdMap a p v -> p -> (p, v)
    -- an error if the map is empty
    """  #213 (line in Coconut source)
    _coconut_where_found_0 = kNearest(kdm, 1, query)  #215 (line in Coconut source)


    if _coconut_where_found_0:  #214 (line in Coconut source)
        return _coconut_where_found_0[0]  #214 (line in Coconut source)
    return _coconut_tail_call_of(error)("Attempted to call nearest on an empty KdMap.")  #214 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(nearest)  #209 (line in Coconut source)


_coconut_typevar_P_14 = _coconut.typing.TypeVar("_coconut_typevar_P_14", infer_variance=True)  #218 (line in Coconut source)
_coconut_typevar_V_9 = _coconut.typing.TypeVar("_coconut_typevar_V_9", infer_variance=True)  #218 (line in Coconut source)

def kNearest(kdm: KdMap[_coconut_typevar_P_14, _coconut_typevar_V_9], k: int, query: T.Any) -> T.List[(_coconut.typing.Tuple[_coconut_typevar_P_14, _coconut_typevar_V_9])]:  #218 (line in Coconut source)
    """
    kNearest :: Real a => KdMap a p v -> Int -> p -> [(p, v)]
    -- the k nearest ones, or all if there are fewer, the nearest first
    """  #222 (line in Coconut source)
    _coconut_where_found_1: T.List[(_coconut.typing.Tuple[T.Any, int])] = _closest(  #224 (line in Coconut source)
        kdm, k, query, tuple(kdm.pointAsList(query)), [], ((0, 0, kdm.root), None)  #225 (line in Coconut source)
        ) if k > 0 else []  #226 (line in Coconut source)


    return [_pair(kdm, i) for _, i in _coconut_where_found_1]  #223 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(kNearest)  #218 (line in Coconut source)


@_coconut_tco  #229 (line in Coconut source)
def _closest(  #229 (line in Coconut source)
    kdm: KdMap[T.Any, T.Any],  #230 (line in Coconut source)
    k: int,  #231 (line in Coconut source)
    query: T.Any,  #232 (line in Coconut source)
    axes: T.Tuple[T.Any, ...],  #233 (line in Coconut source)
    best: T.List[(_coconut.typing.Tuple[T.Any, int])],  #234 (line in Coconut source)
    stack: T.Any  #235 (line in Coconut source)
    ) -> T.List[(_coconut.typing.Tuple[T.Any, int])]:  #236 (line in Coconut source)
    """
    The best k distances of points so far, with what's left to look at: trees,
    each with its depth and the least distance that its points can have.
    """  #240 (line in Coconut source)
    while True:  #229 (line in Coconut source)
        if stack is None:  #241 (line in Coconut source)
            return best  #242 (line in Coconut source)
        (bound, depth, node), rest = stack  #243 (line in Coconut source)
        full = len(best) == k  #244 (line in Coconut source)
        if node is None or (full and bound >= best[-1][0]):  #245 (line in Coconut source)
            try:  #246 (line in Coconut source)
                _coconut_tre_check_0 = _closest is _coconut_recursive_func_2  #246 (line in Coconut source)
            except _coconut.NameError:  #246 (line in Coconut source)
                _coconut_tre_check_0 = False  #246 (line in Coconut source)
            if not TYPE_CHECKING and _coconut_tre_check_0:  #246 (line in Coconut source)
                (kdm, k, query, axes, best, stack,) = (kdm, k, query, axes, best, rest,)  #246 (line in Coconut source)
                continue  #246 (line in Coconut source)
            else:  #246 (line in Coconut source)
                return _coconut_tail_call_of(_closest)(kdm, k, query, axes, best, rest)  #246 (line in Coconut source)

        offset = axes[depth % len(axes)] - node.axisValue  #247 (line in Coconut source)
        distance = kdm.distSqr(kdm.points[node.i], query)  #248 (line in Coconut source)
        near, far = (node.left, node.right) if offset <= 0 else (node.right, node.left)  #249 (line in Coconut source)
        try:  #250 (line in Coconut source)
            _coconut_tre_check_0 = _closest is _coconut_recursive_func_2  #250 (line in Coconut source)
        except _coconut.NameError:  #250 (line in Coconut source)
            _coconut_tre_check_0 = False  #250 (line in Coconut source)
        if not TYPE_CHECKING and _coconut_tre_check_0:  #250 (line in Coconut source)
            (kdm, k, query, axes, best, stack,) = (  #250 (line in Coconut source)
                kdm,  #251 (line in Coconut source)
                k,  #252 (line in Coconut source)
                query,  #253 (line in Coconut source)
                axes,  #254 (line in Coconut source)
                best  #255 (line in Coconut source)
                if full and distance >= best[-1][0]  #256 (line in Coconut source)
                else sorted([*best, (distance, node.i)], key=_coconut.operator.itemgetter((0)))[:k],  #257 (line in Coconut source)
                ((bound, depth + 1, near), ((max(bound, offset**2), depth + 1, far), rest)),)  #258 (line in Coconut source)
            continue  #250 (line in Coconut source)
        else:  #250 (line in Coconut source)
            return _coconut_tail_call_of(_closest)(  #250 (line in Coconut source)
                kdm,  #251 (line in Coconut source)
                k,  #252 (line in Coconut source)
                query,  #253 (line in Coconut source)
                axes,  #254 (line in Coconut source)
                best  #255 (line in Coconut source)
                if full and distance >= best[-1][0]  #256 (line in Coconut source)
                else sorted([*best, (distance, node.i)], key=_coconut.operator.itemgetter((0)))[:k],  #257 (line in Coconut source)
                ((bound, depth + 1, near), ((max(bound, offset**2), depth + 1, far), rest)))  #258 (line in Coconut source)
        return None  #229 (line in Coconut source)


_coconut_recursive_func_2 = _closest  #229 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_closest)  #229 (line in Coconut source)


def _between(  #262 (line in Coconut source)
    lows: T.Tuple[T.Any, ...],  #263 (line in Coconut source)
    highs: T.Tuple[T.Any, ...],  #264 (line in Coconut source)
    root: _coconut.typing.Optional[_Node]  #265 (line in Coconut source)
    ) -> T.List[int]:  #266 (line in Coconut source)
    """Every point in a box, and maybe others, by going down from the root a level at a time."""  #267 (line in Coconut source)
    def _coconut_where_below_0(level: (_coconut.typing.Tuple[int, T.List[_Node]])) -> (_coconut.typing.Tuple[int, T.List[_Node]]):  #269 (line in Coconut source)
        depth, nodes = level  #270 (line in Coconut source)
        low, high = lows[depth % len(lows)], highs[depth % len(highs)]  #271 (line in Coconut source)
        children = [  #272 (line in Coconut source)
            child  #273 (line in Coconut source)
            for node in nodes  #274 (line in Coconut source)
            for child in (  #275 (line in Coconut source)
                node.left if low <= node.axisValue else None,  #276 (line in Coconut source)
                node.right if high >= node.axisValue else None)  #277 (line in Coconut source)
            if child is not None]  #279 (line in Coconut source)
        return depth + 1, children  #281 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_below_0, None, lambda: {"_coconut": lambda: _coconut, "int": lambda: int, "T": lambda: T, "_Node": lambda: _Node})  #269 (line in Coconut source)


    _coconut_where_start_0: T.List[_Node] = [] if root is None else [root,]  #283 (line in Coconut source)
    _coconut_where_levels_0 = takewhile(_coconut.operator.itemgetter((1)), iterate(_coconut_where_below_0, (0, _coconut_where_start_0)))  #284 (line in Coconut source)


    return [node.i for _, nodes in _coconut_where_levels_0 for node in nodes]  #268 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_between)  #262 (line in Coconut source)


_coconut_typevar_P_15 = _coconut.typing.TypeVar("_coconut_typevar_P_15", infer_variance=True)  #287 (line in Coconut source)
_coconut_typevar_V_10 = _coconut.typing.TypeVar("_coconut_typevar_V_10", infer_variance=True)  #287 (line in Coconut source)

def inRadius(kdm: KdMap[_coconut_typevar_P_15, _coconut_typevar_V_10], radius: T.Any, query: T.Any) -> T.List[(_coconut.typing.Tuple[_coconut_typevar_P_15, _coconut_typevar_V_10])]:  #287 (line in Coconut source)
    """
    inRadius :: Real a => KdMap a p v -> a -> p -> [(p, v)]
    -- those that are at most that far away, in any order
    """  #291 (line in Coconut source)
    _coconut_where_axes_0 = tuple(kdm.pointAsList(query))  #301 (line in Coconut source)


    return [  #292 (line in Coconut source)
        _pair(kdm, i)  #293 (line in Coconut source)
        for i in _between(  #294 (line in Coconut source)
            tuple([x - radius for x in _coconut_where_axes_0]),  #295 (line in Coconut source)
            tuple([x + radius for x in _coconut_where_axes_0]),  #296 (line in Coconut source)
            kdm.root)  #297 (line in Coconut source)
        if kdm.distSqr(kdm.points[i], query) <= radius * radius]  #299 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(inRadius)  #287 (line in Coconut source)


_coconut_typevar_P_16 = _coconut.typing.TypeVar("_coconut_typevar_P_16", infer_variance=True)  #304 (line in Coconut source)
_coconut_typevar_V_11 = _coconut.typing.TypeVar("_coconut_typevar_V_11", infer_variance=True)  #304 (line in Coconut source)

def inRange(kdm: KdMap[_coconut_typevar_P_16, _coconut_typevar_V_11], lowers: T.Any, uppers: T.Any) -> T.List[(_coconut.typing.Tuple[_coconut_typevar_P_16, _coconut_typevar_V_11])]:  #304 (line in Coconut source)
    """
    inRange :: Real a => KdMap a p v -> p -> p -> [(p, v)]
    -- those between two corners of a box, with its sides, in any order
    """  #308 (line in Coconut source)
    _coconut_where_lows_0 = tuple(kdm.pointAsList(lowers))  #317 (line in Coconut source)
    _coconut_where_highs_0 = tuple(kdm.pointAsList(uppers))  #318 (line in Coconut source)


    # Everything in a map:


    return [  #309 (line in Coconut source)
        _pair(kdm, i)  #310 (line in Coconut source)
        for i in _between(_coconut_where_lows_0, _coconut_where_highs_0, kdm.root)  #311 (line in Coconut source)
        if all(  #312 (line in Coconut source)
            (low <= x <= high  #313 (line in Coconut source)
            for low, x, high in zip(_coconut_where_lows_0, kdm.pointAsList(kdm.points[i]), _coconut_where_highs_0)))]  #314 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(inRange)  #304 (line in Coconut source)


_coconut_typevar_P_17 = _coconut.typing.TypeVar("_coconut_typevar_P_17", infer_variance=True)  #324 (line in Coconut source)
_coconut_typevar_V_12 = _coconut.typing.TypeVar("_coconut_typevar_V_12", infer_variance=True)  #324 (line in Coconut source)

def assocs(kdm: KdMap[_coconut_typevar_P_17, _coconut_typevar_V_12]) -> T.List[(_coconut.typing.Tuple[_coconut_typevar_P_17, _coconut_typevar_V_12])]:  #324 (line in Coconut source)
    """
    assocs :: KdMap a p v -> [(p, v)]
    -- in the order that they were given in
    """  #328 (line in Coconut source)
    return list(zip(kdm.points, kdm.values))  #329 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(assocs)  #324 (line in Coconut source)


_coconut_typevar_P_18 = _coconut.typing.TypeVar("_coconut_typevar_P_18", infer_variance=True)  #332 (line in Coconut source)

def keys(kdm: KdMap[_coconut_typevar_P_18, T.Any]) -> T.List[_coconut_typevar_P_18]:  #332 (line in Coconut source)
    """
    keys :: KdMap a p v -> [p]
    """  #335 (line in Coconut source)
    return kdm.points  #336 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(keys)  #332 (line in Coconut source)


_coconut_typevar_V_13 = _coconut.typing.TypeVar("_coconut_typevar_V_13", infer_variance=True)  #339 (line in Coconut source)

def elems(kdm: KdMap[T.Any, _coconut_typevar_V_13]) -> T.List[_coconut_typevar_V_13]:  #339 (line in Coconut source)
    """
    elems :: KdMap a p v -> [v]
    """  #342 (line in Coconut source)
    return kdm.values  #343 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(elems)  #339 (line in Coconut source)


def null(kdm: KdMap[T.Any, T.Any]) -> bool:  #346 (line in Coconut source)
    """
    null :: KdMap a p v -> Bool
    """  #349 (line in Coconut source)
    return not kdm.points  #350 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(null)  #346 (line in Coconut source)


def size(kdm: KdMap[T.Any, T.Any]) -> int:  #353 (line in Coconut source)
    """
    size :: KdMap a p v -> Int
    """  #356 (line in Coconut source)
    return len(kdm.points)  #357 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(size)  #353 (line in Coconut source)


_coconut_typevar_P_19 = _coconut.typing.TypeVar("_coconut_typevar_P_19", infer_variance=True)  #360 (line in Coconut source)
_coconut_typevar_V_14 = _coconut.typing.TypeVar("_coconut_typevar_V_14", infer_variance=True)  #360 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #360 (line in Coconut source)

def foldrWithKey(  #360 (line in Coconut source)
    func: _coconut.typing.Callable[[(_coconut.typing.Tuple[_coconut_typevar_P_19, _coconut_typevar_V_14]), _coconut_typevar_B_0], _coconut_typevar_B_0],  #361 (line in Coconut source)
    start: _coconut_typevar_B_0,  #362 (line in Coconut source)
    kdm: KdMap[_coconut_typevar_P_19, _coconut_typevar_V_14]) -> _coconut_typevar_B_0:  #363 (line in Coconut source)
    """
    foldrWithKey :: ((p, v) -> b -> b) -> b -> KdMap a p v -> b
    """  #367 (line in Coconut source)
    return reduce(lambda acc, pair: func(pair, acc), reversed(assocs(kdm)), start)  #368 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldrWithKey)  #360 (line in Coconut source)


@_coconut_tco  #371 (line in Coconut source)
def isValid(kdm: KdMap[T.Any, T.Any]) -> bool:  #371 (line in Coconut source)
    """
    isValid :: Real a => KdMap a p v -> Bool
    -- whether everything is on the right side of everything else, for tests
    """  #375 (line in Coconut source)
    return _coconut_tail_call_of(_is_valid)([tuple(kdm.pointAsList(p)) for p in kdm.points], 0, kdm.root)  #376 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isValid)  #371 (line in Coconut source)


if TYPE_CHECKING:  #379 (line in Coconut source)
    @_coconut_tco  #379 (line in Coconut source)
    def _is_valid(axes: T.List[T.Tuple[T.Any, ...]], depth: int, node: _coconut.typing.Optional[_Node]) -> bool:  #379 (line in Coconut source)

        if node is None:  #381 (line in Coconut source)
            return True  #381 (line in Coconut source)
        _coconut_where_axis_1 = depth % len(axes[node.i])  #388 (line in Coconut source)


        return (  #382 (line in Coconut source)
            all((axes[i][_coconut_where_axis_1] <= node.axisValue for i in _members(node.left)))  #383 (line in Coconut source)
            and all((axes[i][_coconut_where_axis_1] >= node.axisValue for i in _members(node.right)))  #384 (line in Coconut source)
            and _is_valid(axes, depth + 1, node.left)  #385 (line in Coconut source)
            and _is_valid(axes, depth + 1, node.right))  #386 (line in Coconut source)

else:  #379 (line in Coconut source)
    @_coconut_tco  #379 (line in Coconut source)
    @_coconut_match_params('0 axes, depth, node', {"axes": 'T.List[T.Tuple[T.Any, ...]]', "depth": 'int', "node": '_coconut.typing.Optional[_Node]', "return": 'bool'})  #379 (line in Coconut source)
    def _is_valid(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #379 (line in Coconut source)

        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #379 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #379 (line in Coconut source)
        while True:  #379 (line in Coconut source)
            _coconut_match_check_1 = False  # type: _coconut.bool  #379 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #379 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #379 (line in Coconut source)
            if not _coconut_match_check_1:  #381 (line in Coconut source)
                if _coconut_match_args_len == 3:  #381 (line in Coconut source)
                    if _coconut_match_args[2] is None:  #381 (line in Coconut source)
                        if not _coconut_match_kwargs:  #381 (line in Coconut source)
                            _coconut_match_check_1 = True  #381 (line in Coconut source)
                if _coconut_match_check_1:  #381 (line in Coconut source)

                    return True  #381 (line in Coconut source)

            if not _coconut_match_check_1:  #382 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("axes" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("depth" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("node" in _coconut_match_kwargs)):  #382 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("axes")  #382 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("depth")  #382 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("node")  #382 (line in Coconut source)
                    _coconut_match_set_name_axes = _coconut_match_temp_4  #382 (line in Coconut source)
                    _coconut_match_set_name_depth = _coconut_match_temp_5  #382 (line in Coconut source)
                    _coconut_match_set_name_node = _coconut_match_temp_6  #382 (line in Coconut source)
                    if not _coconut_match_kwargs:  #382 (line in Coconut source)
                        _coconut_match_check_1 = True  #382 (line in Coconut source)
                if _coconut_match_check_1:  #382 (line in Coconut source)
                    axes = _coconut_match_set_name_axes  #382 (line in Coconut source)
                    depth = _coconut_match_set_name_depth  #382 (line in Coconut source)
                    node = _coconut_match_set_name_node  #382 (line in Coconut source)

                    _coconut_where_axis_1 = depth % len(axes[node.i])  #388 (line in Coconut source)


                    if TYPE_CHECKING:  #382 (line in Coconut source)
                        return (all((axes[i][_coconut_where_axis_1] <= node.axisValue for i in _members(node.left)))  #383 (line in Coconut source)
                            and all((axes[i][_coconut_where_axis_1] >= node.axisValue for i in _members(node.right)))  #384 (line in Coconut source)
                            and _is_valid(axes, depth + 1, node.left)  #385 (line in Coconut source)
                            and _is_valid(axes, depth + 1, node.right))  #386 (line in Coconut source)
                    else:  #383 (line in Coconut source)
                        _coconut_tail_operand_0 = all((axes[i][_coconut_where_axis_1] <= node.axisValue for i in _members(node.left)))  #383 (line in Coconut source)
                        if not _coconut_tail_operand_0:  #384 (line in Coconut source)
                            return _coconut_tail_operand_0  #384 (line in Coconut source)
                        _coconut_tail_operand_0 = all((axes[i][_coconut_where_axis_1] >= node.axisValue for i in _members(node.right)))  #384 (line in Coconut source)
                        if not _coconut_tail_operand_0:  #385 (line in Coconut source)
                            return _coconut_tail_operand_0  #385 (line in Coconut source)
                        _coconut_tail_operand_0 = _is_valid(axes, depth + 1, node.left)  #385 (line in Coconut source)
                        if not _coconut_tail_operand_0:  #386 (line in Coconut source)
                            return _coconut_tail_operand_0  #386 (line in Coconut source)
                        try:  #386 (line in Coconut source)
                            _coconut_tre_check_0 = _is_valid is _coconut_recursive_func_3  #386 (line in Coconut source)
                        except _coconut.NameError:  #386 (line in Coconut source)
                            _coconut_tre_check_0 = False  #386 (line in Coconut source)
                        if not TYPE_CHECKING and _coconut_tre_check_0:  #386 (line in Coconut source)
                            (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(axes, depth + 1, node.right)  #382 (line in Coconut source)
                            continue  #382 (line in Coconut source)
                        else:  #386 (line in Coconut source)
                            return _coconut_tail_call_of(_is_valid)(axes, depth + 1, node.right)  #386 (line in Coconut source)



            if _coconut_match_check_1 is False:  #379 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _is_valid', _coconut_match_args, _coconut_match_kwargs)  #379 (line in Coconut source)
            return None  #379 (line in Coconut source)

    _coconut_recursive_func_3 = _is_valid  #379 (line in Coconut source)



def _members(node: _coconut.typing.Optional[_Node]) -> T.List[int]:  #391 (line in Coconut source)
    return [] if node is None else [node.i, *_members(node.left), *_members(node.right)]  #392 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_members)  #391 (line in Coconut source)


__all__ = [  #395 (line in Coconut source)
    "PointAsListFn",  #396 (line in Coconut source)
    "SquaredDistanceFn",  #397 (line in Coconut source)
    "KdMap",  #398 (line in Coconut source)
    "defaultSqrDist",  #399 (line in Coconut source)
    "emptyWithDist",  #400 (line in Coconut source)
    "empty",  #401 (line in Coconut source)
    "singletonWithDist",  #402 (line in Coconut source)
    "singleton",  #403 (line in Coconut source)
    "buildWithDist",  #404 (line in Coconut source)
    "build",  #405 (line in Coconut source)
    "insertUnbalanced",  #406 (line in Coconut source)
    "batchInsertUnbalanced",  #407 (line in Coconut source)
    "nearest",  #408 (line in Coconut source)
    "kNearest",  #409 (line in Coconut source)
    "inRadius",  #410 (line in Coconut source)
    "inRange",  #411 (line in Coconut source)
    "assocs",  #412 (line in Coconut source)
    "keys",  #413 (line in Coconut source)
    "elems",  #414 (line in Coconut source)
    "null",  #415 (line in Coconut source)
    "size",  #416 (line in Coconut source)
    "foldrWithKey",  #417 (line in Coconut source)
    "isValid"]  #418 (line in Coconut source)
