#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x5351feea

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../../../prelude-source/Data/Massiv/Array/Ops/Fold.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Massiv.Array.Ops.Fold: what there is of all elements together, or of each row or column.

The functions whose names start with i also get the index. Dimensions are counted from the
inner one, so foldlWithin(1, ...) folds each row of a matrix, and 2 each column.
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



import builtins as _builtins  #8 (line in Coconut source)
import math as _math  #9 (line in Coconut source)
if TYPE_CHECKING:  #10 (line in Coconut source)
    import typing as T  #10 (line in Coconut source)
else:  #10 (line in Coconut source)
    try:  #10 (line in Coconut source)
        T = _coconut.typing  #10 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #10 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #10 (line in Coconut source)

from prelude.base.classes import bind  #12 (line in Coconut source)
from prelude.base.classes import mappend  #12 (line in Coconut source)
from prelude.base.classes import mempty  #12 (line in Coconut source)
from prelude.base.classes import pure  #12 (line in Coconut source)
from prelude.base.classes import seqM  #12 (line in Coconut source)
from prelude.base.types import Ordering  #13 (line in Coconut source)
from prelude.base.types import EQ  #13 (line in Coconut source)
from prelude.base.types import GT  #13 (line in Coconut source)
from prelude.base.types import LT  #13 (line in Coconut source)
from prelude.Data.Massiv.Array.Ops.Map import imap  #14 (line in Coconut source)
from prelude.Data.Massiv.Array.Ops.Slice import innerSlices  #15 (line in Coconut source)
from prelude.Data.Massiv.Array.Ops.Slice import outerSlices  #15 (line in Coconut source)
from prelude.Data.Massiv.Core import Array  #16 (line in Coconut source)
from prelude.Data.Massiv.Core import Dim  #16 (line in Coconut source)
from prelude.Data.Massiv.Core import fromDims  #16 (line in Coconut source)
from prelude.Data.Massiv.Core import indices  #16 (line in Coconut source)
from prelude.Data.Massiv.Core import insertDim_  #16 (line in Coconut source)
from prelude.Data.Massiv.Core import numWorkers  #16 (line in Coconut source)
from prelude.Data.Massiv.Core import pulled  #16 (line in Coconut source)
from prelude.Data.Massiv.Core import pullOutSz_  #16 (line in Coconut source)
from prelude.Data.Massiv.Core import SizeEmptyException  #16 (line in Coconut source)
from prelude.Data.Massiv.Core import throwing  #16 (line in Coconut source)


@_coconut_tco  #30 (line in Coconut source)
def fold(arr: Array[T.Any, T.Any]) -> T.Any:  #30 (line in Coconut source)
    """
    fold :: (Monoid e, Index ix, Source r e) => Array r ix e -> e
    """  #33 (line in Coconut source)
    return _coconut_tail_call_of(foldMono)(ident, arr)  #34 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fold)  #30 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #37 (line in Coconut source)
_coconut_typevar_M_0 = _coconut.typing.TypeVar("_coconut_typevar_M_0", infer_variance=True)  #37 (line in Coconut source)

def foldMono(func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_M_0], arr: Array[T.Any, _coconut_typevar_A_0]) -> _coconut_typevar_M_0:  #37 (line in Coconut source)
    """
    foldMono :: (Index ix, Source r e, Monoid m) => (e -> m) -> Array r ix e -> m
    """  #40 (line in Coconut source)
    return reduce(mappend, map(func, arr.elements()), T.cast(T.Any, mempty))  #41 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldMono)  #37 (line in Coconut source)


_coconut_typevar_Ix_0 = _coconut.typing.TypeVar("_coconut_typevar_Ix_0", infer_variance=True)  #44 (line in Coconut source)
_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #44 (line in Coconut source)
_coconut_typevar_M_1 = _coconut.typing.TypeVar("_coconut_typevar_M_1", infer_variance=True)  #44 (line in Coconut source)

@_coconut_tco  #47 (line in Coconut source)
def ifoldMono(func: _coconut.typing.Callable[[_coconut_typevar_Ix_0, _coconut_typevar_A_1], _coconut_typevar_M_1], arr: Array[_coconut_typevar_Ix_0, _coconut_typevar_A_1]) -> _coconut_typevar_M_1:  #44 (line in Coconut source)
    """
    ifoldMono :: (Index ix, Source r e, Monoid m) => (ix -> e -> m) -> Array r ix e -> m
    """  #47 (line in Coconut source)
    return _coconut_tail_call_of(foldMono)(ident, imap(func, arr))  #48 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ifoldMono)  #44 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #51 (line in Coconut source)
