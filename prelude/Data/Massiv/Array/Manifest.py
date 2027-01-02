#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x202ea6c3

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../../prelude-source/Data/Massiv/Array/Manifest.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Massiv.Array.Manifest: arrays from lists and other containers, and back.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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



if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #5 (line in Coconut source)

from prelude.base.types import Just  #7 (line in Coconut source)
from prelude.base.types import Maybe  #7 (line in Coconut source)
from prelude.base.types import nothing  #7 (line in Coconut source)
from prelude.Data.Massiv.Array.Ops.Slice import outerSlices  #8 (line in Coconut source)
from prelude.Data.Massiv.Core import Array  #9 (line in Coconut source)
from prelude.Data.Massiv.Core import B  #9 (line in Coconut source)
from prelude.Data.Massiv.Core import Comp  #9 (line in Coconut source)
from prelude.Data.Massiv.Core import DimTooLongException  #9 (line in Coconut source)
from prelude.Data.Massiv.Core import DimTooShortException  #9 (line in Coconut source)
from prelude.Data.Massiv.Core import indices  #9 (line in Coconut source)
from prelude.Data.Massiv.Core import manifest  #9 (line in Coconut source)
from prelude.Data.Massiv.Core import Sz  #9 (line in Coconut source)
from prelude.Data.Massiv.Core import throwing  #9 (line in Coconut source)
from prelude.Data.Massiv.Core import Vector  #9 (line in Coconut source)


_coconut_typevar_E_0 = _coconut.typing.TypeVar("_coconut_typevar_E_0", infer_variance=True)  #23 (line in Coconut source)

@_coconut_tco  #26 (line in Coconut source)
def fromList(comp: Comp, xs: _coconut.typing.Iterable[_coconut_typevar_E_0]) -> Vector[_coconut_typevar_E_0]:  #23 (line in Coconut source)
    """
    fromList :: Manifest r e => Comp -> [e] -> Vector r e
    """  #26 (line in Coconut source)
    _coconut_where_values_0 = tuple(xs)  #28 (line in Coconut source)


    return _coconut_tail_call_of((manifest))(B, comp, len(_coconut_where_values_0), _coconut_where_values_0)  #27 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromList)  #23 (line in Coconut source)


@_coconut_tco  #31 (line in Coconut source)
def fromLists_(comp: Comp, xss: T.Any, dimensions: int=2) -> Array[T.Any, T.Any]:  #31 (line in Coconut source)
    """
    fromLists' :: Ragged L ix e => Comp -> [ListItem ix e] -> Array r ix e
    -- an array from its rows. For more than two dimensions, say how many there are
    """  #35 (line in Coconut source)
    _coconut_where_sz_0 = Sz(*_measured(xss, dimensions))  #37 (line in Coconut source)


    return _coconut_tail_call_of(manifest)(B, comp, _coconut_where_sz_0, _checked(_coconut_where_sz_0, xss))  #36 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromLists_)  #31 (line in Coconut source)


fromListsM = throwing(fromLists_)  #40 (line in Coconut source)


def _measured(xss: T.Any, dimensions: int) -> T.List[int]:  #43 (line in Coconut source)
    """The size that what comes first has, which all others have to have as well."""  #44 (line in Coconut source)
    return [0,] * dimensions if len(xss) == 0 else (  #45 (line in Coconut source)
        [len(xss),] if dimensions == 1 else [len(xss), *_measured(xss[0], dimensions - 1)])  #46 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_measured)  #43 (line in Coconut source)


def _checked(sz: Sz, xss: T.Any) -> T.List[T.Any]:  #50 (line in Coconut source)
    n, *rest = tuple(sz)  #51 (line in Coconut source)
    if len(xss) != n:  #52 (line in Coconut source)
        problem = DimTooShortException if len(xss) < n else DimTooLongException  #53 (line in Coconut source)
        raise problem(sz.dimensions, Sz(n), Sz(len(xss)))  #54 (line in Coconut source)
    return [y for xs in xss for y in _checked(Sz(*rest), xs)] if rest else list(xss)  #55 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_checked)  #50 (line in Coconut source)


