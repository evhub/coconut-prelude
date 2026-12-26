#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xf62ec1f

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../../prelude-source/Data/Vector/Algorithms/Heap.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Vector.Algorithms.Heap (the vector-algorithms package): sorting mutable
vectors in place, and keeping a part of one as a heap, with its greatest
element first. Haskell's heaps have four children to a node, and so do these.

    @do
    async def greatest(mv: MVector[int], n: int) -> IO[Unit]:
        await heapify(compare, mv, 0, n)
        await pop(compare, mv, 0, n - 1)  # mv[n - 1] is the greatest
        return pure(())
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



if TYPE_CHECKING:  #13 (line in Coconut source)
    import typing as T  #13 (line in Coconut source)
else:  #13 (line in Coconut source)
    try:  #13 (line in Coconut source)
        T = _coconut.typing  #13 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #13 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #13 (line in Coconut source)

from prelude.base.io import IO  #15 (line in Coconut source)
from prelude.base.io import unIO  #15 (line in Coconut source)
from prelude.base.types import GT  #16 (line in Coconut source)
from prelude.base.types import LT  #16 (line in Coconut source)
from prelude.base.types import Unit  #16 (line in Coconut source)
from prelude.Data.Vector.Algorithms.Common import Comparison  # NOQA (re-exported)  #17 (line in Coconut source)
from prelude.Data.Vector.Algorithms.Common import partialSort  # NOQA (re-exported)  #17 (line in Coconut source)
from prelude.Data.Vector.Algorithms.Common import partialSortBy  # NOQA (re-exported)  #17 (line in Coconut source)
from prelude.Data.Vector.Algorithms.Common import partialSortByBounds  # NOQA (re-exported)  #17 (line in Coconut source)
from prelude.Data.Vector.Algorithms.Common import select  # NOQA (re-exported)  #17 (line in Coconut source)
from prelude.Data.Vector.Algorithms.Common import selectBy  # NOQA (re-exported)  #17 (line in Coconut source)
from prelude.Data.Vector.Algorithms.Common import selectByBounds  # NOQA (re-exported)  #17 (line in Coconut source)
from prelude.Data.Vector.Algorithms.Common import sort  # NOQA (re-exported)  #17 (line in Coconut source)
from prelude.Data.Vector.Algorithms.Common import sortBy  # NOQA (re-exported)  #17 (line in Coconut source)
from prelude.Data.Vector.Algorithms.Common import sortByBounds  # NOQA (re-exported)  #17 (line in Coconut source)
from prelude.Data.Vector.Algorithms.Common import sortUniq  # NOQA (re-exported)  #17 (line in Coconut source)
from prelude.Data.Vector.Algorithms.Common import sortUniqBy  # NOQA (re-exported)  #17 (line in Coconut source)
from prelude.Data.Vector.Mutable import MVector  #31 (line in Coconut source)
from prelude.Data.Vector.Mutable import _get  #31 (line in Coconut source)
from prelude.Data.Vector.Mutable import _put  #31 (line in Coconut source)


# (positions in the heap, whose first element is at low)
@_coconut_tco  #35 (line in Coconut source)
def _sift_down(  #35 (line in Coconut source)
    cmp: Comparison[T.Any],  #36 (line in Coconut source)
    mv: MVector[T.Any],  #37 (line in Coconut source)
    low: int,  #38 (line in Coconut source)
    size: int,  #39 (line in Coconut source)
    x: T.Any,  #40 (line in Coconut source)
    at: int  #41 (line in Coconut source)
    ) -> None:  #42 (line in Coconut source)
    """Put x at a position of a heap, or below it."""  #43 (line in Coconut source)
    children = range(4 * at + 1, min(4 * at + 5, size))  #44 (line in Coconut source)
    if not children:  #45 (line in Coconut source)
        return _coconut_tail_call_of(_put)(mv, low + at, x)  #46 (line in Coconut source)
    child = reduce(  #47 (line in Coconut source)
        lambda i, j: j if cmp(_get(mv, low + i), _get(mv, low + j)) == LT() else i, children)  #48 (line in Coconut source)
    if cmp(_get(mv, low + child), x) != GT():  #50 (line in Coconut source)
        return _coconut_tail_call_of(_put)(mv, low + at, x)  #51 (line in Coconut source)
    _put(mv, low + at, _get(mv, low + child))  #52 (line in Coconut source)
    return _coconut_tail_call_of(_sift_down)(cmp, mv, low, size, x, child)  #53 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sift_down)  #35 (line in Coconut source)


