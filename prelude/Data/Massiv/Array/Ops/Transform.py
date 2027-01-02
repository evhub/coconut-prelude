#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x7b75ca4c

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../../../prelude-source/Data/Massiv/Array/Ops/Transform.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Massiv.Array.Ops.Transform: the same elements at other places, and arrays from parts of others.

What ends in an underscore raises an exception if the sizes don't fit, and what ends in M
gives it to any MonadThrow (Maybe, Either, IO, …).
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
if TYPE_CHECKING:
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, fmap, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, py_isinstance, py_issubclass, MatchError, CoconutWarning, MYPY, enumerate, filter, isinstance, issubclass, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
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



if TYPE_CHECKING:  #8 (line in Coconut source)
    import typing as T  #8 (line in Coconut source)
else:  #8 (line in Coconut source)
    try:  #8 (line in Coconut source)
        T = _coconut.typing  #8 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #8 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #8 (line in Coconut source)
from itertools import chain as _chain  #9 (line in Coconut source)

from prelude.base.classes import mappend  #11 (line in Coconut source)
from prelude.Data.Massiv.Array.Ops.Construct import empty  #12 (line in Coconut source)
from prelude.Data.Massiv.Array.Ops.Construct import resized  #12 (line in Coconut source)
from prelude.Data.Massiv.Core import Array  #13 (line in Coconut source)
from prelude.Data.Massiv.Core import Dim  #13 (line in Coconut source)
from prelude.Data.Massiv.Core import DL  #13 (line in Coconut source)
from prelude.Data.Massiv.Core import fromDims  #13 (line in Coconut source)
from prelude.Data.Massiv.Core import indices  #13 (line in Coconut source)
from prelude.Data.Massiv.Core import insertSz_  #13 (line in Coconut source)
from prelude.Data.Massiv.Core import IndexOutOfBoundsException  #13 (line in Coconut source)
from prelude.Data.Massiv.Core import isSafeIndex  #13 (line in Coconut source)
from prelude.Data.Massiv.Core import liftIndex2  #13 (line in Coconut source)
from prelude.Data.Massiv.Core import liftSz  #13 (line in Coconut source)
from prelude.Data.Massiv.Core import liftSz2  #13 (line in Coconut source)
from prelude.Data.Massiv.Core import Matrix  #13 (line in Coconut source)
from prelude.Data.Massiv.Core import modifyDim_  #13 (line in Coconut source)
from prelude.Data.Massiv.Core import pulled  #13 (line in Coconut source)
from prelude.Data.Massiv.Core import pullOutDim_  #13 (line in Coconut source)
from prelude.Data.Massiv.Core import pullOutSz_  #13 (line in Coconut source)
from prelude.Data.Massiv.Core import relabeled  #13 (line in Coconut source)
from prelude.Data.Massiv.Core import setDim_  #13 (line in Coconut source)
from prelude.Data.Massiv.Core import SizeElementsMismatchException  #13 (line in Coconut source)
from prelude.Data.Massiv.Core import SizeMismatchException  #13 (line in Coconut source)
from prelude.Data.Massiv.Core import SizeSubregionException  #13 (line in Coconut source)
from prelude.Data.Massiv.Core import SomeSize  #13 (line in Coconut source)
from prelude.Data.Massiv.Core import Stride  #13 (line in Coconut source)
from prelude.Data.Massiv.Core import strides  #13 (line in Coconut source)
from prelude.Data.Massiv.Core import strideSize  #13 (line in Coconut source)
from prelude.Data.Massiv.Core import Sz  #13 (line in Coconut source)
from prelude.Data.Massiv.Core import throwing  #13 (line in Coconut source)
from prelude.Data.Massiv.Core import toDims  #13 (line in Coconut source)
from prelude.Data.Massiv.Core import toSz  #13 (line in Coconut source)
from prelude.Data.Massiv.Core import Vector  #13 (line in Coconut source)
from prelude.Data.Massiv.Core import zeroIndex  #13 (line in Coconut source)


_coconut_typevar_E_0 = _coconut.typing.TypeVar("_coconut_typevar_E_0", infer_variance=True)  #48 (line in Coconut source)

@_coconut_tco  #51 (line in Coconut source)
def transpose(arr: Matrix[_coconut_typevar_E_0]) -> Matrix[_coconut_typevar_E_0]:  #48 (line in Coconut source)
    """
    transpose :: Source r e => Matrix r e -> Matrix D e
    """  #51 (line in Coconut source)
    return _coconut_tail_call_of(transposeInner)(arr)  #52 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(transpose)  #48 (line in Coconut source)


_coconut_typevar_E_1 = _coconut.typing.TypeVar("_coconut_typevar_E_1", infer_variance=True)  #55 (line in Coconut source)

@_coconut_tco  #59 (line in Coconut source)
def transposeInner(arr: Array[T.Any, _coconut_typevar_E_1]) -> Array[T.Any, _coconut_typevar_E_1]:  #55 (line in Coconut source)
    """
    transposeInner :: (Index ix, Source r e) => Array r ix e -> Array D ix e
    -- swaps the two outer dimensions
    """  #59 (line in Coconut source)
    return _coconut_tail_call_of(_transposed)(arr, lambda dims: (dims[1], dims[0], *dims[2:]))  #60 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(transposeInner)  #55 (line in Coconut source)


_coconut_typevar_E_2 = _coconut.typing.TypeVar("_coconut_typevar_E_2", infer_variance=True)  #63 (line in Coconut source)

@_coconut_tco  #67 (line in Coconut source)
def transposeOuter(arr: Array[T.Any, _coconut_typevar_E_2]) -> Array[T.Any, _coconut_typevar_E_2]:  #63 (line in Coconut source)
    """
    transposeOuter :: (Index ix, Source r e) => Array r ix e -> Array D ix e
    -- swaps the two inner dimensions
    """  #67 (line in Coconut source)
    return _coconut_tail_call_of(_transposed)(arr, lambda dims: (*dims[:-2], dims[-1], dims[-2]))  #68 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(transposeOuter)  #63 (line in Coconut source)


