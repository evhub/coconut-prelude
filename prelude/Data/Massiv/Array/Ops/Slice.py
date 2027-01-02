#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x486cde5f

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../../../prelude-source/Data/Massiv/Array/Ops/Slice.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Massiv.Array.Ops.Slice: arrays of one dimension less, such as the rows and columns of a matrix.

Custom operators have to be imported by name:

    from prelude.Data.Massiv.Array import operator !>, operator <!
    m !> 0    # the first row
    m <! 0    # the first column
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__))))))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-4])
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
from __coconut__ import *  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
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



if TYPE_CHECKING:  #11 (line in Coconut source)
    import typing as T  #11 (line in Coconut source)
else:  #11 (line in Coconut source)
    try:  #11 (line in Coconut source)
        T = _coconut.typing  #11 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #11 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #11 (line in Coconut source)

from prelude.Data.Massiv.Core import Array  #13 (line in Coconut source)
from prelude.Data.Massiv.Core import Dim  #13 (line in Coconut source)
from prelude.Data.Massiv.Core import fromDims  #13 (line in Coconut source)
from prelude.Data.Massiv.Core import IndexOutOfBoundsException  #13 (line in Coconut source)
from prelude.Data.Massiv.Core import insertDim_  #13 (line in Coconut source)
from prelude.Data.Massiv.Core import manifest  #13 (line in Coconut source)
from prelude.Data.Massiv.Core import pulled  #13 (line in Coconut source)
from prelude.Data.Massiv.Core import pullOutSz_  #13 (line in Coconut source)
from prelude.Data.Massiv.Core import throwing  #13 (line in Coconut source)
from prelude.Data.Massiv.Core import unconsSz  #13 (line in Coconut source)
from prelude.Data.Massiv.Core import Vector  #13 (line in Coconut source)




_coconut_typevar_E_0 = _coconut.typing.TypeVar("_coconut_typevar_E_0", infer_variance=True)  #36 (line in Coconut source)

@_coconut_tco  #37 (line in Coconut source)
def slice_(dim: Dim, i: int, arr: Array[T.Any, _coconut_typevar_E_0]) -> Array[T.Any, _coconut_typevar_E_0]:  #36 (line in Coconut source)
    """What there is at one place along a dimension: Haskell's (<!>)."""  #37 (line in Coconut source)
    n, rest = pullOutSz_(arr.size, dim)  #38 (line in Coconut source)
    if not 0 <= i < tuple(n)[0]:  #39 (line in Coconut source)
        raise IndexOutOfBoundsException(n, i)  #40 (line in Coconut source)
    if dim == arr.size.dimensions:  #41 (line in Coconut source)
        return _coconut_tail_call_of(_outer)(i, arr)  #42 (line in Coconut source)
    return _coconut_tail_call_of(pulled)(arr.comp, fromDims(tuple(rest)), lambda ix: arr.at(insertDim_(ix, dim, i)))  #43 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(slice_)  #36 (line in Coconut source)


@_coconut_tco  #46 (line in Coconut source)
def _outer(i: int, arr: Array[T.Any, T.Any]) -> Array[T.Any, T.Any]:  #46 (line in Coconut source)
    """Outer slices are next to each other in memory."""  #47 (line in Coconut source)
    _coconut_where_rest_0 = unconsSz(arr.size)[1]  #55 (line in Coconut source)
    _coconut_where_step_0 = _coconut_where_rest_0.totalElem  #56 (line in Coconut source)


    if arr.isManifest:  #52 (line in Coconut source)
        return _coconut_tail_call_of(manifest)(  #49 (line in Coconut source)
                arr.representation, arr.comp, _coconut_where_rest_0, arr.values[i * _coconut_where_step_0:(i + 1) * _coconut_where_step_0])  #50 (line in Coconut source)
    return _coconut_tail_call_of(pulled)(arr.comp, _coconut_where_rest_0, lambda ix: arr.at(insertDim_(ix, arr.size.dimensions, i)))  #53 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_outer)  #46 (line in Coconut source)


@_coconut_tco  #59 (line in Coconut source)
def _coconut_op_U21_U3e(arr: Array[T.Any, T.Any], i: int) -> Array[T.Any, T.Any]:  #59 (line in Coconut source)
    """
    (!>) :: (Index ix, Source r e) => Array r ix e -> Int -> Array r (Lower ix) e
    """  #62 (line in Coconut source)
    return _coconut_tail_call_of(slice_)(arr.size.dimensions, i, arr)  #63 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U21_U3e)  #59 (line in Coconut source)


@_coconut_tco  #66 (line in Coconut source)
def _coconut_op_U3c_U21(arr: Array[T.Any, T.Any], i: int) -> Array[T.Any, T.Any]:  #66 (line in Coconut source)
    """
    (<!) :: (Index ix, Source r e) => Array r ix e -> Int -> Array D (Lower ix) e
    """  #69 (line in Coconut source)
    return _coconut_tail_call_of(slice_)(1, i, arr)  #70 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U21)  #66 (line in Coconut source)


