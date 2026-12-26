#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x705a58a0

# Compiled with Coconut version 3.4.0-post_dev75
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
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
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
            # (pickling what the header defines needs the name that other processes can import it by)
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-3])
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
from __coconut__ import *  # pyright: ignore[reportAssignmentType]
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_StdlibProtocol, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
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
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)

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
        if pred(_get(mv, middle)):  #21 (line in Coconut source)
            try:  #20 (line in Coconut source)
                _coconut_tre_check_0 = _first is _coconut_recursive_func_0  #20 (line in Coconut source)
            except _coconut.NameError:  #20 (line in Coconut source)
                _coconut_tre_check_0 = False  #20 (line in Coconut source)
            if not TYPE_CHECKING and _coconut_tre_check_0:  #20 (line in Coconut source)
                (pred, mv, low, high,) = (pred, mv, low, middle,)  #20 (line in Coconut source)
                continue  #20 (line in Coconut source)
            else:  #20 (line in Coconut source)
                return _coconut_tail_call_of(_first)(pred, mv, low, middle)  #20 (line in Coconut source)
        try:  #22 (line in Coconut source)
            _coconut_tre_check_0 = _first is _coconut_recursive_func_0  #22 (line in Coconut source)
        except _coconut.NameError:  #22 (line in Coconut source)
            _coconut_tre_check_0 = False  #22 (line in Coconut source)
        if not TYPE_CHECKING and _coconut_tre_check_0:  #22 (line in Coconut source)
            (pred, mv, low, high,) = (pred, mv, middle + 1, high,)  #22 (line in Coconut source)
            continue  #22 (line in Coconut source)
        else:  #22 (line in Coconut source)
            return _coconut_tail_call_of(_first)(pred, mv, middle + 1, high)  #22 (line in Coconut source)
        return None  #14 (line in Coconut source)


_coconut_recursive_func_0 = _first  #14 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_first)  #14 (line in Coconut source)


@_coconut_tco  #26 (line in Coconut source)
def _gallop_right(  #26 (line in Coconut source)
    pred: _coconut.typing.Callable[[T.Any], bool],  #27 (line in Coconut source)
    mv: MVector[T.Any],  #28 (line in Coconut source)
    low: int,  #29 (line in Coconut source)
    high: int,  #30 (line in Coconut source)
    step: int  #31 (line in Coconut source)
    ) -> int:  #32 (line in Coconut source)
    """_first, for when it's likely to be near low."""  #33 (line in Coconut source)
    while True:  #26 (line in Coconut source)
        at = low + step - 1  #34 (line in Coconut source)
        if at >= high:  #35 (line in Coconut source)
            return _coconut_tail_call_of(_first)(pred, mv, low, high)  #36 (line in Coconut source)
        if pred(_get(mv, at)):  #39 (line in Coconut source)
            return _coconut_tail_call_of(_first)(pred, mv, low, at)  #38 (line in Coconut source)
        try:  #40 (line in Coconut source)
            _coconut_tre_check_0 = _gallop_right is _coconut_recursive_func_1  #40 (line in Coconut source)
        except _coconut.NameError:  #40 (line in Coconut source)
            _coconut_tre_check_0 = False  #40 (line in Coconut source)
        if not TYPE_CHECKING and _coconut_tre_check_0:  #40 (line in Coconut source)
            (pred, mv, low, high, step,) = (pred, mv, at + 1, high, step * 2,)  #40 (line in Coconut source)
            continue  #40 (line in Coconut source)
        else:  #40 (line in Coconut source)
            return _coconut_tail_call_of(_gallop_right)(pred, mv, at + 1, high, step * 2)  #40 (line in Coconut source)
        return None  #26 (line in Coconut source)


_coconut_recursive_func_1 = _gallop_right  #26 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_gallop_right)  #26 (line in Coconut source)