@_coconut_tco  #56 (line in Coconut source)
def _sift_up(  #56 (line in Coconut source)
    cmp: Comparison[T.Any],  #57 (line in Coconut source)
    mv: MVector[T.Any],  #58 (line in Coconut source)
    low: int,  #59 (line in Coconut source)
    x: T.Any,  #60 (line in Coconut source)
    at: int  #61 (line in Coconut source)
    ) -> None:  #62 (line in Coconut source)
    """Put x at the end of a heap, or above it."""  #63 (line in Coconut source)
    while True:  #56 (line in Coconut source)
        parent = (at - 1) // 4  #64 (line in Coconut source)
        if at == 0 or cmp(x, _get(mv, low + parent)) != GT():  #65 (line in Coconut source)
            return _coconut_tail_call_of(_put)(mv, low + at, x)  #66 (line in Coconut source)
        _put(mv, low + at, _get(mv, low + parent))  #67 (line in Coconut source)
        try:  #68 (line in Coconut source)
            _coconut_tre_check_0 = _sift_up is _coconut_recursive_func_0  #68 (line in Coconut source)
        except _coconut.NameError:  #68 (line in Coconut source)
            _coconut_tre_check_0 = False  #68 (line in Coconut source)
        if not TYPE_CHECKING and _coconut_tre_check_0:  #68 (line in Coconut source)
            (cmp, mv, low, x, at,) = (cmp, mv, low, x, parent,)  #68 (line in Coconut source)
            continue  #68 (line in Coconut source)
        else:  #68 (line in Coconut source)
            return _coconut_tail_call_of(_sift_up)(cmp, mv, low, x, parent)  #68 (line in Coconut source)
        return None  #56 (line in Coconut source)


_coconut_recursive_func_0 = _sift_up  #56 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sift_up)  #56 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #71 (line in Coconut source)