@_coconut_tco  #73 (line in Coconut source)
def _coconut_op_U3c_U21_U3e(arr: Array[T.Any, T.Any], at: (_coconut.typing.Tuple[Dim, int])) -> Array[T.Any, T.Any]:  #73 (line in Coconut source)
    """
    (<!>) :: (Index ix, Source r e) => Array r ix e -> (Dim, Int) -> Array D (Lower ix) e
    """  #76 (line in Coconut source)
    return _coconut_tail_call_of(slice_)(*at, arr)  #77 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U21_U3e)  #73 (line in Coconut source)


_sliceM = throwing(slice_)  #80 (line in Coconut source)


@_coconut_tco  #83 (line in Coconut source)
def _coconut_op_U21_U3f_U3e(arr: Array[T.Any, T.Any], i: int) -> T.Any:  #83 (line in Coconut source)
    """
    (!?>) :: (MonadThrow m, Index ix, Source r e) => Array r ix e -> Int -> m (Array r (Lower ix) e)
    """  #86 (line in Coconut source)
    return _coconut_tail_call_of(_sliceM)(arr.size.dimensions, i, arr)  #87 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U21_U3f_U3e)  #83 (line in Coconut source)


@_coconut_tco  #90 (line in Coconut source)
def _coconut_op_U3c_U21_U3f(arr: Array[T.Any, T.Any], i: int) -> T.Any:  #90 (line in Coconut source)
    """
    (<!?) :: (MonadThrow m, Index ix, Source r e) => Array r ix e -> Int -> m (Array D (Lower ix) e)
    """  #93 (line in Coconut source)
    return _coconut_tail_call_of(_sliceM)(1, i, arr)  #94 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U21_U3f)  #90 (line in Coconut source)


@_coconut_tco  #97 (line in Coconut source)
def _coconut_op_U3c_U21_U3f_U3e(arr: Array[T.Any, T.Any], at: (_coconut.typing.Tuple[Dim, int])) -> T.Any:  #97 (line in Coconut source)
    """
    (<!?>) :: (MonadThrow m, Index ix, Source r e) => Array r ix e -> (Dim, Int) -> m (Array D (Lower ix) e)
    """  #100 (line in Coconut source)
    return _coconut_tail_call_of(_sliceM)(*at, arr)  #101 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U21_U3f_U3e)  #97 (line in Coconut source)


@_coconut_tco  #104 (line in Coconut source)
def withinSlices(dim: Dim, arr: Array[T.Any, T.Any]) -> Vector[Array[T.Any, T.Any]]:  #104 (line in Coconut source)
    """
    withinSlices' :: (Index ix, Source r e) => Dim -> Array r ix e -> Array D Ix1 (Array D (Lower ix) e)
    -- all slices along a dimension
    """  #108 (line in Coconut source)
    _coconut_where_n_0 = pullOutSz_(arr.size, dim)[0]  #110 (line in Coconut source)


    return _coconut_tail_call_of(pulled)(arr.comp, _coconut_where_n_0.unSz, lambda i: slice_(dim, i, arr))  #109 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(withinSlices)  #104 (line in Coconut source)


withinSlicesM = throwing(withinSlices)  #113 (line in Coconut source)


@_coconut_tco  #116 (line in Coconut source)
def outerSlices(arr: Array[T.Any, T.Any]) -> Vector[Array[T.Any, T.Any]]:  #116 (line in Coconut source)
    """
    outerSlices :: (Index ix, Source r e) => Array r ix e -> Array D Ix1 (Array r (Lower ix) e)
    -- the rows of a matrix
    """  #120 (line in Coconut source)
    return _coconut_tail_call_of(withinSlices)(arr.size.dimensions, arr)  #121 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(outerSlices)  #116 (line in Coconut source)


@_coconut_tco  #124 (line in Coconut source)
def innerSlices(arr: Array[T.Any, T.Any]) -> Vector[Array[T.Any, T.Any]]:  #124 (line in Coconut source)
    """
    innerSlices :: (Index ix, Source r e) => Array r ix e -> Array D Ix1 (Array D (Lower ix) e)
    -- the columns of a matrix
    """  #128 (line in Coconut source)
    return _coconut_tail_call_of(withinSlices)(1, arr)  #129 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(innerSlices)  #124 (line in Coconut source)


__all__ = [  #132 (line in Coconut source)
    "innerSlices",  #133 (line in Coconut source)
    "outerSlices",  #134 (line in Coconut source)
    "slice_",  #135 (line in Coconut source)
    "withinSlices",  #136 (line in Coconut source)
    "withinSlicesM", "_coconut_op_U21_U3e", "_coconut_op_U3c_U21", "_coconut_op_U3c_U21_U3e", "_coconut_op_U21_U3f_U3e", "_coconut_op_U3c_U21_U3f", "_coconut_op_U3c_U21_U3f_U3e"]  #137 (line in Coconut source)
