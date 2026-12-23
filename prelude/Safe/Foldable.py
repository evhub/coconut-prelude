#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xcea2c07b

# Compiled with Coconut version 3.4.0-post_dev36
# This file was compiled from ../../prelude-source/Safe/Foldable.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Safe.Foldable (the safe package): folds that need at least one element, without
raising an error when there are none.

Each has a version that gives a Maybe (minimumMay), one that takes a default
(minimumDef), and one that takes a note for its error message (minimumNote).
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev36', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))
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



if TYPE_CHECKING:  #9 (line in Coconut source)
    import typing as T  #9 (line in Coconut source)
else:  #9 (line in Coconut source)
    try:  #9 (line in Coconut source)
        T = _coconut.typing  #9 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #9 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #9 (line in Coconut source)

from prelude.base.classes import mempty  #11 (line in Coconut source)
from prelude.base.enum import minBound  #12 (line in Coconut source)
from prelude.base.enum import maxBound  #12 (line in Coconut source)
from prelude.base.foldable import foldl  #13 (line in Coconut source)
from prelude.base.foldable import foldr  #13 (line in Coconut source)
from prelude.base.foldable import foldl1  #13 (line in Coconut source)
from prelude.base.foldable import foldr1  #13 (line in Coconut source)
from prelude.base.foldable import find  #13 (line in Coconut source)
from prelude.base.foldable import maximumBy  #13 (line in Coconut source)
from prelude.base.foldable import minimumBy  #13 (line in Coconut source)
from prelude.base.foldable import toList  #13 (line in Coconut source)
from prelude.base.types import Maybe  #14 (line in Coconut source)
from prelude.base.types import Just  #14 (line in Coconut source)
from prelude.base.types import Nothing  #14 (line in Coconut source)
from prelude.base.types import nothing  #14 (line in Coconut source)
from prelude.base.types import compare  #14 (line in Coconut source)
from prelude.base.types import error  #14 (line in Coconut source)
from prelude.Data.Maybe import fromJust  #15 (line in Coconut source)
from prelude.Data.Maybe import fromMaybe  #15 (line in Coconut source)


def _def(may: _coconut.typing.Callable[..., Maybe[T.Any]]) -> _coconut.typing.Callable[..., T.Any]:  #18 (line in Coconut source)
    return lambda default, *args: fromMaybe(default, may(*args))  #18 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_def)  #18 (line in Coconut source)


def _note(name: str, may: _coconut.typing.Callable[..., Maybe[T.Any]]) -> _coconut.typing.Callable[..., T.Any]:  #21 (line in Coconut source)
    return lambda note, *args: _noted(name, note, may(*args))  #21 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_note)  #21 (line in Coconut source)