@_coconut_tco  #71 (line in Coconut source)
def _transposed(arr: Array[T.Any, T.Any], swap: _coconut.typing.Callable[[T.Any], T.Any]) -> Array[T.Any, T.Any]:  #71 (line in Coconut source)
    return _coconut_tail_call_of(pulled)(arr.comp, swap(tuple(arr.size)), lambda ix: arr.at(swap(ix)))  #72 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_transposed)  #71 (line in Coconut source)


_coconut_typevar_Ix_0 = _coconut.typing.TypeVar("_coconut_typevar_Ix_0", infer_variance=True)  #75 (line in Coconut source)
_coconut_typevar_E_3 = _coconut.typing.TypeVar("_coconut_typevar_E_3", infer_variance=True)  #75 (line in Coconut source)

@_coconut_tco  #79 (line in Coconut source)
def reverse_(dim: Dim, arr: Array[_coconut_typevar_Ix_0, _coconut_typevar_E_3]) -> Array[_coconut_typevar_Ix_0, _coconut_typevar_E_3]:  #75 (line in Coconut source)
    """
    reverse' :: (Index ix, Source r e) => Dim -> Array r ix e -> Array D ix e
    -- the other way round along a dimension
    """  #79 (line in Coconut source)
    _coconut_where_n_0: int = pullOutSz_(arr.size, dim)[0].totalElem  #81 (line in Coconut source)


    return _coconut_tail_call_of(pulled)(arr.comp, arr.size, lambda ix: arr.at(modifyDim_(ix, dim, (_coconut_left_section(_coconut_minus, _coconut_where_n_0 - 1)))[1]))  #80 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(reverse_)  #75 (line in Coconut source)


reverse = reverse_  #84 (line in Coconut source)
reverseM = throwing(reverse_)  #85 (line in Coconut source)


_coconut_typevar_E_4 = _coconut.typing.TypeVar("_coconut_typevar_E_4", infer_variance=True)  #88 (line in Coconut source)

@_coconut_tco  #96 (line in Coconut source)
def backpermute_(  #88 (line in Coconut source)
    sz: SomeSize,  #89 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any], T.Any],  #90 (line in Coconut source)
    arr: Array[T.Any, _coconut_typevar_E_4]  #91 (line in Coconut source)
    ) -> Array[T.Any, _coconut_typevar_E_4]:  #92 (line in Coconut source)
    """
    backpermute' :: (Source r e, Index ix, Index ix') => Sz ix' -> (ix' -> ix) -> Array r ix e -> Array D ix' e
    -- an array of another size, for which a function says where each element was before
    """  #96 (line in Coconut source)
    return _coconut_tail_call_of(pulled)(arr.comp, sz, lambda ix: arr[func(ix)])  #97 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(backpermute_)  #88 (line in Coconut source)


@_coconut_tco  #100 (line in Coconut source)
def _backpermuted(sz: SomeSize, func: _coconut.typing.Callable[[T.Any], T.Any], arr: Array[T.Any, T.Any]) -> T.Any:  #100 (line in Coconut source)
    wrong = [func(ix) for ix in indices(sz) if not isSafeIndex(arr.size, func(ix))]  #101 (line in Coconut source)
    if wrong:  #102 (line in Coconut source)
        raise IndexOutOfBoundsException(arr.size, wrong[0])  #103 (line in Coconut source)
    return _coconut_tail_call_of(backpermute_)(sz, func, arr)  #104 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_backpermuted)  #100 (line in Coconut source)


backpermuteM = throwing(_backpermuted)  #107 (line in Coconut source)


_coconut_typevar_E_5 = _coconut.typing.TypeVar("_coconut_typevar_E_5", infer_variance=True)  #110 (line in Coconut source)

@_coconut_tco  #114 (line in Coconut source)
def resize_(sz: SomeSize, arr: Array[T.Any, _coconut_typevar_E_5]) -> Array[T.Any, _coconut_typevar_E_5]:  #110 (line in Coconut source)
    """
    resize' :: (Index ix', Index ix, Size r) => Sz ix' -> Array r ix e -> Array r ix' e
    -- the same elements in the same order
    """  #114 (line in Coconut source)
    new = toSz(sz)  #115 (line in Coconut source)
    if new.totalElem != arr.size.totalElem:  #116 (line in Coconut source)
        raise SizeElementsMismatchException(arr.size, new)  #117 (line in Coconut source)
    return _coconut_tail_call_of(resized)(new, arr)  #118 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(resize_)  #110 (line in Coconut source)


resizeM = throwing(resize_)  #121 (line in Coconut source)


_coconut_typevar_E_6 = _coconut.typing.TypeVar("_coconut_typevar_E_6", infer_variance=True)  #124 (line in Coconut source)

@_coconut_tco  #127 (line in Coconut source)
def flatten(arr: Array[T.Any, _coconut_typevar_E_6]) -> Vector[_coconut_typevar_E_6]:  #124 (line in Coconut source)
    """
    flatten :: (Index ix, Size r) => Array r ix e -> Vector r e
    """  #127 (line in Coconut source)
    return _coconut_tail_call_of(resized)(Sz(len(arr)), arr)  #128 (line in Coconut source)


# Parts:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(flatten)  #124 (line in Coconut source)


_coconut_typevar_Ix_1 = _coconut.typing.TypeVar("_coconut_typevar_Ix_1", infer_variance=True)  #134 (line in Coconut source)
_coconut_typevar_E_7 = _coconut.typing.TypeVar("_coconut_typevar_E_7", infer_variance=True)  #134 (line in Coconut source)