_coconut_typevar_M_2 = _coconut.typing.TypeVar("_coconut_typevar_M_2", infer_variance=True)  #51 (line in Coconut source)

def foldSemi(func: _coconut.typing.Callable[[_coconut_typevar_A_2], _coconut_typevar_M_2], start: _coconut_typevar_M_2, arr: Array[T.Any, _coconut_typevar_A_2]) -> _coconut_typevar_M_2:  #51 (line in Coconut source)
    """
    foldSemi :: (Index ix, Source r e, Semigroup m) => (e -> m) -> m -> Array r ix e -> m
    """  #54 (line in Coconut source)
    return reduce(T.cast(T.Any, mappend), map(func, arr.elements()), start)  #55 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldSemi)  #51 (line in Coconut source)


_coconut_typevar_Ix_1 = _coconut.typing.TypeVar("_coconut_typevar_Ix_1", infer_variance=True)  #58 (line in Coconut source)
_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #58 (line in Coconut source)
_coconut_typevar_M_3 = _coconut.typing.TypeVar("_coconut_typevar_M_3", infer_variance=True)  #58 (line in Coconut source)

@_coconut_tco  #59 (line in Coconut source)
def ifoldSemi(func: _coconut.typing.Callable[[_coconut_typevar_Ix_1, _coconut_typevar_A_3], _coconut_typevar_M_3], start: _coconut_typevar_M_3, arr: Array[_coconut_typevar_Ix_1, _coconut_typevar_A_3]) -> _coconut_typevar_M_3:  #58 (line in Coconut source)
    return _coconut_tail_call_of(foldSemi)(ident, start, imap(func, arr))  #59 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ifoldSemi)  #58 (line in Coconut source)


_coconut_typevar_M_4 = _coconut.typing.TypeVar("_coconut_typevar_M_4", infer_variance=True)  #62 (line in Coconut source)

@_coconut_tco  #66 (line in Coconut source)
def foldOuterSlice(func: _coconut.typing.Callable[[Array[T.Any, T.Any]], _coconut_typevar_M_4], arr: Array[T.Any, T.Any]) -> _coconut_typevar_M_4:  #62 (line in Coconut source)
    """
    foldOuterSlice :: (Index ix, Source r e, Monoid m) => (Array r (Lower ix) e -> m) -> Array r ix e -> m
    -- of each row of a matrix
    """  #66 (line in Coconut source)
    return _coconut_tail_call_of(foldMono)(func, outerSlices(arr))  #67 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldOuterSlice)  #62 (line in Coconut source)


_coconut_typevar_M_5 = _coconut.typing.TypeVar("_coconut_typevar_M_5", infer_variance=True)  #70 (line in Coconut source)

@_coconut_tco  #74 (line in Coconut source)
def foldInnerSlice(func: _coconut.typing.Callable[[Array[T.Any, T.Any]], _coconut_typevar_M_5], arr: Array[T.Any, T.Any]) -> _coconut_typevar_M_5:  #70 (line in Coconut source)
    """
    foldInnerSlice :: (Source r e, Index ix, Monoid m) => (Array D (Lower ix) e -> m) -> Array r ix e -> m
    -- of each column of a matrix
    """  #74 (line in Coconut source)
    return _coconut_tail_call_of(foldMono)(func, innerSlices(arr))  #75 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldInnerSlice)  #70 (line in Coconut source)


_coconut_typevar_M_6 = _coconut.typing.TypeVar("_coconut_typevar_M_6", infer_variance=True)  #78 (line in Coconut source)

@_coconut_tco  #82 (line in Coconut source)
def ifoldOuterSlice(  #78 (line in Coconut source)
    func: _coconut.typing.Callable[[int, Array[T.Any, T.Any]], _coconut_typevar_M_6],  #79 (line in Coconut source)
    arr: Array[T.Any, T.Any]) -> _coconut_typevar_M_6:  #80 (line in Coconut source)
    return _coconut_tail_call_of(ifoldMono)(func, outerSlices(arr))  #82 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ifoldOuterSlice)  #78 (line in Coconut source)


_coconut_typevar_M_7 = _coconut.typing.TypeVar("_coconut_typevar_M_7", infer_variance=True)  #85 (line in Coconut source)

@_coconut_tco  #89 (line in Coconut source)
def ifoldInnerSlice(  #85 (line in Coconut source)
    func: _coconut.typing.Callable[[int, Array[T.Any, T.Any]], _coconut_typevar_M_7],  #86 (line in Coconut source)
    arr: Array[T.Any, T.Any]) -> _coconut_typevar_M_7:  #87 (line in Coconut source)
    return _coconut_tail_call_of(ifoldMono)(func, innerSlices(arr))  #89 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ifoldInnerSlice)  #85 (line in Coconut source)