if TYPE_CHECKING:  #24 (line in Coconut source)
    @_coconut_tco  #24 (line in Coconut source)
    def _noted(name: str, note: str, m: Maybe[T.Any]) -> T.Any:  #24 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #26 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #27 (line in Coconut source)
        if _coconut.isinstance(m, Just):  #26 (line in Coconut source)
            x = _coconut.fields_of(Just)(m)[0]  #26 (line in Coconut source)
            return x  #26 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #27 (line in Coconut source)
        if _coconut.is_instance(m, _coconut_case_instance_0):  #27 (line in Coconut source)
            return error(f"{name}, {note}")  #27 (line in Coconut source)


        raise _coconut.NotImplementedError  #24 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_0(name: str, note: str, m: Maybe[T.Any]) -> None:  #24 (line in Coconut source)
        if _coconut.isinstance(m, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(m, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #24 (line in Coconut source)
            pass  #24 (line in Coconut source)
        else:  #24 (line in Coconut source)
            _coconut.match_must_be_total(m)  #24 (line in Coconut source)

else:  #24 (line in Coconut source)
    @_coconut_tco  #24 (line in Coconut source)
    @_coconut_match_params('3 name, note, m', {"name": 'str', "note": 'str', "m": 'Maybe[T.Any]', "return": 'T.Any'})  #25 (line in Coconut source)
    def _noted(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #24 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #24 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #24 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #24 (line in Coconut source)
        if not _coconut_match_check_0:  #26 (line in Coconut source)
            if _coconut_match_args_len == 3:  #26 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[2]  #26 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, Just):  #26 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #26 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #26 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_1[0]  #26 (line in Coconut source)
                        if not _coconut_match_kwargs:  #26 (line in Coconut source)
                            _coconut_match_check_0 = True  #26 (line in Coconut source)
            if _coconut_match_check_0:  #26 (line in Coconut source)
                x = _coconut_match_set_name_x  #26 (line in Coconut source)

                return x  #26 (line in Coconut source)

        if not _coconut_match_check_0:  #27 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("name" not in _coconut_match_kwargs) and ("note" not in _coconut_match_kwargs):  #27 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_args[0]  #27 (line in Coconut source)
                _coconut_match_set_name_note = _coconut_match_args[1]  #27 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[2]  #27 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, Nothing):  #27 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #27 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #27 (line in Coconut source)
                        if not _coconut_match_kwargs:  #27 (line in Coconut source)
                            _coconut_match_check_0 = True  #27 (line in Coconut source)
            if _coconut_match_check_0:  #27 (line in Coconut source)
                name = _coconut_match_set_name_name  #27 (line in Coconut source)
                note = _coconut_match_set_name_note  #27 (line in Coconut source)

                return _coconut_tail_call_of(error)(f"{name}, {note}")  #27 (line in Coconut source)



        if _coconut_match_check_0 is False:  #24 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _noted:', _coconut_match_args, _coconut_match_kwargs)  #24 (line in Coconut source)




@_coconut_tco  #30 (line in Coconut source)
def _nonempty(func: _coconut.typing.Callable[[T.Any], T.Any], xs: T.Any) -> Maybe[T.Any]:  #30 (line in Coconut source)
# func on the elements, if there are any
    _coconut_where_items_0 = toList(xs)  #33 (line in Coconut source)


    if _coconut_where_items_0:  #32 (line in Coconut source)
        return _coconut_tail_call_of(Just)(func(_coconut_where_items_0))  #32 (line in Coconut source)
    return nothing  #32 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_nonempty)  #30 (line in Coconut source)


@_coconut_tco  #36 (line in Coconut source)
def foldl1May(func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], xs: T.Any) -> Maybe[T.Any]:  #36 (line in Coconut source)
    """
    foldl1May :: Foldable t => (a -> a -> a) -> t a -> Maybe a
    """  #39 (line in Coconut source)
    return _coconut_tail_call_of(_nonempty)(_coconut_partial(foldl1, func), xs)  #40 (line in Coconut source)


#: foldl1Def :: Foldable t => a -> (a -> a -> a) -> t a -> a
if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldl1May)  #36 (line in Coconut source)


foldl1Def = _def(foldl1May)  #44 (line in Coconut source)

#: foldl1Note :: Foldable t => String -> (a -> a -> a) -> t a -> a
foldl1Note = _note("Safe.foldl1Note", foldl1May)  #47 (line in Coconut source)


# (Python is strict anyway)
foldl1May_ = foldl1May  #51 (line in Coconut source)
foldl1Def_ = foldl1Def  #52 (line in Coconut source)
foldl1Note_ = foldl1Note  #53 (line in Coconut source)


@_coconut_tco  #56 (line in Coconut source)
def foldr1May(func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], xs: T.Any) -> Maybe[T.Any]:  #56 (line in Coconut source)
    """
    foldr1May :: Foldable t => (a -> a -> a) -> t a -> Maybe a
    """  #59 (line in Coconut source)
    return _coconut_tail_call_of(_nonempty)(_coconut_partial(foldr1, func), xs)  #60 (line in Coconut source)


