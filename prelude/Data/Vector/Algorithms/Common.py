#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x734afd46

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../../prelude-source/Data/Vector/Algorithms/Common.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Vector.Algorithms.Common: what the modules of Data.Vector.Algorithms
share: sorting, partial sorting, and selection of a range of a mutable vector.

Haskell's vector-algorithms has a choice of sorting algorithms, which are
written out in Haskell; Python's own sort (a stable merge sort) is faster than
any that could be written here, so they're all that one.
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



if TYPE_CHECKING:  #10 (line in Coconut source)
    import typing as T  #10 (line in Coconut source)
else:  #10 (line in Coconut source)
    try:  #10 (line in Coconut source)
        T = _coconut.typing  #10 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #10 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #10 (line in Coconut source)

from prelude.base.io import IO  #12 (line in Coconut source)
from prelude.base.types import EQ  #13 (line in Coconut source)
from prelude.base.types import Ordering  #13 (line in Coconut source)
from prelude.base.types import Unit  #13 (line in Coconut source)
from prelude.base.types import compare as _compare  #13 (line in Coconut source)
from prelude.base.types import error  #13 (line in Coconut source)
from prelude.Data.List import sortBy as _sorted_by  #14 (line in Coconut source)
from prelude.Data.Vector.Mutable import MVector  #15 (line in Coconut source)
from prelude.Data.Vector.Mutable import _elems  #15 (line in Coconut source)
from prelude.Data.Vector.Mutable import slice as _slice  #15 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #18 (line in Coconut source)
if TYPE_CHECKING:  #18 (line in Coconut source)
    Comparison = _coconut.TypeAliasType("Comparison", '_coconut.typing.Callable[[_coconut_typevar_A_0, _coconut_typevar_A_0], Ordering]', type_params=(_coconut_typevar_A_0,))  # type: _coconut.typing.TypeAlias  #18 (line in Coconut source)
else:  #18 (line in Coconut source)
    Comparison = _coconut_type_alias('Comparison', '_coconut.typing.Callable[[_coconut_typevar_A_0, _coconut_typevar_A_0], Ordering]', _coconut.globals(), None, None, (_coconut_typevar_A_0,))  #18 (line in Coconut source)



#: compare, for any type
_natural: Comparison[T.Any] = _compare  #22 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #22 (line in Coconut source)


@_coconut_tco  #25 (line in Coconut source)
def _checked(name: str, mv: MVector[T.Any], bounds: (_coconut.typing.Tuple[int, int])) -> (_coconut.typing.Tuple[int, int]):  #25 (line in Coconut source)
    if 0 <= bounds[0] <= bounds[1] <= len(mv):  #26 (line in Coconut source)
        return bounds  #26 (line in Coconut source)
    return _coconut_tail_call_of(error)(  #26 (line in Coconut source)
        f"{name}: bounds {bounds} outside of a vector of length {len(mv)}")  #27 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_checked)  #25 (line in Coconut source)


def _rearrange(  #31 (line in Coconut source)
    name: str,  #32 (line in Coconut source)
    func: _coconut.typing.Callable[[T.List[T.Any]], T.List[T.Any]],  #33 (line in Coconut source)
    mv: MVector[T.Any],  #34 (line in Coconut source)
    bounds: (_coconut.typing.Tuple[int, int])  #35 (line in Coconut source)
    ) -> None:  #36 (line in Coconut source)
    """Put func of a range of a vector in its place."""  #37 (line in Coconut source)
    low, high = _checked(name, mv, bounds)  #38 (line in Coconut source)
    start = mv._offset + low  #39 (line in Coconut source)
    end = mv._offset + high  #40 (line in Coconut source)
    mv._items[start:end] = func(mv._items[start:end])  # NOQA (an MVector is mutable by design)  #41 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_rearrange)  #31 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #44 (line in Coconut source)

def _sort(cmp: Comparison[_coconut_typevar_A_1], xs: T.List[_coconut_typevar_A_1]) -> T.List[_coconut_typevar_A_1]:  #44 (line in Coconut source)
    return sorted(T.cast(T.List[T.Any], xs)) if cmp is _natural else list(_sorted_by(cmp, xs))  #45 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sort)  #44 (line in Coconut source)