@_coconut_tco  #92 (line in Coconut source)
def _nonempty(arr: Array[T.Any, T.Any]) -> _coconut.typing.Iterable[T.Any]:  #92 (line in Coconut source)
    if len(arr) == 0:  #93 (line in Coconut source)
        raise SizeEmptyException(arr.size)  #94 (line in Coconut source)
    return _coconut_tail_call_of(arr.elements)()  #95 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_nonempty)  #92 (line in Coconut source)


def minimum_(arr: Array[T.Any, T.Any]) -> T.Any:  #98 (line in Coconut source)
    """
    minimum' :: (Shape r ix, Source r e, Ord e) => Array r ix e -> e
    """  #101 (line in Coconut source)
    return min(_nonempty(arr))  #102 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(minimum_)  #98 (line in Coconut source)


def maximum_(arr: Array[T.Any, T.Any]) -> T.Any:  #105 (line in Coconut source)
    """
    maximum' :: (Shape r ix, Source r e, Ord e) => Array r ix e -> e
    """  #108 (line in Coconut source)
    return max(_nonempty(arr))  #109 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(maximum_)  #105 (line in Coconut source)


minimumM = throwing(minimum_)  #112 (line in Coconut source)
maximumM = throwing(maximum_)  #113 (line in Coconut source)


def sum(arr: Array[T.Any, T.Any]) -> T.Any:  #116 (line in Coconut source)
    """
    sum :: (Index ix, Source r e, Num e) => Array r ix e -> e
    """  #119 (line in Coconut source)
    return reduce((_coconut.operator.add), arr.elements(), 0)  #120 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sum)  #116 (line in Coconut source)


@_coconut_tco  #123 (line in Coconut source)
def product(arr: Array[T.Any, T.Any]) -> T.Any:  #123 (line in Coconut source)
    """
    product :: (Index ix, Source r e, Num e) => Array r ix e -> e
    """  #126 (line in Coconut source)
    return _coconut_tail_call_of(_math.prod)(arr.elements())  #127 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(product)  #123 (line in Coconut source)


@_coconut_tco  #130 (line in Coconut source)
def and_(arr: Array[T.Any, bool]) -> bool:  #130 (line in Coconut source)
    return _coconut_tail_call_of(_builtins.all)(arr.elements())  #130 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(and_)  #130 (line in Coconut source)


@_coconut_tco  #131 (line in Coconut source)
def or_(arr: Array[T.Any, bool]) -> bool:  #131 (line in Coconut source)
    return _coconut_tail_call_of(_builtins.any)(arr.elements())  #131 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(or_)  #131 (line in Coconut source)


_coconut_typevar_E_0 = _coconut.typing.TypeVar("_coconut_typevar_E_0", infer_variance=True)  #134 (line in Coconut source)

@_coconut_tco  #137 (line in Coconut source)
def all(pred: _coconut.typing.Callable[[_coconut_typevar_E_0], bool], arr: Array[T.Any, _coconut_typevar_E_0]) -> bool:  #134 (line in Coconut source)
    """
    all :: (Index ix, Source r e) => (e -> Bool) -> Array r ix e -> Bool
    """  #137 (line in Coconut source)
    return _coconut_tail_call_of(_builtins.all)(map(pred, arr.elements()))  #138 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(all)  #134 (line in Coconut source)


_coconut_typevar_E_1 = _coconut.typing.TypeVar("_coconut_typevar_E_1", infer_variance=True)  #141 (line in Coconut source)

@_coconut_tco  #144 (line in Coconut source)
def any(pred: _coconut.typing.Callable[[_coconut_typevar_E_1], bool], arr: Array[T.Any, _coconut_typevar_E_1]) -> bool:  #141 (line in Coconut source)
    """
    any :: (Index ix, Source r e) => (e -> Bool) -> Array r ix e -> Bool
    """  #144 (line in Coconut source)
    return _coconut_tail_call_of(_builtins.any)(map(pred, arr.elements()))  #145 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(any)  #141 (line in Coconut source)


_coconut_typevar_E_2 = _coconut.typing.TypeVar("_coconut_typevar_E_2", infer_variance=True)  #148 (line in Coconut source)