@_coconut_tco  #138 (line in Coconut source)
def extract_(start: _coconut_typevar_Ix_1, sz: SomeSize, arr: Array[_coconut_typevar_Ix_1, _coconut_typevar_E_7]) -> Array[_coconut_typevar_Ix_1, _coconut_typevar_E_7]:  #134 (line in Coconut source)
    """
    extract' :: (Index ix, Source r e) => ix -> Sz ix -> Array r ix e -> Array D ix e
    -- a part of this size
    """  #138 (line in Coconut source)
    new = toSz(sz)  #139 (line in Coconut source)
    last = liftIndex2((_coconut.operator.add), start, new.unSz)  #140 (line in Coconut source)
    if not (  #141 (line in Coconut source)
        new.dimensions == arr.size.dimensions == len(toDims(start))  #142 (line in Coconut source)
        and all(  #143 (line in Coconut source)
            (0 <= i <= k <= n  #144 (line in Coconut source)
            for i, k, n in zip(toDims(start), toDims(last), tuple(arr.size))))):  #145 (line in Coconut source)
        raise SizeSubregionException(arr.size, start, new)  #148 (line in Coconut source)
    return _coconut_tail_call_of(pulled)(arr.comp, new, lambda ix: arr.at(liftIndex2((_coconut.operator.add), start, ix)))  #149 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(extract_)  #134 (line in Coconut source)


_coconut_typevar_Ix_2 = _coconut.typing.TypeVar("_coconut_typevar_Ix_2", infer_variance=True)  #152 (line in Coconut source)
_coconut_typevar_E_8 = _coconut.typing.TypeVar("_coconut_typevar_E_8", infer_variance=True)  #152 (line in Coconut source)

@_coconut_tco  #156 (line in Coconut source)
def extractFromTo_(start: _coconut_typevar_Ix_2, stop: _coconut_typevar_Ix_2, arr: Array[_coconut_typevar_Ix_2, _coconut_typevar_E_8]) -> Array[_coconut_typevar_Ix_2, _coconut_typevar_E_8]:  #152 (line in Coconut source)
    """
    extractFromTo' :: (Index ix, Source r e) => ix -> ix -> Array r ix e -> Array D ix e
    -- the part from an index up to another one, which isn't in it
    """  #156 (line in Coconut source)
    return _coconut_tail_call_of(extract_)(start, Sz(*toDims(liftIndex2((_coconut_minus), stop, start))), arr)  #157 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(extractFromTo_)  #152 (line in Coconut source)


extractM = throwing(extract_)  #160 (line in Coconut source)
extractFromToM = throwing(extractFromTo_)  #161 (line in Coconut source)


_coconut_typevar_Ix_3 = _coconut.typing.TypeVar("_coconut_typevar_Ix_3", infer_variance=True)  #164 (line in Coconut source)
_coconut_typevar_E_9 = _coconut.typing.TypeVar("_coconut_typevar_E_9", infer_variance=True)  #164 (line in Coconut source)

@_coconut_tco  #173 (line in Coconut source)
def deleteRegion_(  #164 (line in Coconut source)
    dim: Dim,  #165 (line in Coconut source)
    start: int,  #166 (line in Coconut source)
    n: int,  #167 (line in Coconut source)
    arr: Array[_coconut_typevar_Ix_3, _coconut_typevar_E_9]  #168 (line in Coconut source)
    ) -> Array[_coconut_typevar_Ix_3, _coconut_typevar_E_9]:  #169 (line in Coconut source)
    """
    deleteRegionM :: (MonadThrow m, Index ix, Source r e) => Dim -> Ix1 -> Sz Ix1 -> Array r ix e -> m (Array DL ix e)
    -- without n rows, columns, or whatever there is along a dimension
    """  #173 (line in Coconut source)
    _coconut_where_before_0, _coconut_where___0, _coconut_where_after_0 = splitExtract_(dim, start, n, arr)  #175 (line in Coconut source)


    return _coconut_tail_call_of(append_)(dim, _coconut_where_before_0, _coconut_where_after_0)  #174 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(deleteRegion_)  #164 (line in Coconut source)


_coconut_typevar_Ix_4 = _coconut.typing.TypeVar("_coconut_typevar_Ix_4", infer_variance=True)  #178 (line in Coconut source)
_coconut_typevar_E_10 = _coconut.typing.TypeVar("_coconut_typevar_E_10", infer_variance=True)  #178 (line in Coconut source)

@_coconut_tco  #181 (line in Coconut source)
def deleteRows_(start: int, n: int, arr: Array[_coconut_typevar_Ix_4, _coconut_typevar_E_10]) -> Array[_coconut_typevar_Ix_4, _coconut_typevar_E_10]:  #178 (line in Coconut source)
    """
    deleteRowsM :: (MonadThrow m, Index ix, Source r e) => Ix1 -> Sz Ix1 -> Array r ix e -> m (Array DL ix e)
    """  #181 (line in Coconut source)
    return _coconut_tail_call_of(deleteRegion_)(2, start, n, arr)  #182 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(deleteRows_)  #178 (line in Coconut source)


_coconut_typevar_Ix_5 = _coconut.typing.TypeVar("_coconut_typevar_Ix_5", infer_variance=True)  #185 (line in Coconut source)
_coconut_typevar_E_11 = _coconut.typing.TypeVar("_coconut_typevar_E_11", infer_variance=True)  #185 (line in Coconut source)

@_coconut_tco  #188 (line in Coconut source)
def deleteColumns_(start: int, n: int, arr: Array[_coconut_typevar_Ix_5, _coconut_typevar_E_11]) -> Array[_coconut_typevar_Ix_5, _coconut_typevar_E_11]:  #185 (line in Coconut source)
    """
    deleteColumnsM :: (MonadThrow m, Index ix, Source r e) => Ix1 -> Sz Ix1 -> Array r ix e -> m (Array DL ix e)
    """  #188 (line in Coconut source)
    return _coconut_tail_call_of(deleteRegion_)(1, start, n, arr)  #189 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(deleteColumns_)  #185 (line in Coconut source)


