#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xb0e0f7a7

# Compiled with Coconut version 3.4.0-post_dev37
# This file was compiled from ../../../../prelude-source/Data/Vector/Algorithms/Search.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Vector.Algorithms.Search (the vector-algorithms package): binary
searches in sorted mutable vectors.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev37', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))))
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #6 (line in Coconut source)

from prelude.base.io import IO  #8 (line in Coconut source)
from prelude.base.types import GT  #9 (line in Coconut source)
from prelude.base.types import LT  #9 (line in Coconut source)
from prelude.base.types import compare  #9 (line in Coconut source)
from prelude.Data.Vector.Algorithms.Common import Comparison  #10 (line in Coconut source)
from prelude.Data.Vector.Algorithms.Common import _checked  #10 (line in Coconut source)
from prelude.Data.Vector.Mutable import MVector  #11 (line in Coconut source)
from prelude.Data.Vector.Mutable import _get  #11 (line in Coconut source)


@_coconut_tco  #14 (line in Coconut source)
def _first(pred: _coconut.typing.Callable[[T.Any], bool], mv: MVector[T.Any], low: int, high: int) -> int:  #14 (line in Coconut source)
    """The first index from low up to high that pred is true at, or high."""  #15 (line in Coconut source)
    while True:  #14 (line in Coconut source)
        if low >= high:  #16 (line in Coconut source)
            return low  #17 (line in Coconut source)
        middle = (low + high) // 2  #18 (line in Coconut source)
        if pred(_get(mv, middle)):  #19 (line in Coconut source)
            try:  #19 (line in Coconut source)
                _coconut_tre_check_0 = _first is _coconut_recursive_func_0  #19 (line in Coconut source)
            except _coconut.NameError:  #19 (line in Coconut source)
                _coconut_tre_check_0 = False  #19 (line in Coconut source)
            if _coconut_tre_check_0:  #19 (line in Coconut source)
                (pred, mv, low, high,) = (pred, mv, low, middle,)  #19 (line in Coconut source)
                continue  #19 (line in Coconut source)
            else:  #19 (line in Coconut source)
                return _coconut_tail_call_of(_first)(pred, mv, low, middle)  #19 (line in Coconut source)
        try:  #19 (line in Coconut source)
            _coconut_tre_check_0 = _first is _coconut_recursive_func_0  #19 (line in Coconut source)
        except _coconut.NameError:  #19 (line in Coconut source)
            _coconut_tre_check_0 = False  #19 (line in Coconut source)
        if _coconut_tre_check_0:  #19 (line in Coconut source)
            (pred, mv, low, high,) = (pred, mv, middle + 1, high,)  #19 (line in Coconut source)
            continue  #19 (line in Coconut source)
        else:  #19 (line in Coconut source)
            return _coconut_tail_call_of(_first)(pred, mv, middle + 1, high)  #19 (line in Coconut source)
        return None  #14 (line in Coconut source)


_coconut_recursive_func_0 = _first  #14 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_first)  #14 (line in Coconut source)


@_coconut_tco  #22 (line in Coconut source)
def _gallop_right(pred: _coconut.typing.Callable[[T.Any], bool], mv: MVector[T.Any], low: int, high: int, step: int) -> int:  #22 (line in Coconut source)
    """_first, for when it's likely to be near low."""  #23 (line in Coconut source)
    while True:  #22 (line in Coconut source)
        at = low + step - 1  #24 (line in Coconut source)
        if at >= high:  #25 (line in Coconut source)
            return _coconut_tail_call_of(_first)(pred, mv, low, high)  #26 (line in Coconut source)
        if pred(_get(mv, at)):  #27 (line in Coconut source)
            return _coconut_tail_call_of(_first)(pred, mv, low, at)  #27 (line in Coconut source)
        try:  #27 (line in Coconut source)
            _coconut_tre_check_0 = _gallop_right is _coconut_recursive_func_1  #27 (line in Coconut source)
        except _coconut.NameError:  #27 (line in Coconut source)
            _coconut_tre_check_0 = False  #27 (line in Coconut source)
        if _coconut_tre_check_0:  #27 (line in Coconut source)
            (pred, mv, low, high, step,) = (pred, mv, at + 1, high, step * 2,)  #27 (line in Coconut source)
            continue  #27 (line in Coconut source)
        else:  #27 (line in Coconut source)
            return _coconut_tail_call_of(_gallop_right)(pred, mv, at + 1, high, step * 2)  #27 (line in Coconut source)
        return None  #22 (line in Coconut source)