def elem(x: _coconut_typevar_E_2, arr: Array[T.Any, _coconut_typevar_E_2]) -> bool:  #148 (line in Coconut source)
    return x in arr.elements()  #148 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(elem)  #148 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #151 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #151 (line in Coconut source)

@_coconut_tco  #158 (line in Coconut source)
def eqArrays(  #151 (line in Coconut source)
    eq: _coconut.typing.Callable[[_coconut_typevar_A_4, _coconut_typevar_B_0], bool],  #152 (line in Coconut source)
    a: Array[T.Any, _coconut_typevar_A_4],  #153 (line in Coconut source)
    b: Array[T.Any, _coconut_typevar_B_0]  #154 (line in Coconut source)
    ) -> bool:  #155 (line in Coconut source)
    """
    eqArrays :: (Index ix, Source r1 e1, Source r2 e2) => (e1 -> e2 -> Bool) -> Array r1 ix e1 -> Array r2 ix e2 -> Bool
    """  #158 (line in Coconut source)
    if TYPE_CHECKING:  #159 (line in Coconut source)
        return a.size == b.size and _builtins.all(map(eq, a.elements(), b.elements()))  #159 (line in Coconut source)
    else:  #159 (line in Coconut source)
        _coconut_tail_operand_0 = a.size == b.size  #159 (line in Coconut source)
        if not _coconut_tail_operand_0:  #159 (line in Coconut source)
            return _coconut_tail_operand_0  #159 (line in Coconut source)
        return _coconut_tail_call_of(_builtins.all)(map(eq, a.elements(), b.elements()))  #159 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(eqArrays)  #151 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #162 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #162 (line in Coconut source)

@_coconut_tco  #170 (line in Coconut source)
def compareArrays(  #162 (line in Coconut source)
    cmp: _coconut.typing.Callable[[_coconut_typevar_A_5, _coconut_typevar_B_1], Ordering],  #163 (line in Coconut source)
    a: Array[T.Any, _coconut_typevar_A_5],  #164 (line in Coconut source)
    b: Array[T.Any, _coconut_typevar_B_1]  #165 (line in Coconut source)
    ) -> Ordering:  #166 (line in Coconut source)
    """
    compareArrays :: (Index ix, Source r1 e1, Source r2 e2) => (e1 -> e2 -> Ordering) -> Array r1 ix e1 -> Array r2 ix e2 -> Ordering
    -- goes by their sizes first
    """  #170 (line in Coconut source)
    if a.size < b.size:  #172 (line in Coconut source)
        return _coconut_tail_call_of(LT)()  #172 (line in Coconut source)
    if b.size < a.size:  #173 (line in Coconut source)
        return _coconut_tail_call_of(GT)()  #173 (line in Coconut source)
    return next((x for x in map(cmp, a.elements(), b.elements()) if x != EQ()), EQ())  #174 (line in Coconut source)


# Folds from one side, in order:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(compareArrays)  #162 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #181 (line in Coconut source)
_coconut_typevar_E_3 = _coconut.typing.TypeVar("_coconut_typevar_E_3", infer_variance=True)  #181 (line in Coconut source)

def foldlS(func: _coconut.typing.Callable[[_coconut_typevar_A_6, _coconut_typevar_E_3], _coconut_typevar_A_6], acc: _coconut_typevar_A_6, arr: Array[T.Any, _coconut_typevar_E_3]) -> _coconut_typevar_A_6:  #181 (line in Coconut source)
    """
    foldlS :: (Index ix, Source r e) => (a -> e -> a) -> a -> Array r ix e -> a
    """  #184 (line in Coconut source)
    return reduce(func, arr.elements(), acc)  #185 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldlS)  #181 (line in Coconut source)


_coconut_typevar_Ix_2 = _coconut.typing.TypeVar("_coconut_typevar_Ix_2", infer_variance=True)  #188 (line in Coconut source)
_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #188 (line in Coconut source)
_coconut_typevar_E_4 = _coconut.typing.TypeVar("_coconut_typevar_E_4", infer_variance=True)  #188 (line in Coconut source)

def ifoldlS(func: _coconut.typing.Callable[[_coconut_typevar_A_7, _coconut_typevar_Ix_2, _coconut_typevar_E_4], _coconut_typevar_A_7], acc: _coconut_typevar_A_7, arr: Array[_coconut_typevar_Ix_2, _coconut_typevar_E_4]) -> _coconut_typevar_A_7:  #188 (line in Coconut source)
    """
    ifoldlS :: (Index ix, Source r e) => (a -> ix -> e -> a) -> a -> Array r ix e -> a
    """  #191 (line in Coconut source)
    return reduce(  #192 (line in Coconut source)
        lambda x, found: func(x, *T.cast(T.Any, found)),  #193 (line in Coconut source)
        zip(indices(arr.size), arr.elements()),  #194 (line in Coconut source)
        acc)  #195 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ifoldlS)  #188 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #199 (line in Coconut source)