deleteRegionM = throwing(deleteRegion_)  #192 (line in Coconut source)
deleteRowsM = throwing(deleteRows_)  #193 (line in Coconut source)
deleteColumnsM = throwing(deleteColumns_)  #194 (line in Coconut source)


_coconut_typevar_Ix_6 = _coconut.typing.TypeVar("_coconut_typevar_Ix_6", infer_variance=True)  #197 (line in Coconut source)
_coconut_typevar_E_12 = _coconut.typing.TypeVar("_coconut_typevar_E_12", infer_variance=True)  #197 (line in Coconut source)

def splitAt_(  #197 (line in Coconut source)
    dim: Dim,  #198 (line in Coconut source)
    i: int,  #199 (line in Coconut source)
    arr: Array[_coconut_typevar_Ix_6, _coconut_typevar_E_12]) -> (  #200 (line in Coconut source)
    _coconut.typing.Tuple[Array[_coconut_typevar_Ix_6, _coconut_typevar_E_12], Array[_coconut_typevar_Ix_6, _coconut_typevar_E_12]]):  #201 (line in Coconut source)
    """
    splitAt' :: (Index ix, Source r e) => Dim -> Int -> Array r ix e -> (Array D ix e, Array D ix e)
    """  #204 (line in Coconut source)
    _coconut_where_sz_0, _coconut_where_zero_0 = arr.size.unSz, zeroIndex(arr.size.dimensions)  #209 (line in Coconut source)


    return (  #205 (line in Coconut source)
        extractFromTo_(_coconut_where_zero_0, setDim_(_coconut_where_sz_0, dim, i), arr),  #206 (line in Coconut source)
        extractFromTo_(setDim_(_coconut_where_zero_0, dim, i), _coconut_where_sz_0, arr))  #207 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(splitAt_)  #197 (line in Coconut source)


_coconut_typevar_Ix_7 = _coconut.typing.TypeVar("_coconut_typevar_Ix_7", infer_variance=True)  #212 (line in Coconut source)
_coconut_typevar_E_13 = _coconut.typing.TypeVar("_coconut_typevar_E_13", infer_variance=True)  #212 (line in Coconut source)

def splitExtract_(  #212 (line in Coconut source)
    dim: Dim,  #213 (line in Coconut source)
    start: int,  #214 (line in Coconut source)
    n: int,  #215 (line in Coconut source)
    arr: Array[_coconut_typevar_Ix_7, _coconut_typevar_E_13]) -> (  #216 (line in Coconut source)
    _coconut.typing.Tuple[Array[_coconut_typevar_Ix_7, _coconut_typevar_E_13], Array[_coconut_typevar_Ix_7, _coconut_typevar_E_13], Array[_coconut_typevar_Ix_7, _coconut_typevar_E_13]]):  #217 (line in Coconut source)
    """
    splitExtractM :: (MonadThrow m, Index ix, Source r e) => Dim -> Ix1 -> Sz Ix1 -> Array r ix e -> m (Array D ix e, Array D ix e, Array D ix e)
    -- what's before a part, the part, and what's after it
    """  #221 (line in Coconut source)
    _coconut_where_sz_1, _coconut_where_zero_1 = arr.size.unSz, zeroIndex(arr.size.dimensions)  #227 (line in Coconut source)
    _coconut_where_before_1 = extract_(_coconut_where_zero_1, toSz(setDim_(_coconut_where_sz_1, dim, start)), arr)  #228 (line in Coconut source)
    _coconut_where_after_1 = extractFromTo_(setDim_(_coconut_where_zero_1, dim, start + n), _coconut_where_sz_1, arr)  #229 (line in Coconut source)


    return (  #222 (line in Coconut source)
        _coconut_where_before_1,  #223 (line in Coconut source)
        extract_(setDim_(_coconut_where_zero_1, dim, start), toSz(setDim_(_coconut_where_sz_1, dim, n)), arr), _coconut_where_after_1)  #224 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(splitExtract_)  #212 (line in Coconut source)


splitAtM = throwing(splitAt_)  #232 (line in Coconut source)
splitExtractM = throwing(splitExtract_)  #233 (line in Coconut source)


# Joining:


_coconut_typevar_Ix_8 = _coconut.typing.TypeVar("_coconut_typevar_Ix_8", infer_variance=True)  #239 (line in Coconut source)
_coconut_typevar_E_14 = _coconut.typing.TypeVar("_coconut_typevar_E_14", infer_variance=True)  #239 (line in Coconut source)

@_coconut_tco  #243 (line in Coconut source)
def concat_(dim: Dim, arrs: _coconut.typing.Iterable[Array[_coconut_typevar_Ix_8, _coconut_typevar_E_14]]) -> Array[_coconut_typevar_Ix_8, _coconut_typevar_E_14]:  #239 (line in Coconut source)
    """
    concat' :: (Foldable f, Index ix, Source r e) => Dim -> f (Array r ix e) -> Array DL ix e
    -- joins arrays along a dimension; the others have to be the same for all of them
    """  #243 (line in Coconut source)
    _coconut_where_parts_0 = list(arrs)  #245 (line in Coconut source)


    if not _coconut_where_parts_0:  #244 (line in Coconut source)
        return _coconut_tail_call_of(empty)()  #244 (line in Coconut source)
    return _coconut_tail_call_of(_joined)(dim, _coconut_where_parts_0)  #244 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(concat_)  #239 (line in Coconut source)