_coconut_recursive_func_1 = _gallop_right  #22 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_gallop_right)  #22 (line in Coconut source)


@_coconut_tco  #30 (line in Coconut source)
def _gallop_left(pred: _coconut.typing.Callable[[T.Any], bool], mv: MVector[T.Any], low: int, high: int, step: int) -> int:  #30 (line in Coconut source)
    """_first, for when it's likely to be near high."""  #31 (line in Coconut source)
    while True:  #30 (line in Coconut source)
        at = high - step  #32 (line in Coconut source)
        if at < low:  #33 (line in Coconut source)
            return _coconut_tail_call_of(_first)(pred, mv, low, high)  #34 (line in Coconut source)
        if pred(_get(mv, at)):  #35 (line in Coconut source)
            try:  #35 (line in Coconut source)
                _coconut_tre_check_0 = _gallop_left is _coconut_recursive_func_2  #35 (line in Coconut source)
            except _coconut.NameError:  #35 (line in Coconut source)
                _coconut_tre_check_0 = False  #35 (line in Coconut source)
            if _coconut_tre_check_0:  #35 (line in Coconut source)
                (pred, mv, low, high, step,) = (pred, mv, low, at, step * 2,)  #35 (line in Coconut source)
                continue  #35 (line in Coconut source)
            else:  #35 (line in Coconut source)
                return _coconut_tail_call_of(_gallop_left)(pred, mv, low, at, step * 2)  #35 (line in Coconut source)
        return _coconut_tail_call_of(_first)(pred, mv, at + 1, high)  #35 (line in Coconut source)
        return None  #30 (line in Coconut source)


_coconut_recursive_func_2 = _gallop_left  #30 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_gallop_left)  #30 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #38 (line in Coconut source)

@_coconut_tco  #38 (line in Coconut source)
def binarySearchPBounds(pred: _coconut.typing.Callable[[_coconut_typevar_A_0], bool], mv: MVector[_coconut_typevar_A_0], low: int, high: int) -> IO[int]:  #38 (line in Coconut source)
    """
    binarySearchPBounds :: (PrimMonad m, MVector v e) => (e -> Bool) -> v (PrimState m) e -> Int -> Int -> m Int
    -- the first index from low up to high that pred is true at, or high. It
    --  has to be true at every one after that.
    """  #43 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _first(pred, mv, *_checked("binarySearchPBounds", mv, (low, high))))  #44 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(binarySearchPBounds)  #38 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #47 (line in Coconut source)

@_coconut_tco  #47 (line in Coconut source)
def binarySearchP(pred: _coconut.typing.Callable[[_coconut_typevar_A_1], bool], mv: MVector[_coconut_typevar_A_1]) -> IO[int]:  #47 (line in Coconut source)
    """
    binarySearchP :: (PrimMonad m, MVector v e) => (e -> Bool) -> v (PrimState m) e -> m Int
    -- the first index that pred is true at, or the length
    """  #51 (line in Coconut source)
    return _coconut_tail_call_of(binarySearchPBounds)(pred, mv, 0, len(mv))  #52 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(binarySearchP)  #47 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #55 (line in Coconut source)

