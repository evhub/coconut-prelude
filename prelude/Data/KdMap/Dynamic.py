#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xa0670260

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../prelude-source/Data/KdMap/Dynamic.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.KdMap.Dynamic (the kdt package): a Data.KdMap.Static that points can be
added to, and that still finds others quickly after that.

    places = insert(empty(tuple), Place(52.5, 13.4), "Berlin")
    nearest(insert(places, Place(48.9, 2.4), "Paris"), Place(50, 4))

It holds a few maps, whose sizes are different powers of two, so that adding a
point only rebuilds the small ones, most of the time. Import it qualified.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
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



if TYPE_CHECKING:  #12 (line in Coconut source)
    import typing as T  #12 (line in Coconut source)
else:  #12 (line in Coconut source)
    try:  #12 (line in Coconut source)
        T = _coconut.typing  #12 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #12 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #12 (line in Coconut source)

from prelude.base.classes import fmap  #14 (line in Coconut source)
from prelude.base.foldable import mapM  #15 (line in Coconut source)
from prelude.base.show import show  #16 (line in Coconut source)
from prelude.base.types import error  #17 (line in Coconut source)
import prelude.Data.KdMap.Static as _S  #18 (line in Coconut source)
from prelude.Data.KdMap.Static import PointAsListFn  #19 (line in Coconut source)
from prelude.Data.KdMap.Static import SquaredDistanceFn  #19 (line in Coconut source)
from prelude.Data.KdMap.Static import defaultSqrDist  #19 (line in Coconut source)