@_coconut_tco  #248 (line in Coconut source)
def _joined(dim: Dim, arrs: T.List[Array[T.Any, T.Any]]) -> Array[T.Any, T.Any]:  #248 (line in Coconut source)
    sizes = [pullOutSz_(arr.size, dim) for arr in arrs]  #249 (line in Coconut source)
    wrong = [arr for arr, (_, rest) in zip(arrs, sizes) if rest != sizes[0][1]]  #250 (line in Coconut source)
    if wrong:  #251 (line in Coconut source)
        raise SizeMismatchException(arrs[0].size, wrong[0].size)  #252 (line in Coconut source)
    # Which array, and where in it, what there is at a place along the dimension comes from:
    places = [(arr, i) for arr, (n, _) in zip(arrs, sizes) for i in range(n.totalElem)]  #254 (line in Coconut source)

    @_coconut_tco  #256 (line in Coconut source)
    def at(ix: T.Any) -> T.Any:  #256 (line in Coconut source)
        _coconut_where_arr_0, _coconut_where_i_0 = places[pullOutDim_(ix, dim)[0]]  #258 (line in Coconut source)

        return _coconut_tail_call_of(_coconut_where_arr_0.at)(setDim_(ix, dim, _coconut_where_i_0))  #257 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(at, None, lambda: {"T": lambda: T})  #256 (line in Coconut source)


    return _coconut_tail_call_of(relabeled)(DL, pulled(  #260 (line in Coconut source)
        reduce(mappend, [arr.comp for arr in arrs]),  #261 (line in Coconut source)
        insertSz_(sizes[0][1], dim, len(places)),  #262 (line in Coconut source)
        at,  #263 (line in Coconut source)
        (lambda: _chain.from_iterable((arr.elements() for arr in arrs))) if dim == arrs[  #264 (line in Coconut source)
            0  #265 (line in Coconut source)
        ].size.dimensions else None))  #266 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_joined)  #248 (line in Coconut source)


_coconut_typevar_Ix_9 = _coconut.typing.TypeVar("_coconut_typevar_Ix_9", infer_variance=True)  #270 (line in Coconut source)
_coconut_typevar_E_15 = _coconut.typing.TypeVar("_coconut_typevar_E_15", infer_variance=True)  #270 (line in Coconut source)

@_coconut_tco  #273 (line in Coconut source)
def append_(dim: Dim, a: Array[_coconut_typevar_Ix_9, _coconut_typevar_E_15], b: Array[_coconut_typevar_Ix_9, _coconut_typevar_E_15]) -> Array[_coconut_typevar_Ix_9, _coconut_typevar_E_15]:  #270 (line in Coconut source)
    """
    append' :: (Index ix, Source r1 e, Source r2 e) => Dim -> Array r1 ix e -> Array r2 ix e -> Array DL ix e
    """  #273 (line in Coconut source)
    return _coconut_tail_call_of(concat_)(dim, [a, b])  #274 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(append_)  #270 (line in Coconut source)


_coconut_typevar_Ix_10 = _coconut.typing.TypeVar("_coconut_typevar_Ix_10", infer_variance=True)  #277 (line in Coconut source)
_coconut_typevar_E_16 = _coconut.typing.TypeVar("_coconut_typevar_E_16", infer_variance=True)  #277 (line in Coconut source)

@_coconut_tco  #280 (line in Coconut source)
def appendOuter_(a: Array[_coconut_typevar_Ix_10, _coconut_typevar_E_16], b: Array[_coconut_typevar_Ix_10, _coconut_typevar_E_16]) -> Array[_coconut_typevar_Ix_10, _coconut_typevar_E_16]:  #277 (line in Coconut source)
    """
    appendOuterM :: (Index ix, MonadThrow m, Size r, Load r ix e) => Array r ix e -> Array r ix e -> m (Array DL ix e)
    """  #280 (line in Coconut source)
    return _coconut_tail_call_of(concat_)(a.size.dimensions, [a, b])  #281 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(appendOuter_)  #277 (line in Coconut source)


_coconut_typevar_Ix_11 = _coconut.typing.TypeVar("_coconut_typevar_Ix_11", infer_variance=True)  #284 (line in Coconut source)
_coconut_typevar_E_17 = _coconut.typing.TypeVar("_coconut_typevar_E_17", infer_variance=True)  #284 (line in Coconut source)

@_coconut_tco  #287 (line in Coconut source)
def concatOuter_(arrs: _coconut.typing.Sequence[Array[_coconut_typevar_Ix_11, _coconut_typevar_E_17]]) -> Array[_coconut_typevar_Ix_11, _coconut_typevar_E_17]:  #284 (line in Coconut source)
    """
    concatOuterM :: (Index ix, MonadThrow m, Size r, Load r ix e) => [Array r ix e] -> m (Array DL ix e)
    """  #287 (line in Coconut source)
    return _coconut_tail_call_of(concat_)(arrs[0].size.dimensions if arrs else 1, arrs)  #288 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(concatOuter_)  #284 (line in Coconut source)


concatM = throwing(concat_)  #291 (line in Coconut source)
appendM = throwing(append_)  #292 (line in Coconut source)
appendOuterM = throwing(appendOuter_)  #293 (line in Coconut source)
concatOuterM = throwing(concatOuter_)  #294 (line in Coconut source)


_coconut_typevar_E_18 = _coconut.typing.TypeVar("_coconut_typevar_E_18", infer_variance=True)  #297 (line in Coconut source)

@_coconut_tco  #301 (line in Coconut source)
def stackSlices_(dim: Dim, arrs: _coconut.typing.Iterable[Array[T.Any, _coconut_typevar_E_18]]) -> Array[T.Any, _coconut_typevar_E_18]:  #297 (line in Coconut source)
    """
    stackSlicesM :: (Foldable f, MonadThrow m, Index ix, Source r e) => Dim -> f (Array r (Lower ix) e) -> m (Array DL ix e)
    -- an array that has each of these as a slice along a dimension
    """  #301 (line in Coconut source)
    _coconut_where_parts_1 = list(arrs)  #305 (line in Coconut source)


    if not _coconut_where_parts_1:  #302 (line in Coconut source)
        return _coconut_tail_call_of(empty)()  #302 (line in Coconut source)
    return _coconut_tail_call_of(_joined)(  #302 (line in Coconut source)
        dim, [resized(insertSz_(arr.size, dim, 1), arr) for arr in _coconut_where_parts_1])  #303 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(stackSlices_)  #297 (line in Coconut source)