_coconut_typevar_E_5 = _coconut.typing.TypeVar("_coconut_typevar_E_5", infer_variance=True)  #199 (line in Coconut source)

def foldrS(func: _coconut.typing.Callable[[_coconut_typevar_E_5, _coconut_typevar_A_8], _coconut_typevar_A_8], acc: _coconut_typevar_A_8, arr: Array[T.Any, _coconut_typevar_E_5]) -> _coconut_typevar_A_8:  #199 (line in Coconut source)
    """
    foldrS :: (Index ix, Source r e) => (e -> a -> a) -> a -> Array r ix e -> a
    """  #202 (line in Coconut source)
    return reduce(lambda x, e: func(e, x), reversed(arr.values), acc)  #203 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldrS)  #199 (line in Coconut source)


_coconut_typevar_Ix_3 = _coconut.typing.TypeVar("_coconut_typevar_Ix_3", infer_variance=True)  #206 (line in Coconut source)
_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #206 (line in Coconut source)
_coconut_typevar_E_6 = _coconut.typing.TypeVar("_coconut_typevar_E_6", infer_variance=True)  #206 (line in Coconut source)

def ifoldrS(func: _coconut.typing.Callable[[_coconut_typevar_Ix_3, _coconut_typevar_E_6, _coconut_typevar_A_9], _coconut_typevar_A_9], acc: _coconut_typevar_A_9, arr: Array[_coconut_typevar_Ix_3, _coconut_typevar_E_6]) -> _coconut_typevar_A_9:  #206 (line in Coconut source)
    """
    ifoldrS :: (Index ix, Source r e) => (ix -> e -> a -> a) -> a -> Array r ix e -> a
    """  #209 (line in Coconut source)
    return reduce(  #210 (line in Coconut source)
        (lambda x, found: func(found[0], found[1], x)),  #211 (line in Coconut source)
        reversed(list(zip(indices(arr.size), arr.elements()))),  #212 (line in Coconut source)
        acc)  #213 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ifoldrS)  #206 (line in Coconut source)


@_coconut_tco  #217 (line in Coconut source)
def ifoldlM(func: _coconut.typing.Callable[..., T.Any], acc: T.Any, arr: Array[T.Any, T.Any]) -> T.Any:  #217 (line in Coconut source)
    """
    ifoldlM :: (Index ix, Source r e, Monad m) => (a -> ix -> e -> m a) -> a -> Array r ix e -> m a
    """  #220 (line in Coconut source)
    return _coconut_tail_call_of(_foldM)(  #221 (line in Coconut source)
        lambda x, found: func(x, *found), acc, list(zip(indices(arr.size), arr.elements())))  #222 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ifoldlM)  #217 (line in Coconut source)


@_coconut_tco  #226 (line in Coconut source)
def _foldM(  #226 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any, T.Any], T.Any],  #227 (line in Coconut source)
    acc: T.Any,  #228 (line in Coconut source)
    xs: T.List[T.Any],  #229 (line in Coconut source)
    i: int=0  #230 (line in Coconut source)
    ) -> T.Any:  #231 (line in Coconut source)
    if i >= len(xs):  #232 (line in Coconut source)
        return _coconut_tail_call_of(pure)(acc)  #232 (line in Coconut source)
    if i == len(xs) - 1:  #233 (line in Coconut source)
        return _coconut_tail_call_of(func)(acc, xs[i])  #233 (line in Coconut source)
    return _coconut_tail_call_of((bind))(func(acc, xs[i]), (lambda x: _foldM(func, x, xs, i + 1)))  #234 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_foldM)  #226 (line in Coconut source)


@_coconut_tco  #238 (line in Coconut source)
def foldlM(  #238 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any, T.Any], T.Any],  #239 (line in Coconut source)
    acc: T.Any,  #240 (line in Coconut source)
    arr: Array[T.Any, T.Any]  #241 (line in Coconut source)
    ) -> T.Any:  #242 (line in Coconut source)
    """
    foldlM :: (Index ix, Source r e, Monad m) => (a -> e -> m a) -> a -> Array r ix e -> m a
    """  #245 (line in Coconut source)
    return _coconut_tail_call_of(_foldM)(func, acc, list(arr.elements()))  #246 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldlM)  #238 (line in Coconut source)