#: foldr1Def :: Foldable t => a -> (a -> a -> a) -> t a -> a
if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldr1May)  #56 (line in Coconut source)


foldr1Def = _def(foldr1May)  #64 (line in Coconut source)

#: foldr1Note :: Foldable t => String -> (a -> a -> a) -> t a -> a
foldr1Note = _note("Safe.foldr1Note", foldr1May)  #67 (line in Coconut source)


@_coconut_tco  #70 (line in Coconut source)
def minimumMay(xs: T.Any) -> Maybe[T.Any]:  #70 (line in Coconut source)
    """
    minimumMay :: (Foldable t, Ord a) => t a -> Maybe a
    """  #73 (line in Coconut source)
    return _coconut_tail_call_of(minimumByMay)(compare, xs)  #74 (line in Coconut source)


#: minimumDef :: (Foldable t, Ord a) => a -> t a -> a
if not TYPE_CHECKING: _coconut_lazy_annotate_def(minimumMay)  #70 (line in Coconut source)


minimumDef = _def(minimumMay)  #78 (line in Coconut source)

#: minimumNote :: (Foldable t, Ord a) => String -> t a -> a
minimumNote = _note("Safe.minimumNote", minimumMay)  #81 (line in Coconut source)


@_coconut_tco  #84 (line in Coconut source)
def minimumByMay(cmp: _coconut.typing.Callable[[T.Any, T.Any], T.Any], xs: T.Any) -> Maybe[T.Any]:  #84 (line in Coconut source)
    """
    minimumByMay :: Foldable t => (a -> a -> Ordering) -> t a -> Maybe a
    """  #87 (line in Coconut source)
    return _coconut_tail_call_of(_nonempty)(_coconut_partial(minimumBy, cmp), xs)  #88 (line in Coconut source)


#: minimumByDef :: Foldable t => a -> (a -> a -> Ordering) -> t a -> a
if not TYPE_CHECKING: _coconut_lazy_annotate_def(minimumByMay)  #84 (line in Coconut source)


minimumByDef = _def(minimumByMay)  #92 (line in Coconut source)

#: minimumByNote :: Foldable t => String -> (a -> a -> Ordering) -> t a -> a
minimumByNote = _note("Safe.minimumByNote", minimumByMay)  #95 (line in Coconut source)


@_coconut_tco  #98 (line in Coconut source)
def maximumMay(xs: T.Any) -> Maybe[T.Any]:  #98 (line in Coconut source)
    """
    maximumMay :: (Foldable t, Ord a) => t a -> Maybe a
    """  #101 (line in Coconut source)
    return _coconut_tail_call_of(maximumByMay)(compare, xs)  #102 (line in Coconut source)


#: maximumDef :: (Foldable t, Ord a) => a -> t a -> a
if not TYPE_CHECKING: _coconut_lazy_annotate_def(maximumMay)  #98 (line in Coconut source)


maximumDef = _def(maximumMay)  #106 (line in Coconut source)

#: maximumNote :: (Foldable t, Ord a) => String -> t a -> a
maximumNote = _note("Safe.maximumNote", maximumMay)  #109 (line in Coconut source)


@_coconut_tco  #112 (line in Coconut source)
def maximumByMay(cmp: _coconut.typing.Callable[[T.Any, T.Any], T.Any], xs: T.Any) -> Maybe[T.Any]:  #112 (line in Coconut source)
    """
    maximumByMay :: Foldable t => (a -> a -> Ordering) -> t a -> Maybe a
    """  #115 (line in Coconut source)
    return _coconut_tail_call_of(_nonempty)(_coconut_partial(maximumBy, cmp), xs)  #116 (line in Coconut source)


#: maximumByDef :: Foldable t => a -> (a -> a -> Ordering) -> t a -> a
if not TYPE_CHECKING: _coconut_lazy_annotate_def(maximumByMay)  #112 (line in Coconut source)


