#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xe3a6219a

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../../prelude-source/Data/Vector/Algorithms/Optimal.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Vector.Algorithms.Optimal (the vector-algorithms package): sorting two,
three, or four elements of a mutable vector.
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
from prelude.base.types import Unit  #9 (line in Coconut source)
from prelude.Data.Vector.Algorithms.Common import Comparison  #10 (line in Coconut source)
from prelude.Data.Vector.Algorithms.Common import _sort  #10 (line in Coconut source)
from prelude.Data.Vector.Mutable import MVector  #11 (line in Coconut source)
from prelude.Data.Vector.Mutable import _get  #11 (line in Coconut source)
from prelude.Data.Vector.Mutable import _put  #11 (line in Coconut source)


@_coconut_tco  #14 (line in Coconut source)
def _sort_at(  #14 (line in Coconut source)
    cmp: Comparison[T.Any],  #15 (line in Coconut source)
    mv: MVector[T.Any],  #16 (line in Coconut source)
    at: T.Tuple[int, ...]  #17 (line in Coconut source)
    ) -> IO[Unit]:  #18 (line in Coconut source)
    def run() -> Unit:  #19 (line in Coconut source)
        xs = _sort(cmp, [_get(mv, i) for i in at])  #20 (line in Coconut source)
        consume(starmap(_coconut_partial(_put, mv), zip(at, xs)))  #21 (line in Coconut source)
        return ()  #22 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(run, None, lambda: {"Unit": lambda: Unit})  #19 (line in Coconut source)


    return _coconut_tail_call_of(IO)(run)  #24 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sort_at)  #14 (line in Coconut source)


@_coconut_tco  #27 (line in Coconut source)
def sort2ByIndex(  #27 (line in Coconut source)
    cmp: Comparison[T.Any],  #28 (line in Coconut source)
    mv: MVector[T.Any],  #29 (line in Coconut source)
    i: int,  #30 (line in Coconut source)
    j: int  #31 (line in Coconut source)
    ) -> IO[Unit]:  #32 (line in Coconut source)
    """
    sort2ByIndex :: (PrimMonad m, MVector v e) => Comparison e -> v (PrimState m) e -> Int -> Int -> m ()
    -- sorts the elements at two indices, with the lower one to go at i
    """  #36 (line in Coconut source)
    return _coconut_tail_call_of(_sort_at)(cmp, mv, (i, j))  #37 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sort2ByIndex)  #27 (line in Coconut source)


@_coconut_tco  #40 (line in Coconut source)
def sort2ByOffset(cmp: Comparison[T.Any], mv: MVector[T.Any], i: int) -> IO[Unit]:  #40 (line in Coconut source)
    """
    sort2ByOffset :: (PrimMonad m, MVector v e) => Comparison e -> v (PrimState m) e -> Int -> m ()
    -- sorts the elements at i and i + 1
    """  #44 (line in Coconut source)
    return _coconut_tail_call_of(_sort_at)(cmp, mv, (i, i + 1))  #45 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sort2ByOffset)  #40 (line in Coconut source)


@_coconut_tco  #48 (line in Coconut source)
def sort3ByIndex(  #48 (line in Coconut source)
    cmp: Comparison[T.Any],  #49 (line in Coconut source)
    mv: MVector[T.Any],  #50 (line in Coconut source)
    i: int,  #51 (line in Coconut source)
    j: int,  #52 (line in Coconut source)
    k: int  #53 (line in Coconut source)
    ) -> IO[Unit]:  #54 (line in Coconut source)
    """
    sort3ByIndex :: (PrimMonad m, MVector v e) => Comparison e -> v (PrimState m) e -> Int -> Int -> Int -> m ()
    """  #57 (line in Coconut source)
    return _coconut_tail_call_of(_sort_at)(cmp, mv, (i, j, k))  #58 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sort3ByIndex)  #48 (line in Coconut source)


@_coconut_tco  #61 (line in Coconut source)
def sort3ByOffset(cmp: Comparison[T.Any], mv: MVector[T.Any], i: int) -> IO[Unit]:  #61 (line in Coconut source)
    """
    sort3ByOffset :: (PrimMonad m, MVector v e) => Comparison e -> v (PrimState m) e -> Int -> m ()
    """  #64 (line in Coconut source)
    return _coconut_tail_call_of(_sort_at)(cmp, mv, (i, i + 1, i + 2))  #65 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sort3ByOffset)  #61 (line in Coconut source)


@_coconut_tco  #68 (line in Coconut source)
def sort4ByIndex(  #68 (line in Coconut source)
    cmp: Comparison[T.Any],  #69 (line in Coconut source)
    mv: MVector[T.Any],  #70 (line in Coconut source)
    i: int,  #71 (line in Coconut source)
    j: int,  #72 (line in Coconut source)
    k: int,  #73 (line in Coconut source)
    l: int  #74 (line in Coconut source)
    ) -> IO[Unit]:  #75 (line in Coconut source)
    """
    sort4ByIndex :: (PrimMonad m, MVector v e) => Comparison e -> v (PrimState m) e -> Int -> Int -> Int -> Int -> m ()
    """  #78 (line in Coconut source)
    return _coconut_tail_call_of(_sort_at)(cmp, mv, (i, j, k, l))  #79 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sort4ByIndex)  #68 (line in Coconut source)


@_coconut_tco  #82 (line in Coconut source)
def sort4ByOffset(cmp: Comparison[T.Any], mv: MVector[T.Any], i: int) -> IO[Unit]:  #82 (line in Coconut source)
    """
    sort4ByOffset :: (PrimMonad m, MVector v e) => Comparison e -> v (PrimState m) e -> Int -> m ()
    """  #85 (line in Coconut source)
    return _coconut_tail_call_of(_sort_at)(cmp, mv, (i, i + 1, i + 2, i + 3))  #86 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sort4ByOffset)  #82 (line in Coconut source)


__all__ = [  #89 (line in Coconut source)
    "Comparison",  #90 (line in Coconut source)
    "sort2ByIndex",  #91 (line in Coconut source)
    "sort2ByOffset",  #92 (line in Coconut source)
    "sort3ByIndex",  #93 (line in Coconut source)
    "sort3ByOffset",  #94 (line in Coconut source)
    "sort4ByIndex",  #95 (line in Coconut source)
    "sort4ByOffset"]  #96 (line in Coconut source)