@_coconut_tco  #249 (line in Coconut source)
def foldlM_(  #249 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any, T.Any], T.Any],  #250 (line in Coconut source)
    acc: T.Any,  #251 (line in Coconut source)
    arr: Array[T.Any, T.Any]  #252 (line in Coconut source)
    ) -> T.Any:  #253 (line in Coconut source)
    return _coconut_tail_call_of((seqM))(foldlM(func, acc, arr), pure(()))  #254 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldlM_)  #249 (line in Coconut source)


@_coconut_tco  #257 (line in Coconut source)
def ifoldlM_(func: _coconut.typing.Callable[..., T.Any], acc: T.Any, arr: Array[T.Any, T.Any]) -> T.Any:  #257 (line in Coconut source)
    return _coconut_tail_call_of((seqM))(ifoldlM(func, acc, arr), pure(()))  #258 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ifoldlM_)  #257 (line in Coconut source)


@_coconut_tco  #261 (line in Coconut source)
def foldrM(  #261 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any, T.Any], T.Any],  #262 (line in Coconut source)
    acc: T.Any,  #263 (line in Coconut source)
    arr: Array[T.Any, T.Any]  #264 (line in Coconut source)
    ) -> T.Any:  #265 (line in Coconut source)
    """
    foldrM :: (Index ix, Source r e, Monad m) => (e -> a -> m a) -> a -> Array r ix e -> m a
    """  #268 (line in Coconut source)
    return _coconut_tail_call_of(_foldM)(lambda x, e: func(e, x), acc, list(arr.values[::-1]))  #269 (line in Coconut source)


# Folds along one dimension:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldrM)  #261 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #275 (line in Coconut source)
_coconut_typevar_E_7 = _coconut.typing.TypeVar("_coconut_typevar_E_7", infer_variance=True)  #275 (line in Coconut source)

@_coconut_tco  #283 (line in Coconut source)
def ifoldlWithin(  #275 (line in Coconut source)
    dim: Dim,  #276 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any, _coconut_typevar_A_10, _coconut_typevar_E_7], _coconut_typevar_A_10],  #277 (line in Coconut source)
    acc: _coconut_typevar_A_10,  #278 (line in Coconut source)
    arr: Array[T.Any, _coconut_typevar_E_7]  #279 (line in Coconut source)
    ) -> Array[T.Any, _coconut_typevar_A_10]:  #280 (line in Coconut source)
    """
    ifoldlWithin' :: (Index ix, Source r e) => Dim -> (ix -> a -> e -> a) -> a -> Array r ix e -> Array D (Lower ix) a
    """  #283 (line in Coconut source)
    return _coconut_tail_call_of(_within)(dim, arr, lambda ixs: reduce(lambda x, ix: func(ix, x, arr.at(ix)), ixs, acc))  #284 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ifoldlWithin)  #275 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #287 (line in Coconut source)
_coconut_typevar_E_8 = _coconut.typing.TypeVar("_coconut_typevar_E_8", infer_variance=True)  #287 (line in Coconut source)

@_coconut_tco  #295 (line in Coconut source)
def ifoldrWithin(  #287 (line in Coconut source)
    dim: Dim,  #288 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any, _coconut_typevar_E_8, _coconut_typevar_A_11], _coconut_typevar_A_11],  #289 (line in Coconut source)
    acc: _coconut_typevar_A_11,  #290 (line in Coconut source)
    arr: Array[T.Any, _coconut_typevar_E_8]  #291 (line in Coconut source)
    ) -> Array[T.Any, _coconut_typevar_A_11]:  #292 (line in Coconut source)
    """
    ifoldrWithin' :: (Index ix, Source r e) => Dim -> (ix -> e -> a -> a) -> a -> Array r ix e -> Array D (Lower ix) a
    """  #295 (line in Coconut source)
    return _coconut_tail_call_of(_within)(dim, arr, lambda ixs: reduce(lambda x, ix: func(ix, arr.at(ix), x), ixs[::-1], acc))  #296 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ifoldrWithin)  #287 (line in Coconut source)


@_coconut_tco  #299 (line in Coconut source)
def _within(  #299 (line in Coconut source)
    dim: Dim,  #300 (line in Coconut source)
    arr: Array[T.Any, T.Any],  #301 (line in Coconut source)
    func: _coconut.typing.Callable[[T.List[T.Any]], T.Any]  #302 (line in Coconut source)
    ) -> Array[T.Any, T.Any]:  #303 (line in Coconut source)
    """What a function has for the indices along a dimension."""  #304 (line in Coconut source)
    _coconut_where_n_0, _coconut_where_rest_0 = pullOutSz_(arr.size, dim)  #308 (line in Coconut source)


    return _coconut_tail_call_of(pulled)(arr.comp, fromDims(tuple(_coconut_where_rest_0)), lambda ix: func(  #305 (line in Coconut source)
        [insertDim_(ix, dim, i) for i in range(tuple(_coconut_where_n_0)[0])]))  #306 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_within)  #299 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #311 (line in Coconut source)