_coconut_typevar_P_0 = _coconut.typing.TypeVar("_coconut_typevar_P_0", infer_variance=True)  # (the smallest first)  #22 (line in Coconut source)
_coconut_typevar_V_0 = _coconut.typing.TypeVar("_coconut_typevar_V_0", infer_variance=True)  # (the smallest first)  #22 (line in Coconut source)
_coconut_typevar_W_0 = _coconut.typing.TypeVar("_coconut_typevar_W_0", infer_variance=True)  #32 (line in Coconut source)
if TYPE_CHECKING:  # (the smallest first)  #22 (line in Coconut source)
    class _coconut_data_fields_KdMap(_coconut.typing.Tuple['_coconut.typing.Sequence[_S.KdMap[_coconut_typevar_P_0, _coconut_typevar_V_0]]', 'PointAsListFn[_coconut_typevar_P_0]', 'SquaredDistanceFn[_coconut_typevar_P_0]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_P_0, _coconut_typevar_V_0]):  # (the smallest first)  #22 (line in Coconut source)
        __match_args__ = ('trees', 'pointAsList', 'distSqr')  # (the smallest first)  #22 (line in Coconut source)
        def __new__(cls,  #22 (line in Coconut source)
            trees: '_coconut.typing.Sequence[_S.KdMap[_coconut_typevar_P_0, _coconut_typevar_V_0]]',  # (the smallest first)  #23 (line in Coconut source)
            pointAsList: 'PointAsListFn[_coconut_typevar_P_0]',  #24 (line in Coconut source)
            distSqr: 'SquaredDistanceFn[_coconut_typevar_P_0]'):  #25 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  # (the smallest first)  #22 (line in Coconut source)
        @_coconut.property  # (the smallest first)  #22 (line in Coconut source)
        def trees(self) -> '_coconut.typing.Sequence[_S.KdMap[_coconut_typevar_P_0, _coconut_typevar_V_0]]':  # (the smallest first)  #22 (line in Coconut source)
            raise _coconut.NotImplementedError()  # (the smallest first)  #22 (line in Coconut source)
        @_coconut.property  # (the smallest first)  #22 (line in Coconut source)
        def pointAsList(self) -> 'PointAsListFn[_coconut_typevar_P_0]':  # (the smallest first)  #22 (line in Coconut source)
            raise _coconut.NotImplementedError()  # (the smallest first)  #22 (line in Coconut source)
        @_coconut.property  # (the smallest first)  #22 (line in Coconut source)
        def distSqr(self) -> 'SquaredDistanceFn[_coconut_typevar_P_0]':  # (the smallest first)  #22 (line in Coconut source)
            raise _coconut.NotImplementedError()  # (the smallest first)  #22 (line in Coconut source)
else:  # (the smallest first)  #22 (line in Coconut source)
    class _coconut_data_fields_KdMap(_coconut.NamedTuple("KdMap", [("trees", '_coconut.typing.Sequence[_S.KdMap[_coconut_typevar_P_0, _coconut_typevar_V_0]]'), ("pointAsList", 'PointAsListFn[_coconut_typevar_P_0]'), ("distSqr", 'SquaredDistanceFn[_coconut_typevar_P_0]')]), _coconut.typing.Generic[_coconut_typevar_P_0, _coconut_typevar_V_0]):  # (the smallest first)  #22 (line in Coconut source)
        __slots__ = ()  # (the smallest first)  #22 (line in Coconut source)
class KdMap(_coconut_data_fields_KdMap[_coconut_typevar_P_0, _coconut_typevar_V_0], _coconut.typing.Generic[_coconut_typevar_P_0, _coconut_typevar_V_0]):  # (the smallest first)  #22 (line in Coconut source)
    """
    data KdMap a p v
    -- Functor, Foldable, and Traversable over the values
    """  #30 (line in Coconut source)

    __slots__ = ()  # (the smallest first)  #22 (line in Coconut source)
    _coconut_is_data = True  # (the smallest first)  #22 (line in Coconut source)
    __match_args__ = ('trees', 'pointAsList', 'distSqr')  # (the smallest first)  #22 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  # (the smallest first)  #22 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  # (the smallest first)  #22 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  # (the smallest first)  #22 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  # (the smallest first)  #22 (line in Coconut source)
    def __eq__(self, other):  # (the smallest first)  #22 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  # (the smallest first)  #22 (line in Coconut source)
    def __hash__(self):  # (the smallest first)  #22 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  # (the smallest first)  #22 (line in Coconut source)
    if not TYPE_CHECKING:  # (the smallest first)  #22 (line in Coconut source)
        trees: _coconut.typing.Sequence[_S.KdMap[_coconut_typevar_P_0, _coconut_typevar_V_0]]  # (the smallest first)  #22 (line in Coconut source)
        pointAsList: PointAsListFn[_coconut_typevar_P_0]  # (the smallest first)  #22 (line in Coconut source)
        distSqr: SquaredDistanceFn[_coconut_typevar_P_0]  # (the smallest first)  #22 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  # (the smallest first)  #22 (line in Coconut source)
        _replace = _coconut.data_fields_replace  # (the smallest first)  #22 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  # (the smallest first)  #22 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  # (the smallest first)  #22 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  # (the smallest first)  #22 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  # (the smallest first)  #22 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (trees, pointAsList, distSqr,) = _coconut.data_field_getters(3)  # (the smallest first)  #22 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  # (the smallest first)  #22 (line in Coconut source)

    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_V_0], _coconut_typevar_W_0]) -> KdMap[_coconut_typevar_P_0, _coconut_typevar_W_0]:  #32 (line in Coconut source)
        return T.cast(T.Any, self)._replace(trees=[tree.__fmap__(func) for tree in self.trees])  #33 (line in Coconut source)


    @_coconut_tco  #35 (line in Coconut source)
    def __toList__(self) -> T.List[_coconut_typevar_V_0]:  #35 (line in Coconut source)
        return _coconut_tail_call_of(elems)(self)  #35 (line in Coconut source)


    @_coconut_tco  #37 (line in Coconut source)
    def __traverse__(self, func: T.Any) -> T.Any:  #37 (line in Coconut source)
        return _coconut_tail_call_of(fmap)(  #37 (line in Coconut source)
            lambda trees: self._replace(trees=list(trees)),  #38 (line in Coconut source)
            mapM(_coconut.operator.methodcaller("__traverse__", func), self.trees))  #39 (line in Coconut source)


    def __show__(self) -> str:  #42 (line in Coconut source)
        return f"KdMap {show(assocs(self))}"  #42 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('trees', 'pointAsList', 'distSqr'))  #42 (line in Coconut source)

_coconut_typevar_P_1 = _coconut.typing.TypeVar("_coconut_typevar_P_1", infer_variance=True)  #45 (line in Coconut source)