@_coconut_tco  #44 (line in Coconut source)
def _gallop_left(  #44 (line in Coconut source)
    pred: _coconut.typing.Callable[[T.Any], bool],  #45 (line in Coconut source)
    mv: MVector[T.Any],  #46 (line in Coconut source)
    low: int,  #47 (line in Coconut source)
    high: int,  #48 (line in Coconut source)
    step: int  #49 (line in Coconut source)
    ) -> int:  #50 (line in Coconut source)
    """_first, for when it's likely to be near high."""  #51 (line in Coconut source)
    while True:  #44 (line in Coconut source)
        at = high - step  #52 (line in Coconut source)
        if at < low:  #53 (line in Coconut source)
            return _coconut_tail_call_of(_first)(pred, mv, low, high)  #54 (line in Coconut source)
        if pred(_get(mv, at)):  #57 (line in Coconut source)
            try:  #56 (line in Coconut source)
                _coconut_tre_check_0 = _gallop_left is _coconut_recursive_func_2  #56 (line in Coconut source)
            except _coconut.NameError:  #56 (line in Coconut source)
                _coconut_tre_check_0 = False  #56 (line in Coconut source)
            if not TYPE_CHECKING and _coconut_tre_check_0:  #56 (line in Coconut source)
                (pred, mv, low, high, step,) = (pred, mv, low, at, step * 2,)  #56 (line in Coconut source)
                continue  #56 (line in Coconut source)
            else:  #56 (line in Coconut source)
                return _coconut_tail_call_of(_gallop_left)(pred, mv, low, at, step * 2)  #56 (line in Coconut source)
        return _coconut_tail_call_of(_first)(pred, mv, at + 1, high)  #58 (line in Coconut source)
        return None  #44 (line in Coconut source)


_coconut_recursive_func_2 = _gallop_left  #44 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_gallop_left)  #44 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #62 (line in Coconut source)

@_coconut_tco  #72 (line in Coconut source)
def binarySearchPBounds(  #62 (line in Coconut source)
    pred: _coconut.typing.Callable[[_coconut_typevar_A_0], bool],  #63 (line in Coconut source)
    mv: MVector[_coconut_typevar_A_0],  #64 (line in Coconut source)
    low: int,  #65 (line in Coconut source)
    high: int  #66 (line in Coconut source)
    ) -> IO[int]:  #67 (line in Coconut source)
    """
    binarySearchPBounds :: (PrimMonad m, MVector v e) => (e -> Bool) -> v (PrimState m) e -> Int -> Int -> m Int
    -- the first index from low up to high that pred is true at, or high. It
    --  has to be true at every one after that.
    """  #72 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _first(pred, mv, *_checked("binarySearchPBounds", mv, (low, high))))  #73 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(binarySearchPBounds)  #62 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #76 (line in Coconut source)

@_coconut_tco  #80 (line in Coconut source)
def binarySearchP(pred: _coconut.typing.Callable[[_coconut_typevar_A_1], bool], mv: MVector[_coconut_typevar_A_1]) -> IO[int]:  #76 (line in Coconut source)
    """
    binarySearchP :: (PrimMonad m, MVector v e) => (e -> Bool) -> v (PrimState m) e -> m Int
    -- the first index that pred is true at, or the length
    """  #80 (line in Coconut source)
    return _coconut_tail_call_of(binarySearchPBounds)(pred, mv, 0, len(mv))  #81 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(binarySearchP)  #76 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #84 (line in Coconut source)

@_coconut_tco  #93 (line in Coconut source)
def gallopingSearchLeftPBounds(  #84 (line in Coconut source)
    pred: _coconut.typing.Callable[[_coconut_typevar_A_2], bool],  #85 (line in Coconut source)
    mv: MVector[_coconut_typevar_A_2],  #86 (line in Coconut source)
    low: int,  #87 (line in Coconut source)
    high: int  #88 (line in Coconut source)
    ) -> IO[int]:  #89 (line in Coconut source)
    """
    gallopingSearchLeftPBounds :: (PrimMonad m, MVector v e) => (e -> Bool) -> v (PrimState m) e -> Int -> Int -> m Int
    -- binarySearchPBounds, in steps that double in size, starting from low
    """  #93 (line in Coconut source)
    return _coconut_tail_call_of(IO)(  #94 (line in Coconut source)
        lambda: _gallop_right(  #95 (line in Coconut source)
            pred, mv, *_checked("gallopingSearchLeftPBounds", mv, (low, high)), 1))  #96 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(gallopingSearchLeftPBounds)  #84 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #101 (line in Coconut source)