_coconut_typevar_E_9 = _coconut.typing.TypeVar("_coconut_typevar_E_9", infer_variance=True)  #311 (line in Coconut source)

@_coconut_tco  #319 (line in Coconut source)
def foldlWithin(  #311 (line in Coconut source)
    dim: Dim,  #312 (line in Coconut source)
    func: _coconut.typing.Callable[[_coconut_typevar_A_12, _coconut_typevar_E_9], _coconut_typevar_A_12],  #313 (line in Coconut source)
    acc: _coconut_typevar_A_12,  #314 (line in Coconut source)
    arr: Array[T.Any, _coconut_typevar_E_9]  #315 (line in Coconut source)
    ) -> Array[T.Any, _coconut_typevar_A_12]:  #316 (line in Coconut source)
    """
    foldlWithin' :: (Index ix, Source r e) => Dim -> (a -> e -> a) -> a -> Array r ix e -> Array D (Lower ix) a
    """  #319 (line in Coconut source)
    return _coconut_tail_call_of(ifoldlWithin)(dim, lambda _, x, e: func(x, e), acc, arr)  #320 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldlWithin)  #311 (line in Coconut source)


_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #323 (line in Coconut source)
_coconut_typevar_E_10 = _coconut.typing.TypeVar("_coconut_typevar_E_10", infer_variance=True)  #323 (line in Coconut source)

@_coconut_tco  #331 (line in Coconut source)
def foldrWithin(  #323 (line in Coconut source)
    dim: Dim,  #324 (line in Coconut source)
    func: _coconut.typing.Callable[[_coconut_typevar_E_10, _coconut_typevar_A_13], _coconut_typevar_A_13],  #325 (line in Coconut source)
    acc: _coconut_typevar_A_13,  #326 (line in Coconut source)
    arr: Array[T.Any, _coconut_typevar_E_10]  #327 (line in Coconut source)
    ) -> Array[T.Any, _coconut_typevar_A_13]:  #328 (line in Coconut source)
    """
    foldrWithin' :: (Index ix, Source r e) => Dim -> (e -> a -> a) -> a -> Array r ix e -> Array D (Lower ix) a
    """  #331 (line in Coconut source)
    return _coconut_tail_call_of(ifoldrWithin)(dim, lambda _, e, x: func(e, x), acc, arr)  #332 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldrWithin)  #323 (line in Coconut source)


@_coconut_tco  #335 (line in Coconut source)
def foldWithin(dim: Dim, arr: Array[T.Any, T.Any]) -> Array[T.Any, T.Any]:  #335 (line in Coconut source)
    """
    foldWithin' :: (Source r a, Monoid a, Index ix) => Dim -> Array r ix a -> Array D (Lower ix) a
    """  #338 (line in Coconut source)
    return _coconut_tail_call_of(foldlWithin)(dim, mappend, mempty, arr)  #339 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldWithin)  #335 (line in Coconut source)


foldlInner = _coconut_partial(foldlWithin, 1)  #342 (line in Coconut source)
foldrInner = _coconut_partial(foldrWithin, 1)  #343 (line in Coconut source)
ifoldlInner = _coconut_partial(ifoldlWithin, 1)  #344 (line in Coconut source)
ifoldrInner = _coconut_partial(ifoldrWithin, 1)  #345 (line in Coconut source)
foldInner = _coconut_partial(foldWithin, 1)  #346 (line in Coconut source)


# Folds of what each thread has folded:


def _parts(arr: Array[T.Any, T.Any]) -> T.List[T.Tuple[T.Any, ...]]:  #352 (line in Coconut source)
    _coconut_where_workers_0 = numWorkers(arr.comp)  #359 (line in Coconut source)
    _coconut_where_size_0 = len(arr) // _coconut_where_workers_0  #360 (line in Coconut source)


    return [  #353 (line in Coconut source)
        part for part in (  #354 (line in Coconut source)
            *(arr.values[i * _coconut_where_size_0:(i + 1) * _coconut_where_size_0] for i in range(_coconut_where_workers_0)),  #355 (line in Coconut source)
            arr.values[_coconut_where_workers_0 * _coconut_where_size_0:]  #356 (line in Coconut source)
        ) if part]  #357 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parts)  #352 (line in Coconut source)