maximumByDef = _def(maximumByMay)  #120 (line in Coconut source)

#: maximumByNote :: Foldable t => String -> (a -> a -> Ordering) -> t a -> a
maximumByNote = _note("Safe.maximumByNote", maximumByMay)  #123 (line in Coconut source)


@_coconut_tco  #126 (line in Coconut source)
def minimumBound(bound: T.Any, xs: T.Any) -> T.Any:  #126 (line in Coconut source)
    """
    minimumBound :: (Foldable t, Ord a) => a -> t a -> a
    -- the smallest of bound and the elements
    """  #130 (line in Coconut source)
    return _coconut_tail_call_of(minimumBoundBy)(bound, compare, xs)  #131 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(minimumBound)  #126 (line in Coconut source)


@_coconut_tco  #134 (line in Coconut source)
def minimumBoundBy(bound: T.Any, cmp: _coconut.typing.Callable[[T.Any, T.Any], T.Any], xs: T.Any) -> T.Any:  #134 (line in Coconut source)
    """
    minimumBoundBy :: Foldable t => a -> (a -> a -> Ordering) -> t a -> a
    """  #137 (line in Coconut source)
    return _coconut_tail_call_of(minimumBy)(cmp, [bound, *toList(xs)])  #138 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(minimumBoundBy)  #134 (line in Coconut source)


@_coconut_tco  #141 (line in Coconut source)
def minimumBounded(xs: T.Any, tp: T.Any) -> T.Any:  #141 (line in Coconut source)
    """
    minimumBounded :: (Foldable t, Ord a, Bounded a) => t a -> a
    -- the smallest element, or maxBound if there aren't any (tp is the type
    --  of the elements, which Haskell infers)
    """  #146 (line in Coconut source)
    return _coconut_tail_call_of(minimumBound)(maxBound(tp), xs)  #147 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(minimumBounded)  #141 (line in Coconut source)


@_coconut_tco  #150 (line in Coconut source)
def maximumBound(bound: T.Any, xs: T.Any) -> T.Any:  #150 (line in Coconut source)
    """
    maximumBound :: (Foldable t, Ord a) => a -> t a -> a
    -- the largest of bound and the elements
    """  #154 (line in Coconut source)
    return _coconut_tail_call_of(maximumBoundBy)(bound, compare, xs)  #155 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(maximumBound)  #150 (line in Coconut source)


@_coconut_tco  #158 (line in Coconut source)
def maximumBoundBy(bound: T.Any, cmp: _coconut.typing.Callable[[T.Any, T.Any], T.Any], xs: T.Any) -> T.Any:  #158 (line in Coconut source)
    """
    maximumBoundBy :: Foldable t => a -> (a -> a -> Ordering) -> t a -> a
    """  #161 (line in Coconut source)
    return _coconut_tail_call_of(maximumBy)(cmp, [bound, *toList(xs)])  #162 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(maximumBoundBy)  #158 (line in Coconut source)


@_coconut_tco  #165 (line in Coconut source)
def maximumBounded(xs: T.Any, tp: T.Any) -> T.Any:  #165 (line in Coconut source)
    """
    maximumBounded :: (Foldable t, Ord a, Bounded a) => t a -> a
    -- the largest element, or minBound if there aren't any (tp is the type
    --  of the elements, which Haskell infers)
    """  #170 (line in Coconut source)
    return _coconut_tail_call_of(maximumBound)(minBound(tp), xs)  #171 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(maximumBounded)  #165 (line in Coconut source)


@_coconut_tco  #174 (line in Coconut source)
def findJust(pred: _coconut.typing.Callable[[T.Any], bool], xs: T.Any) -> T.Any:  #174 (line in Coconut source)
    """
    findJust :: Foldable t => (a -> Bool) -> t a -> a
    -- find, but an error if there's no such element
    """  #178 (line in Coconut source)
    return _coconut_tail_call_of(fromJust)(find(pred, xs))  #179 (line in Coconut source)