@_coconut_tco  #104 (line in Coconut source)
def gallopingSearchLeftP(pred: _coconut.typing.Callable[[_coconut_typevar_A_3], bool], mv: MVector[_coconut_typevar_A_3]) -> IO[int]:  #101 (line in Coconut source)
    """
    gallopingSearchLeftP :: (PrimMonad m, MVector v e) => (e -> Bool) -> v (PrimState m) e -> m Int
    """  #104 (line in Coconut source)
    return _coconut_tail_call_of(gallopingSearchLeftPBounds)(pred, mv, 0, len(mv))  #105 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(gallopingSearchLeftP)  #101 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #108 (line in Coconut source)

@_coconut_tco  #117 (line in Coconut source)
def gallopingSearchRightPBounds(  #108 (line in Coconut source)
    pred: _coconut.typing.Callable[[_coconut_typevar_A_4], bool],  #109 (line in Coconut source)
    mv: MVector[_coconut_typevar_A_4],  #110 (line in Coconut source)
    low: int,  #111 (line in Coconut source)
    high: int  #112 (line in Coconut source)
    ) -> IO[int]:  #113 (line in Coconut source)
    """
    gallopingSearchRightPBounds :: (PrimMonad m, MVector v e) => (e -> Bool) -> v (PrimState m) e -> Int -> Int -> m Int
    -- binarySearchPBounds, in steps that double in size, starting from high
    """  #117 (line in Coconut source)
    return _coconut_tail_call_of(IO)(  #118 (line in Coconut source)
        lambda: _gallop_left(  #119 (line in Coconut source)
            pred, mv, *_checked("gallopingSearchRightPBounds", mv, (low, high)), 1))  #120 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(gallopingSearchRightPBounds)  #108 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #125 (line in Coconut source)

@_coconut_tco  #128 (line in Coconut source)
def gallopingSearchRightP(pred: _coconut.typing.Callable[[_coconut_typevar_A_5], bool], mv: MVector[_coconut_typevar_A_5]) -> IO[int]:  #125 (line in Coconut source)
    """
    gallopingSearchRightP :: (PrimMonad m, MVector v e) => (e -> Bool) -> v (PrimState m) e -> m Int
    """  #128 (line in Coconut source)
    return _coconut_tail_call_of(gallopingSearchRightPBounds)(pred, mv, 0, len(mv))  #129 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(gallopingSearchRightP)  #125 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #132 (line in Coconut source)

@_coconut_tco  #141 (line in Coconut source)
def binarySearchLByBounds(  #132 (line in Coconut source)
    cmp: Comparison[_coconut_typevar_A_6],  #133 (line in Coconut source)
    mv: MVector[_coconut_typevar_A_6],  #134 (line in Coconut source)
    x: _coconut_typevar_A_6,  #135 (line in Coconut source)
    low: int,  #136 (line in Coconut source)
    high: int  #137 (line in Coconut source)
    ) -> IO[int]:  #138 (line in Coconut source)
    """
    binarySearchLByBounds :: (PrimMonad m, MVector v e) => Comparison e -> v (PrimState m) e -> e -> Int -> Int -> m Int
    """  #141 (line in Coconut source)
    return _coconut_tail_call_of(binarySearchPBounds)(lambda y: cmp(y, x) != LT(), mv, low, high)  #142 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(binarySearchLByBounds)  #132 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #145 (line in Coconut source)

@_coconut_tco  #148 (line in Coconut source)
def binarySearchLBy(cmp: Comparison[_coconut_typevar_A_7], mv: MVector[_coconut_typevar_A_7], x: _coconut_typevar_A_7) -> IO[int]:  #145 (line in Coconut source)
    """
    binarySearchLBy :: (PrimMonad m, MVector v e) => Comparison e -> v (PrimState m) e -> e -> m Int
    """  #148 (line in Coconut source)
    return _coconut_tail_call_of(binarySearchLByBounds)(cmp, mv, x, 0, len(mv))  #149 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(binarySearchLBy)  #145 (line in Coconut source)