_coconut_typevar_E_19 = _coconut.typing.TypeVar("_coconut_typevar_E_19", infer_variance=True)  #308 (line in Coconut source)

@_coconut_tco  #312 (line in Coconut source)
def stackOuterSlices_(arrs: _coconut.typing.Iterable[Array[T.Any, _coconut_typevar_E_19]]) -> Array[T.Any, _coconut_typevar_E_19]:  #308 (line in Coconut source)
    """
    stackOuterSlicesM :: (Foldable f, MonadThrow m, Index ix, Source r e) => f (Array r (Lower ix) e) -> m (Array DL ix e)
    -- a matrix from its rows
    """  #312 (line in Coconut source)
    _coconut_where_parts_2 = list(arrs)  #314 (line in Coconut source)


    if not _coconut_where_parts_2:  #313 (line in Coconut source)
        return _coconut_tail_call_of(empty)()  #313 (line in Coconut source)
    return _coconut_tail_call_of(stackSlices_)(_coconut_where_parts_2[0].size.dimensions + 1, _coconut_where_parts_2)  #313 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(stackOuterSlices_)  #308 (line in Coconut source)


_coconut_typevar_E_20 = _coconut.typing.TypeVar("_coconut_typevar_E_20", infer_variance=True)  #317 (line in Coconut source)

@_coconut_tco  #321 (line in Coconut source)
def stackInnerSlices_(arrs: _coconut.typing.Iterable[Array[T.Any, _coconut_typevar_E_20]]) -> Array[T.Any, _coconut_typevar_E_20]:  #317 (line in Coconut source)
    """
    stackInnerSlicesM :: (Foldable f, MonadThrow m, Index ix, Source r e) => f (Array r (Lower ix) e) -> m (Array DL ix e)
    -- a matrix from its columns
    """  #321 (line in Coconut source)
    return _coconut_tail_call_of(stackSlices_)(1, arrs)  #322 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(stackInnerSlices_)  #317 (line in Coconut source)


stackSlicesM = throwing(stackSlices_)  #325 (line in Coconut source)
stackOuterSlicesM = throwing(stackOuterSlices_)  #326 (line in Coconut source)
stackInnerSlicesM = throwing(stackInnerSlices_)  #327 (line in Coconut source)


_coconut_typevar_E_21 = _coconut.typing.TypeVar("_coconut_typevar_E_21", infer_variance=True)  #330 (line in Coconut source)

@_coconut_tco  #338 (line in Coconut source)
def replaceSlice_(  #330 (line in Coconut source)
    dim: Dim,  #331 (line in Coconut source)
    i: int,  #332 (line in Coconut source)
    new: Array[T.Any, _coconut_typevar_E_21],  #333 (line in Coconut source)
    arr: Array[T.Any, _coconut_typevar_E_21]  #334 (line in Coconut source)
    ) -> Array[T.Any, _coconut_typevar_E_21]:  #335 (line in Coconut source)
    """
    replaceSlice :: (MonadThrow m, Source r e, Source r' e, Index ix) => Dim -> Ix1 -> Array r' (Lower ix) e -> Array r ix e -> m (Array DL ix e)
    """  #338 (line in Coconut source)
    _coconut_where_before_2, _coconut_where_old_0, _coconut_where_after_2 = splitExtract_(dim, i, 1, arr)  #340 (line in Coconut source)


    return _coconut_tail_call_of(concat_)(dim, [_coconut_where_before_2, resize_(_coconut_where_old_0.size, new), _coconut_where_after_2])  #339 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(replaceSlice_)  #330 (line in Coconut source)


_coconut_typevar_E_22 = _coconut.typing.TypeVar("_coconut_typevar_E_22", infer_variance=True)  #343 (line in Coconut source)

@_coconut_tco  #350 (line in Coconut source)
def replaceOuterSlice_(  #343 (line in Coconut source)
    i: int,  #344 (line in Coconut source)
    new: Array[T.Any, _coconut_typevar_E_22],  #345 (line in Coconut source)
    arr: Array[T.Any, _coconut_typevar_E_22]  #346 (line in Coconut source)
    ) -> Array[T.Any, _coconut_typevar_E_22]:  #347 (line in Coconut source)
    """
    replaceOuterSlice :: (MonadThrow m, Index ix, Source r e) => Ix1 -> Array r (Lower ix) e -> Array r ix e -> m (Array DL ix e)
    """  #350 (line in Coconut source)
    return _coconut_tail_call_of(replaceSlice_)(arr.size.dimensions, i, new, arr)  #351 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(replaceOuterSlice_)  #343 (line in Coconut source)


replaceSlice = throwing(replaceSlice_)  #354 (line in Coconut source)
replaceOuterSlice = throwing(replaceOuterSlice_)  #355 (line in Coconut source)


# Other sizes:


_coconut_typevar_Ix_12 = _coconut.typing.TypeVar("_coconut_typevar_Ix_12", infer_variance=True)  #361 (line in Coconut source)
_coconut_typevar_E_23 = _coconut.typing.TypeVar("_coconut_typevar_E_23", infer_variance=True)  #361 (line in Coconut source)

@_coconut_tco  #365 (line in Coconut source)
def downsample(stride: Stride, arr: Array[_coconut_typevar_Ix_12, _coconut_typevar_E_23]) -> Array[_coconut_typevar_Ix_12, _coconut_typevar_E_23]:  #361 (line in Coconut source)
    """
    downsample :: (Source r e, Load r ix e) => Stride ix -> Array r ix e -> Array DL ix e
    -- only one in so many elements along each dimension
    """  #365 (line in Coconut source)
    _coconut_where_steps_0 = strides(stride, arr.size.dimensions)  #371 (line in Coconut source)


    return _coconut_tail_call_of(relabeled)(DL, pulled(  #366 (line in Coconut source)
        arr.comp,  #367 (line in Coconut source)
        strideSize(stride, arr.size),  #368 (line in Coconut source)
        lambda ix: arr.at(liftIndex2((_coconut.operator.mul), ix, fromDims(_coconut_where_steps_0)))))  #369 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(downsample)  #361 (line in Coconut source)