def emptyWithDist(  #45 (line in Coconut source)
    pointAsList: PointAsListFn[_coconut_typevar_P_1],  #46 (line in Coconut source)
    distSqr: SquaredDistanceFn[_coconut_typevar_P_1]  #47 (line in Coconut source)
    ) -> KdMap[_coconut_typevar_P_1, T.Any]:  #48 (line in Coconut source)
    """
    emptyWithDist :: PointAsListFn a p -> SquaredDistanceFn a p -> KdMap a p v
    """  #51 (line in Coconut source)
    return KdMap([], pointAsList, distSqr)  #52 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(emptyWithDist)  #45 (line in Coconut source)


_coconut_typevar_P_2 = _coconut.typing.TypeVar("_coconut_typevar_P_2", infer_variance=True)  #55 (line in Coconut source)

@_coconut_tco  #58 (line in Coconut source)
def empty(pointAsList: PointAsListFn[_coconut_typevar_P_2]) -> KdMap[_coconut_typevar_P_2, T.Any]:  #55 (line in Coconut source)
    """
    empty :: Real a => PointAsListFn a p -> KdMap a p v
    """  #58 (line in Coconut source)
    return _coconut_tail_call_of(emptyWithDist)(pointAsList, defaultSqrDist(pointAsList))  #59 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(empty)  #55 (line in Coconut source)


_coconut_typevar_P_3 = _coconut.typing.TypeVar("_coconut_typevar_P_3", infer_variance=True)  #62 (line in Coconut source)
_coconut_typevar_V_1 = _coconut.typing.TypeVar("_coconut_typevar_V_1", infer_variance=True)  #62 (line in Coconut source)

@_coconut_tco  #69 (line in Coconut source)
def singletonWithDist(  #62 (line in Coconut source)
    pointAsList: PointAsListFn[_coconut_typevar_P_3],  #63 (line in Coconut source)
    distSqr: SquaredDistanceFn[_coconut_typevar_P_3],  #64 (line in Coconut source)
    pair: (_coconut.typing.Tuple[_coconut_typevar_P_3, _coconut_typevar_V_1])  #65 (line in Coconut source)
    ) -> KdMap[_coconut_typevar_P_3, _coconut_typevar_V_1]:  #66 (line in Coconut source)
    """
    singletonWithDist :: Real a => PointAsListFn a p -> SquaredDistanceFn a p -> (p, v) -> KdMap a p v
    """  #69 (line in Coconut source)
    return _coconut_tail_call_of(insertPair)(emptyWithDist(pointAsList, distSqr), pair)  #70 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(singletonWithDist)  #62 (line in Coconut source)


_coconut_typevar_P_4 = _coconut.typing.TypeVar("_coconut_typevar_P_4", infer_variance=True)  #73 (line in Coconut source)
_coconut_typevar_V_2 = _coconut.typing.TypeVar("_coconut_typevar_V_2", infer_variance=True)  #73 (line in Coconut source)

@_coconut_tco  #76 (line in Coconut source)
def singleton(pointAsList: PointAsListFn[_coconut_typevar_P_4], pair: (_coconut.typing.Tuple[_coconut_typevar_P_4, _coconut_typevar_V_2])) -> KdMap[_coconut_typevar_P_4, _coconut_typevar_V_2]:  #73 (line in Coconut source)
    """
    singleton :: Real a => PointAsListFn a p -> (p, v) -> KdMap a p v
    """  #76 (line in Coconut source)
    return _coconut_tail_call_of(insertPair)(empty(pointAsList), pair)  #77 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(singleton)  #73 (line in Coconut source)


_coconut_typevar_P_5 = _coconut.typing.TypeVar("_coconut_typevar_P_5", infer_variance=True)  #80 (line in Coconut source)
_coconut_typevar_V_3 = _coconut.typing.TypeVar("_coconut_typevar_V_3", infer_variance=True)  #80 (line in Coconut source)
_coconut_typevar_Q_0 = _coconut.typing.TypeVar("_coconut_typevar_Q_0", infer_variance=True)  #80 (line in Coconut source)
_coconut_typevar_W_1 = _coconut.typing.TypeVar("_coconut_typevar_W_1", infer_variance=True)  #80 (line in Coconut source)