_coconut_typevar_E_1 = _coconut.typing.TypeVar("_coconut_typevar_E_1", infer_variance=True)  #58 (line in Coconut source)

def toList(arr: Array[T.Any, _coconut_typevar_E_1]) -> T.List[_coconut_typevar_E_1]:  #58 (line in Coconut source)
    """
    toList :: (Index ix, Source r e) => Array r ix e -> [e]
    """  #61 (line in Coconut source)
    return list(arr.elements())  #62 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toList)  #58 (line in Coconut source)


@_coconut_tco  #65 (line in Coconut source)
def toLists(arr: Array[T.Any, T.Any]) -> T.List[T.Any]:  #65 (line in Coconut source)
    """
    toLists :: (Ragged L ix e, Source r e) => Array r ix e -> [ListItem ix e]
    -- nested as deeply as the array has dimensions
    """  #69 (line in Coconut source)
    if arr.size.dimensions == 1:  #72 (line in Coconut source)
        return _coconut_tail_call_of(toList)(arr)  #71 (line in Coconut source)
    return [toLists(row) for row in outerSlices(arr)]  #73 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toLists)  #65 (line in Coconut source)


@_coconut_tco  #77 (line in Coconut source)
def toLists2(arr: Array[T.Any, T.Any]) -> T.List[T.List[T.Any]]:  #77 (line in Coconut source)
    """
    toLists2 :: (Source r e, Index (Lower ix), Index ix) => Array r ix e -> [[e]]
    -- the rows, in one list even if there are more dimensions
    """  #81 (line in Coconut source)
    return _coconut_tail_call_of(_nested)(2, arr)  #82 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toLists2)  #77 (line in Coconut source)


@_coconut_tco  #85 (line in Coconut source)
def toLists3(arr: Array[T.Any, T.Any]) -> T.List[T.List[T.List[T.Any]]]:  #85 (line in Coconut source)
    return _coconut_tail_call_of(_nested)(3, arr)  #85 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toLists3)  #85 (line in Coconut source)


@_coconut_tco  #88 (line in Coconut source)
def _nested(depth: int, arr: Array[T.Any, T.Any]) -> T.Any:  #88 (line in Coconut source)
    if arr.size.dimensions <= depth:  #89 (line in Coconut source)
        return _coconut_tail_call_of(toLists)(arr)  #89 (line in Coconut source)
    return [x for part in outerSlices(arr) for x in _nested(depth, part)]  #90 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_nested)  #88 (line in Coconut source)


_coconut_typevar_E_2 = _coconut.typing.TypeVar("_coconut_typevar_E_2", infer_variance=True)  #94 (line in Coconut source)

def findIndex(pred: _coconut.typing.Callable[[_coconut_typevar_E_2], bool], arr: Array[T.Any, _coconut_typevar_E_2]) -> Maybe[T.Any]:  #94 (line in Coconut source)
    """
    findIndex :: (Index ix, Manifest r e) => (e -> Bool) -> Array r ix e -> Maybe ix
    """  #97 (line in Coconut source)
    return next(  #98 (line in Coconut source)
        (Just(ix) for ix, x in zip(indices(arr.size), arr.elements()) if pred(x)),  #99 (line in Coconut source)
        nothing)  #100 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(findIndex)  #94 (line in Coconut source)


__all__ = [  #104 (line in Coconut source)
    "findIndex",  #105 (line in Coconut source)
    "fromList",  #106 (line in Coconut source)
    "fromLists_",  #107 (line in Coconut source)
    "fromListsM",  #108 (line in Coconut source)
    "toList",  #109 (line in Coconut source)
    "toLists",  #110 (line in Coconut source)
    "toLists2",  #111 (line in Coconut source)
    "toLists3"]  #112 (line in Coconut source)