@_coconut_tco  #55 (line in Coconut source)
def gallopingSearchLeftPBounds(pred: _coconut.typing.Callable[[_coconut_typevar_A_2], bool], mv: MVector[_coconut_typevar_A_2], low: int, high: int) -> IO[int]:  #55 (line in Coconut source)
    """
    gallopingSearchLeftPBounds :: (PrimMonad m, MVector v e) => (e -> Bool) -> v (PrimState m) e -> Int -> Int -> m Int
    -- binarySearchPBounds, in steps that double in size, starting from low
    """  #59 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _gallop_right(pred, mv, *_checked("gallopingSearchLeftPBounds", mv, (low, high)), 1))  #60 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(gallopingSearchLeftPBounds)  #55 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #63 (line in Coconut source)

@_coconut_tco  #63 (line in Coconut source)
def gallopingSearchLeftP(pred: _coconut.typing.Callable[[_coconut_typevar_A_3], bool], mv: MVector[_coconut_typevar_A_3]) -> IO[int]:  #63 (line in Coconut source)
    """
    gallopingSearchLeftP :: (PrimMonad m, MVector v e) => (e -> Bool) -> v (PrimState m) e -> m Int
    """  #66 (line in Coconut source)
    return _coconut_tail_call_of(gallopingSearchLeftPBounds)(pred, mv, 0, len(mv))  #67 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(gallopingSearchLeftP)  #63 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #70 (line in Coconut source)

@_coconut_tco  #70 (line in Coconut source)
def gallopingSearchRightPBounds(pred: _coconut.typing.Callable[[_coconut_typevar_A_4], bool], mv: MVector[_coconut_typevar_A_4], low: int, high: int) -> IO[int]:  #70 (line in Coconut source)
    """
    gallopingSearchRightPBounds :: (PrimMonad m, MVector v e) => (e -> Bool) -> v (PrimState m) e -> Int -> Int -> m Int
    -- binarySearchPBounds, in steps that double in size, starting from high
    """  #74 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _gallop_left(pred, mv, *_checked("gallopingSearchRightPBounds", mv, (low, high)), 1))  #75 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(gallopingSearchRightPBounds)  #70 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #78 (line in Coconut source)

@_coconut_tco  #78 (line in Coconut source)
def gallopingSearchRightP(pred: _coconut.typing.Callable[[_coconut_typevar_A_5], bool], mv: MVector[_coconut_typevar_A_5]) -> IO[int]:  #78 (line in Coconut source)
    """
    gallopingSearchRightP :: (PrimMonad m, MVector v e) => (e -> Bool) -> v (PrimState m) e -> m Int
    """  #81 (line in Coconut source)
    return _coconut_tail_call_of(gallopingSearchRightPBounds)(pred, mv, 0, len(mv))  #82 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(gallopingSearchRightP)  #78 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #85 (line in Coconut source)

@_coconut_tco  #85 (line in Coconut source)
def binarySearchLByBounds(cmp: Comparison[_coconut_typevar_A_6], mv: MVector[_coconut_typevar_A_6], x: _coconut_typevar_A_6, low: int, high: int) -> IO[int]:  #85 (line in Coconut source)
    """
    binarySearchLByBounds :: (PrimMonad m, MVector v e) => Comparison e -> v (PrimState m) e -> e -> Int -> Int -> m Int
    """  #88 (line in Coconut source)
    return _coconut_tail_call_of(binarySearchPBounds)(lambda y: cmp(y, x) != LT(), mv, low, high)  #89 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(binarySearchLByBounds)  #85 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #92 (line in Coconut source)

@_coconut_tco  #92 (line in Coconut source)
def binarySearchLBy(cmp: Comparison[_coconut_typevar_A_7], mv: MVector[_coconut_typevar_A_7], x: _coconut_typevar_A_7) -> IO[int]:  #92 (line in Coconut source)
    """
    binarySearchLBy :: (PrimMonad m, MVector v e) => Comparison e -> v (PrimState m) e -> e -> m Int
    """  #95 (line in Coconut source)
    return _coconut_tail_call_of(binarySearchLByBounds)(cmp, mv, x, 0, len(mv))  #96 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(binarySearchLBy)  #92 (line in Coconut source)