#: findJustDef :: Foldable t => a -> (a -> Bool) -> t a -> a
if not TYPE_CHECKING: _coconut_lazy_annotate_def(findJust)  #174 (line in Coconut source)


findJustDef = _def(find)  #183 (line in Coconut source)

#: findJustNote :: Foldable t => String -> (a -> Bool) -> t a -> a
findJustNote = _note("Safe.findJustNote", find)  #186 (line in Coconut source)


@_coconut_tco  #189 (line in Coconut source)
def foldl1Safe(func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], xs: T.Any) -> T.Any:  #189 (line in Coconut source)
    """
    foldl1Safe :: (Monoid m, Foldable t) => (m -> m -> m) -> t m -> m
    """  #192 (line in Coconut source)
    return _coconut_tail_call_of(foldl)(func, mempty, xs)  #193 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldl1Safe)  #189 (line in Coconut source)


@_coconut_tco  #196 (line in Coconut source)
def foldr1Safe(func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], xs: T.Any) -> T.Any:  #196 (line in Coconut source)
    """
    foldr1Safe :: (Monoid m, Foldable t) => (m -> m -> m) -> t m -> m
    """  #199 (line in Coconut source)
    return _coconut_tail_call_of(foldr)(func, mempty, xs)  #200 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldr1Safe)  #196 (line in Coconut source)


@_coconut_tco  #203 (line in Coconut source)
def findJustSafe(pred: _coconut.typing.Callable[[T.Any], bool], xs: T.Any) -> T.Any:  #203 (line in Coconut source)
    """
    findJustSafe :: (Monoid m, Foldable t) => (m -> Bool) -> t m -> m
    """  #206 (line in Coconut source)
    return _coconut_tail_call_of(findJustDef)(mempty, pred, xs)  #207 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(findJustSafe)  #203 (line in Coconut source)


__all__ = [  #210 (line in Coconut source)
    "foldl1May",  #211 (line in Coconut source)
    "foldl1Def",  #212 (line in Coconut source)
    "foldl1Note",  #213 (line in Coconut source)
    "foldl1May_",  #214 (line in Coconut source)
    "foldl1Def_",  #215 (line in Coconut source)
    "foldl1Note_",  #216 (line in Coconut source)
    "foldr1May",  #217 (line in Coconut source)
    "foldr1Def",  #218 (line in Coconut source)
    "foldr1Note",  #219 (line in Coconut source)
    "minimumMay",  #220 (line in Coconut source)
    "minimumDef",  #221 (line in Coconut source)
    "minimumNote",  #222 (line in Coconut source)
    "minimumByMay",  #223 (line in Coconut source)
    "minimumByDef",  #224 (line in Coconut source)
    "minimumByNote",  #225 (line in Coconut source)
    "maximumMay",  #226 (line in Coconut source)
    "maximumDef",  #227 (line in Coconut source)
    "maximumNote",  #228 (line in Coconut source)
    "maximumByMay",  #229 (line in Coconut source)
    "maximumByDef",  #230 (line in Coconut source)
    "maximumByNote",  #231 (line in Coconut source)
    "minimumBound",  #232 (line in Coconut source)
    "minimumBoundBy",  #233 (line in Coconut source)
    "minimumBounded",  #234 (line in Coconut source)
    "maximumBound",  #235 (line in Coconut source)
    "maximumBoundBy",  #236 (line in Coconut source)
    "maximumBounded",  #237 (line in Coconut source)
    "findJust",  #238 (line in Coconut source)
    "findJustDef",  #239 (line in Coconut source)
    "findJustNote",  #240 (line in Coconut source)
    "foldl1Safe",  #241 (line in Coconut source)
    "foldr1Safe",  #242 (line in Coconut source)
    "findJustSafe"]  #243 (line in Coconut source)