@_coconut_tco  #75 (line in Coconut source)
def heapify(cmp: Comparison[_coconut_typevar_A_0], mv: MVector[_coconut_typevar_A_0], low: int, high: int) -> IO[Unit]:  #71 (line in Coconut source)
    """
    heapify :: (PrimMonad m, MVector v e) => Comparison e -> v (PrimState m) e -> Int -> Int -> m ()
    -- makes the elements from low up to high a heap
    """  #75 (line in Coconut source)
    return _coconut_tail_call_of(IO)(  #76 (line in Coconut source)
        lambda: (const(()))(  #81 (line in Coconut source)
        consume(  #76 (line in Coconut source)
        map(  #77 (line in Coconut source)
            lambda at: _sift_down(cmp, mv, low, high - low, _get(mv, low + at), at),  #78 (line in Coconut source)
            range((high - low + 2) // 4 - 1, -1, -1)))))  #79 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(heapify)  #71 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #84 (line in Coconut source)

@_coconut_tco  #89 (line in Coconut source)
def pop(cmp: Comparison[_coconut_typevar_A_1], mv: MVector[_coconut_typevar_A_1], low: int, high: int) -> IO[Unit]:  #84 (line in Coconut source)
    """
    pop :: (PrimMonad m, MVector v e) => Comparison e -> v (PrimState m) e -> Int -> Int -> m ()
    -- swaps the greatest element of the heap from low up to high with the one
    --  at high, which joins the heap
    """  #89 (line in Coconut source)
    return _coconut_tail_call_of(popTo)(cmp, mv, low, high, high)  #90 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pop)  #84 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #93 (line in Coconut source)

@_coconut_tco  #103 (line in Coconut source)
def popTo(  #93 (line in Coconut source)
    cmp: Comparison[_coconut_typevar_A_2],  #94 (line in Coconut source)
    mv: MVector[_coconut_typevar_A_2],  #95 (line in Coconut source)
    low: int,  #96 (line in Coconut source)
    high: int,  #97 (line in Coconut source)
    to: int  #98 (line in Coconut source)
    ) -> IO[Unit]:  #99 (line in Coconut source)
    """
    popTo :: (PrimMonad m, MVector v e) => Comparison e -> v (PrimState m) e -> Int -> Int -> Int -> m ()
    -- swaps the greatest element of a heap with the one at to
    """  #103 (line in Coconut source)

    def run() -> Unit:  #105 (line in Coconut source)
        x = _get(mv, to)  #106 (line in Coconut source)
        _put(mv, to, _get(mv, low))  #107 (line in Coconut source)
        _sift_down(cmp, mv, low, high - low, x, 0)  #108 (line in Coconut source)
        return ()  #109 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(run, None, lambda: {"Unit": lambda: Unit})  #105 (line in Coconut source)


    return _coconut_tail_call_of(IO)(run)  #111 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(popTo)  #93 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #114 (line in Coconut source)

@_coconut_tco  #125 (line in Coconut source)
def sortHeap(  #114 (line in Coconut source)
    cmp: Comparison[_coconut_typevar_A_3],  #115 (line in Coconut source)
    mv: MVector[_coconut_typevar_A_3],  #116 (line in Coconut source)
    low: int,  #117 (line in Coconut source)
    middle: int,  #118 (line in Coconut source)
    high: int  #119 (line in Coconut source)
    ) -> IO[Unit]:  #120 (line in Coconut source)
    """
    sortHeap :: (PrimMonad m, MVector v e) => Comparison e -> v (PrimState m) e -> Int -> Int -> Int -> m ()
    -- pops the heap from low up to high until its greatest elements are sorted
    --  from middle up to high
    """  #125 (line in Coconut source)
    return _coconut_tail_call_of(IO)(  #126 (line in Coconut source)
        lambda: (const(()))(  #132 (line in Coconut source)
        consume(  #127 (line in Coconut source)
            map(  #128 (line in Coconut source)
                lambda i: unIO(pop(cmp, mv, low, i)),  #129 (line in Coconut source)
                range(high - 1, max(middle, low) - 1, -1)))))  #130 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sortHeap)  #114 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #136 (line in Coconut source)

@_coconut_tco  #146 (line in Coconut source)
def heapInsert(  #136 (line in Coconut source)
    cmp: Comparison[_coconut_typevar_A_4],  #137 (line in Coconut source)
    mv: MVector[_coconut_typevar_A_4],  #138 (line in Coconut source)
    low: int,  #139 (line in Coconut source)
    high: int,  #140 (line in Coconut source)
    x:  #141 (line in Coconut source)
    _coconut_typevar_A_4) -> IO[Unit]:  #142 (line in Coconut source)
    """
    heapInsert :: (PrimMonad m, MVector v e) => Comparison e -> v (PrimState m) e -> Int -> Int -> e -> m ()
    -- adds x to the heap from low up to high, which will then include high
    """  #146 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: (() if (__coconut_none_coalesce_0__ := _sift_up(cmp, mv, low, x, high - low)) is None else __coconut_none_coalesce_0__))  #147 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(heapInsert)  #136 (line in Coconut source)


__all__ = [  #150 (line in Coconut source)
    "Comparison",  #151 (line in Coconut source)
    "partialSort",  #152 (line in Coconut source)
    "partialSortBy",  #153 (line in Coconut source)
    "partialSortByBounds",  #154 (line in Coconut source)
    "select",  #155 (line in Coconut source)
    "selectBy",  #156 (line in Coconut source)
    "selectByBounds",  #157 (line in Coconut source)
    "sort",  #158 (line in Coconut source)
    "sortBy",  #159 (line in Coconut source)
    "sortByBounds",  #160 (line in Coconut source)
    "sortUniq",  #161 (line in Coconut source)
    "sortUniqBy",  #162 (line in Coconut source)
    "heapify",  #163 (line in Coconut source)
    "pop",  #164 (line in Coconut source)
    "popTo",  #165 (line in Coconut source)
    "sortHeap",  #166 (line in Coconut source)
    "heapInsert"]  #167 (line in Coconut source)