@_coconut_tco  #48 (line in Coconut source)
def sort(mv: MVector[T.Any]) -> IO[Unit]:  #48 (line in Coconut source)
    """
    sort :: (PrimMonad m, MVector v e, Ord e) => v (PrimState m) e -> m ()
    """  #51 (line in Coconut source)
    return _coconut_tail_call_of(sortBy)(_natural, mv)  #52 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sort)  #48 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #55 (line in Coconut source)

@_coconut_tco  #58 (line in Coconut source)
def sortBy(cmp: Comparison[_coconut_typevar_A_2], mv: MVector[_coconut_typevar_A_2]) -> IO[Unit]:  #55 (line in Coconut source)
    """
    sortBy :: (PrimMonad m, MVector v e) => Comparison e -> v (PrimState m) e -> m ()
    """  #58 (line in Coconut source)
    return _coconut_tail_call_of(sortByBounds)(cmp, mv, 0, len(mv))  #59 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sortBy)  #55 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #62 (line in Coconut source)

@_coconut_tco  #71 (line in Coconut source)
def sortByBounds(  #62 (line in Coconut source)
    cmp: Comparison[_coconut_typevar_A_3],  #63 (line in Coconut source)
    mv: MVector[_coconut_typevar_A_3],  #64 (line in Coconut source)
    low: int,  #65 (line in Coconut source)
    high: int  #66 (line in Coconut source)
    ) -> IO[Unit]:  #67 (line in Coconut source)
    """
    sortByBounds :: (PrimMonad m, MVector v e) => Comparison e -> v (PrimState m) e -> Int -> Int -> m ()
    -- sorts the elements from low up to high
    """  #71 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: (() if (__coconut_none_coalesce_0__ := _rearrange("sortByBounds", _coconut_partial(_sort, cmp), mv, (low, high))) is None else __coconut_none_coalesce_0__))  #72 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sortByBounds)  #62 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #75 (line in Coconut source)

@_coconut_tco  #78 (line in Coconut source)
def sortUniq(mv: MVector[_coconut_typevar_A_4]) -> IO[MVector[_coconut_typevar_A_4]]:  #75 (line in Coconut source)
    """
    sortUniq :: (PrimMonad m, MVector v e, Ord e) => v (PrimState m) e -> m (v (PrimState m) e)
    """  #78 (line in Coconut source)
    return _coconut_tail_call_of(sortUniqBy)(_natural, mv)  #79 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sortUniq)  #75 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #82 (line in Coconut source)

@_coconut_tco  #86 (line in Coconut source)
def sortUniqBy(cmp: Comparison[_coconut_typevar_A_5], mv: MVector[_coconut_typevar_A_5]) -> IO[MVector[_coconut_typevar_A_5]]:  #82 (line in Coconut source)
    """
    sortUniqBy :: (PrimMonad m, MVector v e) => Comparison e -> v (PrimState m) e -> m (v (PrimState m) e)
    -- sorts, and results in the part of the vector with one of each element
    """  #86 (line in Coconut source)
    return _coconut_tail_call_of(sortBy(cmp, mv).__bind__)(lambda _: uniqueMutableBy(cmp, mv))  #87 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sortUniqBy)  #82 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #90 (line in Coconut source)

def _uniques(cmp: Comparison[_coconut_typevar_A_6], xs: T.List[_coconut_typevar_A_6]) -> T.List[_coconut_typevar_A_6]:  #90 (line in Coconut source)
    return xs[:1] + [y for x, y in zip(xs, xs[1:]) if cmp(x, y) != EQ()]  #91 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_uniques)  #90 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #94 (line in Coconut source)