@_coconut_tco  #83 (line in Coconut source)
def insert(kdm: KdMap[_coconut_typevar_P_5, _coconut_typevar_V_3], p: _coconut_typevar_Q_0, v: _coconut_typevar_W_1) -> KdMap[_coconut.Union[_coconut_typevar_P_5, _coconut_typevar_Q_0], _coconut.Union[_coconut_typevar_V_3, _coconut_typevar_W_1]]:  #80 (line in Coconut source)
    """
    insert :: Real a => KdMap a p v -> p -> v -> KdMap a p v
    """  #83 (line in Coconut source)
    return _coconut_tail_call_of(insertPair)(kdm, (p, v))  #84 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insert)  #80 (line in Coconut source)


_coconut_typevar_P_6 = _coconut.typing.TypeVar("_coconut_typevar_P_6", infer_variance=True)  #87 (line in Coconut source)
_coconut_typevar_V_4 = _coconut.typing.TypeVar("_coconut_typevar_V_4", infer_variance=True)  #87 (line in Coconut source)
_coconut_typevar_Q_1 = _coconut.typing.TypeVar("_coconut_typevar_Q_1", infer_variance=True)  #87 (line in Coconut source)
_coconut_typevar_W_2 = _coconut.typing.TypeVar("_coconut_typevar_W_2", infer_variance=True)  #87 (line in Coconut source)