_coconut_typevar_Ix_13 = _coconut.typing.TypeVar("_coconut_typevar_Ix_13", infer_variance=True)  #374 (line in Coconut source)
_coconut_typevar_E_24 = _coconut.typing.TypeVar("_coconut_typevar_E_24", infer_variance=True)  #374 (line in Coconut source)

@_coconut_tco  #378 (line in Coconut source)
def upsample(x: _coconut_typevar_E_24, stride: Stride, arr: Array[_coconut_typevar_Ix_13, _coconut_typevar_E_24]) -> Array[_coconut_typevar_Ix_13, _coconut_typevar_E_24]:  #374 (line in Coconut source)
    """
    upsample :: Load r ix e => e -> Stride ix -> Array r ix e -> Array DL ix e
    -- x around each element
    """  #378 (line in Coconut source)
    _coconut_where_steps_1 = strides(stride, arr.size.dimensions)  #380 (line in Coconut source)

    @_coconut_tco  #382 (line in Coconut source)
    def _coconut_where_at_0(ix: T.Any) -> T.Any:  #382 (line in Coconut source)
        if any((i % k for i, k in zip(toDims(ix), _coconut_where_steps_1))):  #383 (line in Coconut source)
            return x  #383 (line in Coconut source)
        return _coconut_tail_call_of(arr.at)(liftIndex2((_coconut.operator.floordiv), ix, fromDims(_coconut_where_steps_1)))  #384 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_at_0, None, lambda: {"T": lambda: T})  #382 (line in Coconut source)


    return _coconut_tail_call_of(relabeled)(DL, pulled(arr.comp, liftSz2((_coconut.operator.mul), arr.size, _coconut_where_steps_1), _coconut_where_at_0))  #379 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(upsample)  #374 (line in Coconut source)


_coconut_typevar_Ix_14 = _coconut.typing.TypeVar("_coconut_typevar_Ix_14", infer_variance=True)  #388 (line in Coconut source)
_coconut_typevar_E_25 = _coconut.typing.TypeVar("_coconut_typevar_E_25", infer_variance=True)  #388 (line in Coconut source)

@_coconut_tco  #392 (line in Coconut source)
def zoom(stride: Stride, arr: Array[_coconut_typevar_Ix_14, _coconut_typevar_E_25]) -> Array[_coconut_typevar_Ix_14, _coconut_typevar_E_25]:  #388 (line in Coconut source)
    """
    zoom :: (Index ix, Source r e) => Stride ix -> Array r ix e -> Array DL ix e
    -- each element several times
    """  #392 (line in Coconut source)
    _coconut_where_steps_2 = strides(stride, arr.size.dimensions)  #398 (line in Coconut source)


    return _coconut_tail_call_of(relabeled)(DL, pulled(  #393 (line in Coconut source)
        arr.comp,  #394 (line in Coconut source)
        liftSz2((_coconut.operator.mul), arr.size, _coconut_where_steps_2),  #395 (line in Coconut source)
        lambda ix: arr.at(liftIndex2((_coconut.operator.floordiv), ix, fromDims(_coconut_where_steps_2)))))  #396 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(zoom)  #388 (line in Coconut source)


_coconut_typevar_Ix_15 = _coconut.typing.TypeVar("_coconut_typevar_Ix_15", infer_variance=True)  #401 (line in Coconut source)
_coconut_typevar_E_26 = _coconut.typing.TypeVar("_coconut_typevar_E_26", infer_variance=True)  #401 (line in Coconut source)

@_coconut_tco  #405 (line in Coconut source)
def zoomWithGrid(x: _coconut_typevar_E_26, stride: Stride, arr: Array[_coconut_typevar_Ix_15, _coconut_typevar_E_26]) -> Array[_coconut_typevar_Ix_15, _coconut_typevar_E_26]:  #401 (line in Coconut source)
    """
    zoomWithGrid :: (Index ix, Source r e) => e -> Stride ix -> Array r ix e -> Array DL ix e
    -- each element several times, with lines of x between them
    """  #405 (line in Coconut source)
    _coconut_where_steps_3 = tuple((k + 1 for k in strides(stride, arr.size.dimensions)))  #409 (line in Coconut source)

    @_coconut_tco  #411 (line in Coconut source)
    def _coconut_where_at_1(ix: T.Any) -> T.Any:  #411 (line in Coconut source)
        if any((i % k == 0 for i, k in zip(toDims(ix), _coconut_where_steps_3))):  #412 (line in Coconut source)
            return x  #412 (line in Coconut source)
        return _coconut_tail_call_of(arr.at)(liftIndex2((_coconut.operator.floordiv), ix, fromDims(_coconut_where_steps_3)))  #413 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_at_1, None, lambda: {"T": lambda: T})  #411 (line in Coconut source)


    return _coconut_tail_call_of(relabeled)(  #406 (line in Coconut source)
        DL, pulled(arr.comp, liftSz((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), liftSz2((_coconut.operator.mul), arr.size, _coconut_where_steps_3)), _coconut_where_at_1))  #407 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(zoomWithGrid)  #401 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #417 (line in Coconut source)
_coconut_typevar_E_27 = _coconut.typing.TypeVar("_coconut_typevar_E_27", infer_variance=True)  #417 (line in Coconut source)