def foldlP(  #363 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any, T.Any], T.Any],  #364 (line in Coconut source)
    acc: T.Any,  #365 (line in Coconut source)
    combine: _coconut.typing.Callable[[T.Any, T.Any], T.Any],  #366 (line in Coconut source)
    start: T.Any,  #367 (line in Coconut source)
    arr: Array[T.Any, T.Any]  #368 (line in Coconut source)
    ) -> T.Any:  #369 (line in Coconut source)
    """
    foldlP :: (MonadIO m, Index ix, Source r e) => (a -> e -> a) -> a -> (b -> a -> b) -> b -> Array r ix e -> m b
    -- each thread's part is folded by func, and then what there is of them by combine
    """  #373 (line in Coconut source)
    return reduce(combine, thread_map(lambda part: reduce(func, part, acc), _parts(arr)), start)  #374 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldlP)  #363 (line in Coconut source)


def foldrP(  #377 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any, T.Any], T.Any],  #378 (line in Coconut source)
    acc: T.Any,  #379 (line in Coconut source)
    combine: _coconut.typing.Callable[[T.Any, T.Any], T.Any],  #380 (line in Coconut source)
    start: T.Any,  #381 (line in Coconut source)
    arr: Array[T.Any, T.Any]  #382 (line in Coconut source)
    ) -> T.Any:  #383 (line in Coconut source)
    """
    foldrP :: (MonadIO m, Index ix, Source r e) => (e -> a -> a) -> a -> (a -> b -> b) -> b -> Array r ix e -> m b
    """  #386 (line in Coconut source)
    return reduce(  #387 (line in Coconut source)
        (lambda x, folded: combine(folded, x)),  #388 (line in Coconut source)
        thread_map(  #389 (line in Coconut source)
            lambda part: reduce(lambda x, e: func(e, x), reversed(part), acc), _parts(arr)[::-1]),  #390 (line in Coconut source)
        start)  #392 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldrP)  #377 (line in Coconut source)


__all__ = [  #396 (line in Coconut source)
    "all",  #397 (line in Coconut source)
    "and_",  #398 (line in Coconut source)
    "any",  #399 (line in Coconut source)
    "compareArrays",  #400 (line in Coconut source)
    "elem",  #401 (line in Coconut source)
    "eqArrays",  #402 (line in Coconut source)
    "fold",  #403 (line in Coconut source)
    "foldInner",  #404 (line in Coconut source)
    "foldInnerSlice",  #405 (line in Coconut source)
    "foldlInner",  #406 (line in Coconut source)
    "foldlM",  #407 (line in Coconut source)
    "foldlM_",  #408 (line in Coconut source)
    "foldlP",  #409 (line in Coconut source)
    "foldlS",  #410 (line in Coconut source)
    "foldlWithin",  #411 (line in Coconut source)
    "foldMono",  #412 (line in Coconut source)
    "foldOuterSlice",  #413 (line in Coconut source)
    "foldrInner",  #414 (line in Coconut source)
    "foldrM",  #415 (line in Coconut source)
    "foldrP",  #416 (line in Coconut source)
    "foldrS",  #417 (line in Coconut source)
    "foldrWithin",  #418 (line in Coconut source)
    "foldSemi",  #419 (line in Coconut source)
    "foldWithin",  #420 (line in Coconut source)
    "ifoldInnerSlice",  #421 (line in Coconut source)
    "ifoldlInner",  #422 (line in Coconut source)
    "ifoldlM",  #423 (line in Coconut source)
    "ifoldlM_",  #424 (line in Coconut source)
    "ifoldlS",  #425 (line in Coconut source)
    "ifoldlWithin",  #426 (line in Coconut source)
    "ifoldMono",  #427 (line in Coconut source)
    "ifoldOuterSlice",  #428 (line in Coconut source)
    "ifoldrInner",  #429 (line in Coconut source)
    "ifoldrS",  #430 (line in Coconut source)
    "ifoldrWithin",  #431 (line in Coconut source)
    "ifoldSemi",  #432 (line in Coconut source)
    "maximum_",  #433 (line in Coconut source)
    "maximumM",  #434 (line in Coconut source)
    "minimum_",  #435 (line in Coconut source)
    "minimumM",  #436 (line in Coconut source)
    "or_",  #437 (line in Coconut source)
    "product",  #438 (line in Coconut source)
    "sum"]  #439 (line in Coconut source)