@_coconut_tco  #152 (line in Coconut source)
def binarySearchL(mv: MVector[T.Any], x: T.Any) -> IO[int]:  #152 (line in Coconut source)
    """
    binarySearchL :: (PrimMonad m, MVector v e, Ord e) => v (PrimState m) e -> e -> m Int
    -- the first index that x could go at, before anything the same
    """  #156 (line in Coconut source)
    return _coconut_tail_call_of(binarySearchLBy)(compare, mv, x)  #157 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(binarySearchL)  #152 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #160 (line in Coconut source)

@_coconut_tco  #169 (line in Coconut source)
def binarySearchRByBounds(  #160 (line in Coconut source)
    cmp: Comparison[_coconut_typevar_A_8],  #161 (line in Coconut source)
    mv: MVector[_coconut_typevar_A_8],  #162 (line in Coconut source)
    x: _coconut_typevar_A_8,  #163 (line in Coconut source)
    low: int,  #164 (line in Coconut source)
    high: int  #165 (line in Coconut source)
    ) -> IO[int]:  #166 (line in Coconut source)
    """
    binarySearchRByBounds :: (PrimMonad m, MVector v e) => Comparison e -> v (PrimState m) e -> e -> Int -> Int -> m Int
    """  #169 (line in Coconut source)
    return _coconut_tail_call_of(binarySearchPBounds)(lambda y: cmp(y, x) == GT(), mv, low, high)  #170 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(binarySearchRByBounds)  #160 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #173 (line in Coconut source)

@_coconut_tco  #176 (line in Coconut source)
def binarySearchRBy(cmp: Comparison[_coconut_typevar_A_9], mv: MVector[_coconut_typevar_A_9], x: _coconut_typevar_A_9) -> IO[int]:  #173 (line in Coconut source)
    """
    binarySearchRBy :: (PrimMonad m, MVector v e) => Comparison e -> v (PrimState m) e -> e -> m Int
    """  #176 (line in Coconut source)
    return _coconut_tail_call_of(binarySearchRByBounds)(cmp, mv, x, 0, len(mv))  #177 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(binarySearchRBy)  #173 (line in Coconut source)


@_coconut_tco  #180 (line in Coconut source)
def binarySearchR(mv: MVector[T.Any], x: T.Any) -> IO[int]:  #180 (line in Coconut source)
    """
    binarySearchR :: (PrimMonad m, MVector v e, Ord e) => v (PrimState m) e -> e -> m Int
    -- the last index that x could go at, after anything the same
    """  #184 (line in Coconut source)
    return _coconut_tail_call_of(binarySearchRBy)(compare, mv, x)  #185 (line in Coconut source)


#: binarySearch :: (PrimMonad m, MVector v e, Ord e) => v (PrimState m) e -> e -> m Int
#: (an index that x could go at; here, the first)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(binarySearchR)  #180 (line in Coconut source)


binarySearch = binarySearchL  #190 (line in Coconut source)

#: binarySearchBy :: (PrimMonad m, MVector v e) => Comparison e -> v (PrimState m) e -> e -> m Int
binarySearchBy = binarySearchLBy  #193 (line in Coconut source)

#: binarySearchByBounds :: (PrimMonad m, MVector v e) => Comparison e -> v (PrimState m) e -> e -> Int -> Int -> m Int
binarySearchByBounds = binarySearchLByBounds  #196 (line in Coconut source)


__all__ = [  #199 (line in Coconut source)
    "binarySearchPBounds",  #200 (line in Coconut source)
    "binarySearchP",  #201 (line in Coconut source)
    "gallopingSearchLeftPBounds",  #202 (line in Coconut source)
    "gallopingSearchLeftP",  #203 (line in Coconut source)
    "gallopingSearchRightPBounds",  #204 (line in Coconut source)
    "gallopingSearchRightP",  #205 (line in Coconut source)
    "binarySearchLByBounds",  #206 (line in Coconut source)
    "binarySearchLBy",  #207 (line in Coconut source)
    "binarySearchL",  #208 (line in Coconut source)
    "binarySearchRByBounds",  #209 (line in Coconut source)
    "binarySearchRBy",  #210 (line in Coconut source)
    "binarySearchR",  #211 (line in Coconut source)
    "binarySearch",  #212 (line in Coconut source)
    "binarySearchBy",  #213 (line in Coconut source)
    "binarySearchByBounds"]  #214 (line in Coconut source)