def insertPair(kdm: KdMap[_coconut_typevar_P_6, _coconut_typevar_V_4], pair: (_coconut.typing.Tuple[_coconut_typevar_Q_1, _coconut_typevar_W_2])) -> KdMap[_coconut.Union[_coconut_typevar_P_6, _coconut_typevar_Q_1], _coconut.Union[_coconut_typevar_V_4, _coconut_typevar_W_2]]:  #87 (line in Coconut source)
    """
    insertPair :: Real a => KdMap a p v -> (p, v) -> KdMap a p v
    """  #90 (line in Coconut source)
    # as when 1 is added to a binary number, and some 1s at its end turn into 0s
    if TYPE_CHECKING:  #95 (line in Coconut source)
        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(_S.size(tree) == 1 << i) for [i, tree] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #98 (line in Coconut source)
    else:  #95 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #95 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #95 (line in Coconut source)
            if TYPE_CHECKING:  #95 (line in Coconut source)
                _coconut_match_set_name_i = _coconut.unmatched  #95 (line in Coconut source)
                _coconut_match_set_name_tree = _coconut.unmatched  #95 (line in Coconut source)
                i = _coconut.unmatched  #98 (line in Coconut source)
                tree = _coconut.unmatched  #98 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #98 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #95 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #95 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((i, tree))', _coconut_match_args, _coconut_match_kwargs)  #95 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_args[0]  #95 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 2)):  #95 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((i, tree))', _coconut_match_args, _coconut_match_kwargs)  #95 (line in Coconut source)
            _coconut_match_set_name_i = _coconut_match_temp_0[0]  #95 (line in Coconut source)
            _coconut_match_set_name_tree = _coconut_match_temp_0[1]  #95 (line in Coconut source)
            if _coconut_match_kwargs:  #95 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((i, tree))', _coconut_match_args, _coconut_match_kwargs)  #95 (line in Coconut source)
            i = _coconut_match_set_name_i  #95 (line in Coconut source)
            tree = _coconut_match_set_name_tree  #95 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #95 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((i, tree))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #95 (line in Coconut source)
            return _S.size(tree) == 1 << i  #98 (line in Coconut source)

    _coconut_where_full_0 = (  #95 (line in Coconut source)
        (list)(  #99 (line in Coconut source)
        (takewhile)(((lambda _coconut_lambda_arg_0: ([(_S.size(tree) == 1 << i) for [i, tree] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0),  #98 (line in Coconut source)
        (enumerate)(  #97 (line in Coconut source)
        kdm.trees))))  #96 (line in Coconut source)
    _coconut_where_together_0 = [pair for _, tree in _coconut_where_full_0 for pair in _S.assocs(tree)]  #101 (line in Coconut source)


    return T.cast(T.Any, kdm)._replace(  #91 (line in Coconut source)
        trees=[_built(kdm, [pair, *_coconut_where_together_0]), *kdm.trees[len(_coconut_where_full_0):]])  #92 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(insertPair)  #87 (line in Coconut source)


_coconut_typevar_P_7 = _coconut.typing.TypeVar("_coconut_typevar_P_7", infer_variance=True)  #104 (line in Coconut source)
_coconut_typevar_V_5 = _coconut.typing.TypeVar("_coconut_typevar_V_5", infer_variance=True)  #104 (line in Coconut source)
_coconut_typevar_Q_2 = _coconut.typing.TypeVar("_coconut_typevar_Q_2", infer_variance=True)  #104 (line in Coconut source)
_coconut_typevar_W_3 = _coconut.typing.TypeVar("_coconut_typevar_W_3", infer_variance=True)  #104 (line in Coconut source)

def batchInsert(  #104 (line in Coconut source)
    kdm: KdMap[_coconut_typevar_P_7, _coconut_typevar_V_5],  #105 (line in Coconut source)
    pairs: _coconut.typing.Iterable[(_coconut.typing.Tuple[_coconut_typevar_Q_2, _coconut_typevar_W_3])]  #106 (line in Coconut source)
    ) -> KdMap[_coconut.Union[_coconut_typevar_P_7, _coconut_typevar_Q_2], _coconut.Union[_coconut_typevar_V_5, _coconut_typevar_W_3]]:  #107 (line in Coconut source)
    """
    batchInsert :: Real a => KdMap a p v -> [(p, v)] -> KdMap a p v
    """  #110 (line in Coconut source)
    _coconut_where_items_0 = list(pairs)  #116 (line in Coconut source)


    return (  #111 (line in Coconut source)
        reduce(insertPair, _coconut_where_items_0, T.cast(T.Any, kdm))  #112 (line in Coconut source)
        if len(_coconut_where_items_0) < size(kdm) // 8  #113 (line in Coconut source)
        else T.cast(T.Any, kdm)._replace(trees=_split_up(kdm, [*assocs(kdm), *_coconut_where_items_0], 0)))  #114 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(batchInsert)  #104 (line in Coconut source)


@_coconut_tco  #119 (line in Coconut source)
def _built(  #119 (line in Coconut source)
    kdm: KdMap[T.Any, T.Any],  #120 (line in Coconut source)
    pairs: T.List[(_coconut.typing.Tuple[T.Any, T.Any])]  #121 (line in Coconut source)
    ) -> _S.KdMap[T.Any, T.Any]:  #122 (line in Coconut source)
    return _coconut_tail_call_of(_S.buildWithDist)(kdm.pointAsList, kdm.distSqr, pairs)  #123 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_built)  #119 (line in Coconut source)


def _split_up(  #126 (line in Coconut source)
    kdm: KdMap[T.Any, T.Any],  #127 (line in Coconut source)
    pairs: T.List[(_coconut.typing.Tuple[T.Any, T.Any])],  #128 (line in Coconut source)
    i: int  #129 (line in Coconut source)
    ) -> T.List[_S.KdMap[T.Any, T.Any]]:  #130 (line in Coconut source)
    """A map for each 1 of the number of pairs in binary."""  #131 (line in Coconut source)
    _coconut_where_odd_0 = len(pairs) >> i & 1  #136 (line in Coconut source)


    return [] if not pairs else (  #132 (line in Coconut source)
        ([_built(kdm, pairs[:1 << i]),] if _coconut_where_odd_0 else [])  #133 (line in Coconut source)
        + _split_up(kdm, pairs[1 << i:] if _coconut_where_odd_0 else pairs, i + 1))  #134 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_split_up)  #126 (line in Coconut source)


_coconut_typevar_P_8 = _coconut.typing.TypeVar("_coconut_typevar_P_8", infer_variance=True)  #139 (line in Coconut source)
_coconut_typevar_V_6 = _coconut.typing.TypeVar("_coconut_typevar_V_6", infer_variance=True)  #139 (line in Coconut source)

@_coconut_tco  #143 (line in Coconut source)
def nearest(kdm: KdMap[_coconut_typevar_P_8, _coconut_typevar_V_6], query: T.Any) -> (_coconut.typing.Tuple[_coconut_typevar_P_8, _coconut_typevar_V_6]):  #139 (line in Coconut source)
    """
    nearest :: Real a => KdMap a p v -> p -> (p, v)
    -- an error if the map is empty
    """  #143 (line in Coconut source)
    _coconut_where_found_0 = kNearest(kdm, 1, query)  #145 (line in Coconut source)


    if _coconut_where_found_0:  #144 (line in Coconut source)
        return _coconut_where_found_0[0]  #144 (line in Coconut source)
    return _coconut_tail_call_of(error)("Called nearest on empty KdMap.")  #144 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(nearest)  #139 (line in Coconut source)


_coconut_typevar_P_9 = _coconut.typing.TypeVar("_coconut_typevar_P_9", infer_variance=True)  #148 (line in Coconut source)
_coconut_typevar_V_7 = _coconut.typing.TypeVar("_coconut_typevar_V_7", infer_variance=True)  #148 (line in Coconut source)

def kNearest(kdm: KdMap[_coconut_typevar_P_9, _coconut_typevar_V_7], k: int, query: T.Any) -> T.List[(_coconut.typing.Tuple[_coconut_typevar_P_9, _coconut_typevar_V_7])]:  #148 (line in Coconut source)
    """
    kNearest :: Real a => KdMap a p v -> Int -> p -> [(p, v)]
    -- the nearest first
    """  #152 (line in Coconut source)
    return sorted(  #153 (line in Coconut source)
        [pair for tree in kdm.trees for pair in _S.kNearest(tree, k, query)],  #154 (line in Coconut source)
        key=lambda pair: kdm.distSqr(pair[0], query)  #155 (line in Coconut source)
        )[:max(k, 0)]  #156 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(kNearest)  #148 (line in Coconut source)


_coconut_typevar_P_10 = _coconut.typing.TypeVar("_coconut_typevar_P_10", infer_variance=True)  #159 (line in Coconut source)
_coconut_typevar_V_8 = _coconut.typing.TypeVar("_coconut_typevar_V_8", infer_variance=True)  #159 (line in Coconut source)

def inRadius(kdm: KdMap[_coconut_typevar_P_10, _coconut_typevar_V_8], radius: T.Any, query: T.Any) -> T.List[(_coconut.typing.Tuple[_coconut_typevar_P_10, _coconut_typevar_V_8])]:  #159 (line in Coconut source)
    """
    inRadius :: Real a => KdMap a p v -> a -> p -> [(p, v)]
    """  #162 (line in Coconut source)
    return [pair for tree in kdm.trees for pair in _S.inRadius(tree, radius, query)]  #163 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(inRadius)  #159 (line in Coconut source)


_coconut_typevar_P_11 = _coconut.typing.TypeVar("_coconut_typevar_P_11", infer_variance=True)  #166 (line in Coconut source)
_coconut_typevar_V_9 = _coconut.typing.TypeVar("_coconut_typevar_V_9", infer_variance=True)  #166 (line in Coconut source)

def inRange(kdm: KdMap[_coconut_typevar_P_11, _coconut_typevar_V_9], lowers: T.Any, uppers: T.Any) -> T.List[(_coconut.typing.Tuple[_coconut_typevar_P_11, _coconut_typevar_V_9])]:  #166 (line in Coconut source)
    """
    inRange :: Real a => KdMap a p v -> p -> p -> [(p, v)]
    """  #169 (line in Coconut source)
    return [pair for tree in kdm.trees for pair in _S.inRange(tree, lowers, uppers)]  #170 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(inRange)  #166 (line in Coconut source)


_coconut_typevar_P_12 = _coconut.typing.TypeVar("_coconut_typevar_P_12", infer_variance=True)  #173 (line in Coconut source)
_coconut_typevar_V_10 = _coconut.typing.TypeVar("_coconut_typevar_V_10", infer_variance=True)  #173 (line in Coconut source)

def assocs(kdm: KdMap[_coconut_typevar_P_12, _coconut_typevar_V_10]) -> T.List[(_coconut.typing.Tuple[_coconut_typevar_P_12, _coconut_typevar_V_10])]:  #173 (line in Coconut source)
    """
    assocs :: KdMap a p v -> [(p, v)]
    """  #176 (line in Coconut source)
    return [pair for tree in kdm.trees for pair in _S.assocs(tree)]  #177 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(assocs)  #173 (line in Coconut source)


_coconut_typevar_P_13 = _coconut.typing.TypeVar("_coconut_typevar_P_13", infer_variance=True)  #180 (line in Coconut source)

def keys(kdm: KdMap[_coconut_typevar_P_13, T.Any]) -> T.List[_coconut_typevar_P_13]:  #180 (line in Coconut source)
    """
    keys :: KdMap a p v -> [p]
    """  #183 (line in Coconut source)
    return [p for tree in kdm.trees for p in tree.points]  #184 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(keys)  #180 (line in Coconut source)


_coconut_typevar_V_11 = _coconut.typing.TypeVar("_coconut_typevar_V_11", infer_variance=True)  #187 (line in Coconut source)

def elems(kdm: KdMap[T.Any, _coconut_typevar_V_11]) -> T.List[_coconut_typevar_V_11]:  #187 (line in Coconut source)
    """
    elems :: KdMap a p v -> [v]
    """  #190 (line in Coconut source)
    return [v for tree in kdm.trees for v in tree.values]  #191 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(elems)  #187 (line in Coconut source)


def null(kdm: KdMap[T.Any, T.Any]) -> bool:  #194 (line in Coconut source)
    """
    null :: KdMap a p v -> Bool
    """  #197 (line in Coconut source)
    return not kdm.trees  #198 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(null)  #194 (line in Coconut source)


def size(kdm: KdMap[T.Any, T.Any]) -> int:  #201 (line in Coconut source)
    """
    size :: KdMap a p v -> Int
    """  #204 (line in Coconut source)
    return sum(subtreeSizes(kdm))  #205 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(size)  #201 (line in Coconut source)


_coconut_typevar_P_14 = _coconut.typing.TypeVar("_coconut_typevar_P_14", infer_variance=True)  #208 (line in Coconut source)
_coconut_typevar_V_12 = _coconut.typing.TypeVar("_coconut_typevar_V_12", infer_variance=True)  #208 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #208 (line in Coconut source)

def foldrWithKey(  #208 (line in Coconut source)
    func: _coconut.typing.Callable[[(_coconut.typing.Tuple[_coconut_typevar_P_14, _coconut_typevar_V_12]), _coconut_typevar_B_0], _coconut_typevar_B_0],  #209 (line in Coconut source)
    start: _coconut_typevar_B_0,  #210 (line in Coconut source)
    kdm: KdMap[_coconut_typevar_P_14, _coconut_typevar_V_12]) -> _coconut_typevar_B_0:  #211 (line in Coconut source)
    """
    foldrWithKey :: ((p, v) -> b -> b) -> b -> KdMap a p v -> b
    """  #215 (line in Coconut source)
    return reduce(lambda acc, pair: func(pair, acc), reversed(assocs(kdm)), start)  #216 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldrWithKey)  #208 (line in Coconut source)


def subtreeSizes(kdm: KdMap[T.Any, T.Any]) -> T.List[int]:  #219 (line in Coconut source)
    """
    subtreeSizes :: KdMap a p v -> [Int]
    -- for tests
    """  #223 (line in Coconut source)
    return [_S.size(tree) for tree in kdm.trees]  #224 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(subtreeSizes)  #219 (line in Coconut source)


__all__ = [  #227 (line in Coconut source)
    "PointAsListFn",  #228 (line in Coconut source)
    "SquaredDistanceFn",  #229 (line in Coconut source)
    "defaultSqrDist",  #230 (line in Coconut source)
    "KdMap",  #231 (line in Coconut source)
    "emptyWithDist",  #232 (line in Coconut source)
    "empty",  #233 (line in Coconut source)
    "singletonWithDist",  #234 (line in Coconut source)
    "singleton",  #235 (line in Coconut source)
    "insert",  #236 (line in Coconut source)
    "insertPair",  #237 (line in Coconut source)
    "batchInsert",  #238 (line in Coconut source)
    "nearest",  #239 (line in Coconut source)
    "kNearest",  #240 (line in Coconut source)
    "inRadius",  #241 (line in Coconut source)
    "inRange",  #242 (line in Coconut source)
    "assocs",  #243 (line in Coconut source)
    "keys",  #244 (line in Coconut source)
    "elems",  #245 (line in Coconut source)
    "null",  #246 (line in Coconut source)
    "size",  #247 (line in Coconut source)
    "foldrWithKey",  #248 (line in Coconut source)
    "subtreeSizes"]  #249 (line in Coconut source)