@_coconut_tco  #99 (line in Coconut source)
def binarySearchL(mv: MVector[T.Any], x: T.Any) -> IO[int]:  #99 (line in Coconut source)
    """
    binarySearchL :: (PrimMonad m, MVector v e, Ord e) => v (PrimState m) e -> e -> m Int
    -- the first index that x could go at, before anything the same
    """  #103 (line in Coconut source)
    return _coconut_tail_call_of(binarySearchLBy)(compare, mv, x)  #104 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(binarySearchL)  #99 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #107 (line in Coconut source)

@_coconut_tco  #107 (line in Coconut source)
def binarySearchRByBounds(cmp: Comparison[_coconut_typevar_A_8], mv: MVector[_coconut_typevar_A_8], x: _coconut_typevar_A_8, low: int, high: int) -> IO[int]:  #107 (line in Coconut source)
    """
    binarySearchRByBounds :: (PrimMonad m, MVector v e) => Comparison e -> v (PrimState m) e -> e -> Int -> Int -> m Int
    """  #110 (line in Coconut source)
    return _coconut_tail_call_of(binarySearchPBounds)(lambda y: cmp(y, x) == GT(), mv, low, high)  #111 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(binarySearchRByBounds)  #107 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #114 (line in Coconut source)

@_coconut_tco  #114 (line in Coconut source)
def binarySearchRBy(cmp: Comparison[_coconut_typevar_A_9], mv: MVector[_coconut_typevar_A_9], x: _coconut_typevar_A_9) -> IO[int]:  #114 (line in Coconut source)
    """
    binarySearchRBy :: (PrimMonad m, MVector v e) => Comparison e -> v (PrimState m) e -> e -> m Int
    """  #117 (line in Coconut source)
    return _coconut_tail_call_of(binarySearchRByBounds)(cmp, mv, x, 0, len(mv))  #118 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(binarySearchRBy)  #114 (line in Coconut source)


@_coconut_tco  #121 (line in Coconut source)
def binarySearchR(mv: MVector[T.Any], x: T.Any) -> IO[int]:  #121 (line in Coconut source)
    """
    binarySearchR :: (PrimMonad m, MVector v e, Ord e) => v (PrimState m) e -> e -> m Int
    -- the last index that x could go at, after anything the same
    """  #125 (line in Coconut source)
    return _coconut_tail_call_of(binarySearchRBy)(compare, mv, x)  #126 (line in Coconut source)


#: binarySearch :: (PrimMonad m, MVector v e, Ord e) => v (PrimState m) e -> e -> m Int
#: (an index that x could go at; here, the first)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(binarySearchR)  #121 (line in Coconut source)


binarySearch = binarySearchL  #131 (line in Coconut source)

#: binarySearchBy :: (PrimMonad m, MVector v e) => Comparison e -> v (PrimState m) e -> e -> m Int
binarySearchBy = binarySearchLBy  #134 (line in Coconut source)

#: binarySearchByBounds :: (PrimMonad m, MVector v e) => Comparison e -> v (PrimState m) e -> e -> Int -> Int -> m Int
binarySearchByBounds = binarySearchLByBounds  #137 (line in Coconut source)


__all__ = [  #140 (line in Coconut source)
    "binarySearchPBounds",  #141 (line in Coconut source)
    "binarySearchP",  #142 (line in Coconut source)
    "gallopingSearchLeftPBounds",  #143 (line in Coconut source)
    "gallopingSearchLeftP",  #144 (line in Coconut source)
    "gallopingSearchRightPBounds",  #145 (line in Coconut source)
    "gallopingSearchRightP",  #146 (line in Coconut source)
    "binarySearchLByBounds",  #147 (line in Coconut source)
    "binarySearchLBy",  #148 (line in Coconut source)
    "binarySearchL",  #149 (line in Coconut source)
    "binarySearchRByBounds",  #150 (line in Coconut source)
    "binarySearchRBy",  #151 (line in Coconut source)
    "binarySearchR",  #152 (line in Coconut source)
    "binarySearch",  #153 (line in Coconut source)
    "binarySearchBy",  #154 (line in Coconut source)
    "binarySearchByBounds"]  #155 (line in Coconut source)