@_coconut_tco  #426 (line in Coconut source)
def transform_(  #417 (line in Coconut source)
    getSize: _coconut.typing.Callable[[Sz], (_coconut.typing.Tuple[SomeSize, T.Any])],  #418 (line in Coconut source)
    getElem: _coconut.typing.Callable[[T.Any, _coconut.typing.Callable[[T.Any], _coconut_typevar_A_0], T.Any], _coconut_typevar_E_27],  #419 (line in Coconut source)
    arr: Array[T.Any, _coconut_typevar_A_0]  #420 (line in Coconut source)
    ) -> Array[T.Any, _coconut_typevar_E_27]:  #421 (line in Coconut source)
    """
    transform' :: (Source r' e', Index ix', Index ix) => (Sz ix' -> (Sz ix, a)) -> (a -> (ix' -> e') -> ix -> e) -> Array r' ix' e' -> Array D ix e
    -- a new size (and something for the other function) from the old one, and a function that
    --  finds each element, with one that gets the array's
    """  #426 (line in Coconut source)
    _coconut_where_sz_2, _coconut_where_found_0 = getSize(arr.size)  #428 (line in Coconut source)


    return _coconut_tail_call_of(pulled)(arr.comp, _coconut_where_sz_2, _coconut_partial(getElem, _coconut_where_found_0, arr.__getitem__))  #427 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(transform_)  #417 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #431 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #431 (line in Coconut source)
_coconut_typevar_E_28 = _coconut.typing.TypeVar("_coconut_typevar_E_28", infer_variance=True)  #431 (line in Coconut source)

@_coconut_tco  #439 (line in Coconut source)
def transform2_(  #431 (line in Coconut source)
    getSize: _coconut.typing.Callable[[Sz, Sz], (_coconut.typing.Tuple[SomeSize, T.Any])],  #432 (line in Coconut source)
    getElem: _coconut.typing.Callable[[T.Any, _coconut.typing.Callable[[T.Any], _coconut_typevar_A_1], _coconut.typing.Callable[[T.Any], _coconut_typevar_B_0], T.Any], _coconut_typevar_E_28],  #433 (line in Coconut source)
    a: Array[T.Any, _coconut_typevar_A_1],  #434 (line in Coconut source)
    b: Array[T.Any, _coconut_typevar_B_0]  #435 (line in Coconut source)
    ) -> Array[T.Any, _coconut_typevar_E_28]:  #436 (line in Coconut source)
    """
    transform2' :: (Source r1 e1, Source r2 e2, Index ix, Index ix1, Index ix2) => (Sz ix1 -> Sz ix2 -> (Sz ix, a)) -> (a -> (ix1 -> e1) -> (ix2 -> e2) -> ix -> e) -> Array r1 ix1 e1 -> Array r2 ix2 e2 -> Array D ix e
    """  #439 (line in Coconut source)
    _coconut_where_sz_3, _coconut_where_found_1 = getSize(a.size, b.size)  #443 (line in Coconut source)


    return _coconut_tail_call_of(pulled)(  #440 (line in Coconut source)
        a.comp.__mappend__(b.comp), _coconut_where_sz_3, _coconut_partial(getElem, _coconut_where_found_1, a.__getitem__, b.__getitem__))  #441 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(transform2_)  #431 (line in Coconut source)


__all__ = [  #446 (line in Coconut source)
    "append_",  #447 (line in Coconut source)
    "appendM",  #448 (line in Coconut source)
    "appendOuter_",  #449 (line in Coconut source)
    "appendOuterM",  #450 (line in Coconut source)
    "backpermute_",  #451 (line in Coconut source)
    "backpermuteM",  #452 (line in Coconut source)
    "concat_",  #453 (line in Coconut source)
    "concatM",  #454 (line in Coconut source)
    "concatOuter_",  #455 (line in Coconut source)
    "concatOuterM",  #456 (line in Coconut source)
    "deleteColumns_",  #457 (line in Coconut source)
    "deleteColumnsM",  #458 (line in Coconut source)
    "deleteRegion_",  #459 (line in Coconut source)
    "deleteRegionM",  #460 (line in Coconut source)
    "deleteRows_",  #461 (line in Coconut source)
    "deleteRowsM",  #462 (line in Coconut source)
    "downsample",  #463 (line in Coconut source)
    "extract_",  #464 (line in Coconut source)
    "extractFromTo_",  #465 (line in Coconut source)
    "extractFromToM",  #466 (line in Coconut source)
    "extractM",  #467 (line in Coconut source)
    "flatten",  #468 (line in Coconut source)
    "replaceOuterSlice",  #469 (line in Coconut source)
    "replaceOuterSlice_",  #470 (line in Coconut source)
    "replaceSlice",  #471 (line in Coconut source)
    "replaceSlice_",  #472 (line in Coconut source)
    "resize_",  #473 (line in Coconut source)
    "resizeM",  #474 (line in Coconut source)
    "reverse",  #475 (line in Coconut source)
    "reverse_",  #476 (line in Coconut source)
    "reverseM",  #477 (line in Coconut source)
    "splitAt_",  #478 (line in Coconut source)
    "splitAtM",  #479 (line in Coconut source)
    "splitExtract_",  #480 (line in Coconut source)
    "splitExtractM",  #481 (line in Coconut source)
    "stackInnerSlices_",  #482 (line in Coconut source)
    "stackInnerSlicesM",  #483 (line in Coconut source)
    "stackOuterSlices_",  #484 (line in Coconut source)
    "stackOuterSlicesM",  #485 (line in Coconut source)
    "stackSlices_",  #486 (line in Coconut source)
    "stackSlicesM",  #487 (line in Coconut source)
    "transform2_",  #488 (line in Coconut source)
    "transform_",  #489 (line in Coconut source)
    "transpose",  #490 (line in Coconut source)
    "transposeInner",  #491 (line in Coconut source)
    "transposeOuter",  #492 (line in Coconut source)
    "upsample",  #493 (line in Coconut source)
    "zoom",  #494 (line in Coconut source)
    "zoomWithGrid"]  #495 (line in Coconut source)