@_coconut_tco  #99 (line in Coconut source)
def uniqueMutableBy(cmp: Comparison[_coconut_typevar_A_7], mv: MVector[_coconut_typevar_A_7]) -> IO[MVector[_coconut_typevar_A_7]]:  #94 (line in Coconut source)
    """
    uniqueMutableBy :: (PrimMonad m, MVector v a) => Comparison a -> v (PrimState m) a -> m (v (PrimState m) a)
    -- moves the elements that aren't the same as the ones before them to the
    --  front, and results in those
    """  #99 (line in Coconut source)

    @_coconut_tco  #101 (line in Coconut source)
    def run() -> MVector[_coconut_typevar_A_7]:  #101 (line in Coconut source)
        uniques = _uniques(cmp, _elems(mv))  #102 (line in Coconut source)
        _rearrange("uniqueMutableBy", const(uniques), mv, (0, len(uniques)))  #103 (line in Coconut source)
        return _coconut_tail_call_of(_slice)(0, len(uniques), mv)  #104 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(run, None, lambda: {"MVector": lambda: MVector, "_coconut_typevar_A_7": lambda: _coconut_typevar_A_7})  #101 (line in Coconut source)


    return _coconut_tail_call_of(IO)(run)  #106 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(uniqueMutableBy)  #94 (line in Coconut source)


@_coconut_tco  #109 (line in Coconut source)
def select(mv: MVector[T.Any], k: int) -> IO[Unit]:  #109 (line in Coconut source)
    """
    select :: (PrimMonad m, MVector v e, Ord e) => v (PrimState m) e -> Int -> m ()
    -- moves the k least elements to the front, in no particular order
    """  #113 (line in Coconut source)
    return _coconut_tail_call_of(selectBy)(_natural, mv, k)  #114 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(select)  #109 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #117 (line in Coconut source)

@_coconut_tco  #120 (line in Coconut source)
def selectBy(cmp: Comparison[_coconut_typevar_A_8], mv: MVector[_coconut_typevar_A_8], k: int) -> IO[Unit]:  #117 (line in Coconut source)
    """
    selectBy :: (PrimMonad m, MVector v e) => Comparison e -> v (PrimState m) e -> Int -> m ()
    """  #120 (line in Coconut source)
    return _coconut_tail_call_of(selectByBounds)(cmp, mv, k, 0, len(mv))  #121 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(selectBy)  #117 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #124 (line in Coconut source)

@_coconut_tco  #134 (line in Coconut source)
def selectByBounds(  #124 (line in Coconut source)
    cmp: Comparison[_coconut_typevar_A_9],  #125 (line in Coconut source)
    mv: MVector[_coconut_typevar_A_9],  #126 (line in Coconut source)
    k: int,  #127 (line in Coconut source)
    low: int,  #128 (line in Coconut source)
    high: int  #129 (line in Coconut source)
    ) -> IO[Unit]:  #130 (line in Coconut source)
    """
    selectByBounds :: (PrimMonad m, MVector v e) => Comparison e -> v (PrimState m) e -> Int -> Int -> Int -> m ()
    -- moves the k least elements from low up to high to low and on
    """  #134 (line in Coconut source)
    if k > 0:  #135 (line in Coconut source)
        return _coconut_tail_call_of(sortByBounds)(cmp, mv, low, high)  #135 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: ())  #135 (line in Coconut source)


#: partialSort :: (PrimMonad m, MVector v e, Ord e) => v (PrimState m) e -> Int -> m ()
#: (moves the k least elements to the front, sorted)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(selectByBounds)  #124 (line in Coconut source)


partialSort = select  #140 (line in Coconut source)

#: partialSortBy :: (PrimMonad m, MVector v e) => Comparison e -> v (PrimState m) e -> Int -> m ()
partialSortBy = selectBy  #143 (line in Coconut source)

#: partialSortByBounds :: (PrimMonad m, MVector v e) => Comparison e -> v (PrimState m) e -> Int -> Int -> Int -> m ()
partialSortByBounds = selectByBounds  #146 (line in Coconut source)


__all__ = [  #149 (line in Coconut source)
    "sort",  #150 (line in Coconut source)
    "sortBy",  #151 (line in Coconut source)
    "sortByBounds",  #152 (line in Coconut source)
    "sortUniq",  #153 (line in Coconut source)
    "sortUniqBy",  #154 (line in Coconut source)
    "uniqueMutableBy",  #155 (line in Coconut source)
    "select",  #156 (line in Coconut source)
    "selectBy",  #157 (line in Coconut source)
    "selectByBounds",  #158 (line in Coconut source)
    "partialSort",  #159 (line in Coconut source)
    "partialSortBy",  #160 (line in Coconut source)
    "partialSortByBounds",  #161 (line in Coconut source)
    "Comparison"]  #162 (line in Coconut source)
