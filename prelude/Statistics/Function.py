#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xc1374c09

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../prelude-source/Statistics/Function.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Statistics.Function (the statistics package): sorting, and other helpers.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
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
            # (pickling what the header defines needs the name that other processes can import it by)
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-1])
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



import math as _math  #5 (line in Coconut source)
if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)

from prelude.base.foldable import mapM_  #8 (line in Coconut source)
from prelude.base.types import Ordering  #9 (line in Coconut source)
from prelude.Data.List import sortBy as _sortBy  #10 (line in Coconut source)
from prelude.Data.Vector import Vector  #11 (line in Coconut source)
from prelude.Numeric.MathFunctions.Comparison import within  # NOQA (re-exported)  #12 (line in Coconut source)


def minMax(xs: _coconut.typing.Iterable[float]) -> (_coconut.typing.Tuple[float, float]):  #15 (line in Coconut source)
    """
    minMax :: Vector v Double => v Double -> (Double, Double)
    -- the least and the greatest, in one pass
    """  #19 (line in Coconut source)
    if TYPE_CHECKING:  #20 (line in Coconut source)
        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0, x: ([((min(low, x), max(high, x))) for [low, high] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #21 (line in Coconut source)
    else:  #20 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0, x')  #20 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #20 (line in Coconut source)
            if TYPE_CHECKING:  #20 (line in Coconut source)
                _coconut_match_set_name_low = _coconut_sentinel  #20 (line in Coconut source)
                _coconut_match_set_name_high = _coconut_sentinel  #20 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #20 (line in Coconut source)
                low = _coconut_sentinel  #20 (line in Coconut source)
                high = _coconut_sentinel  #20 (line in Coconut source)
                x = _coconut_sentinel  #20 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #20 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #20 (line in Coconut source)
            if not (_coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs))):  #20 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((low, high), x)', _coconut_match_args, _coconut_match_kwargs)  #20 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_args[0]  #20 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #20 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_0) == 2)):  #20 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((low, high), x)', _coconut_match_args, _coconut_match_kwargs)  #20 (line in Coconut source)
            _coconut_match_set_name_low = _coconut_match_temp_0[0]  #20 (line in Coconut source)
            _coconut_match_set_name_high = _coconut_match_temp_0[1]  #20 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_1  #20 (line in Coconut source)
            if _coconut_match_kwargs:  #20 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((low, high), x)', _coconut_match_args, _coconut_match_kwargs)  #20 (line in Coconut source)
            low = _coconut_match_set_name_low  #20 (line in Coconut source)
            high = _coconut_match_set_name_high  #20 (line in Coconut source)
            x = _coconut_match_set_name_x  #20 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #20 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((low, high), x)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #20 (line in Coconut source)
            return (min(low, x), max(high, x))  #21 (line in Coconut source)

    return reduce(  #20 (line in Coconut source)
        (((lambda _coconut_lambda_arg_0, x: ([((min(low, x), max(high, x))) for [low, high] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)),  #21 (line in Coconut source)
        xs,  #22 (line in Coconut source)
        (_math.inf, -_math.inf))  #23 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(minMax)  #15 (line in Coconut source)


def sort(xs: _coconut.typing.Iterable[T.Any]) -> Vector[T.Any]:  #27 (line in Coconut source)
    """
    sort :: Vector Double -> Vector Double
    """  #30 (line in Coconut source)
    return (  #31 (line in Coconut source)
        (tuple)(  #34 (line in Coconut source)
        (sorted)(xs)))  #33 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sort)  #27 (line in Coconut source)


gsort = sort  #38 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #41 (line in Coconut source)

def sortBy(cmp: _coconut.typing.Callable[[_coconut_typevar_A_0, _coconut_typevar_A_0], Ordering], xs: _coconut.typing.Sequence[_coconut_typevar_A_0]) -> Vector[_coconut_typevar_A_0]:  #41 (line in Coconut source)
    """
    sortBy :: Vector v e => Comparison e -> v e -> v e
    """  #44 (line in Coconut source)
    return (tuple)(_sortBy(cmp, xs))  #45 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sortBy)  #41 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #48 (line in Coconut source)

@_coconut_tco  #53 (line in Coconut source)
def partialSort(k: int, xs: _coconut.typing.Sequence[_coconut_typevar_A_1]) -> Vector[_coconut_typevar_A_1]:  #48 (line in Coconut source)
    """
    partialSort :: (Vector v e, Ord e) => Int -> v e -> v e
    -- so that the least k are at the start, in order (which are all of them,
    --  here)
    """  #53 (line in Coconut source)
    return _coconut_tail_call_of(sort)(xs)  #54 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(partialSort)  #48 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #57 (line in Coconut source)

def indexed(xs: _coconut.typing.Iterable[_coconut_typevar_A_2]) -> Vector[(_coconut.typing.Tuple[int, _coconut_typevar_A_2])]:  #57 (line in Coconut source)
    """
    indexed :: Vector v e => v e -> v (Int, e)
    """  #60 (line in Coconut source)
    return (  #61 (line in Coconut source)
        (tuple)(  #64 (line in Coconut source)
        (enumerate)(xs)))  #63 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(indexed)  #57 (line in Coconut source)


def indices(xs: _coconut.typing.Sequence[T.Any]) -> Vector[int]:  #68 (line in Coconut source)
    """
    indices :: Vector v a => v a -> v Int
    """  #71 (line in Coconut source)
    return (  #72 (line in Coconut source)
        (tuple)(  #76 (line in Coconut source)
        (range)(  #75 (line in Coconut source)
        (len)(xs))))  #74 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(indices)  #68 (line in Coconut source)


def nextHighestPowerOfTwo(n: int) -> int:  #80 (line in Coconut source)
    """
    nextHighestPowerOfTwo :: Int -> Int
    -- n itself, if it's one
    """  #84 (line in Coconut source)
    return 1 << max(0, n - 1).bit_length()  #85 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nextHighestPowerOfTwo)  #80 (line in Coconut source)


def square(x: float) -> float:  #88 (line in Coconut source)
    """
    square :: Double -> Double
    """  #91 (line in Coconut source)
    return x * x  #92 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(square)  #88 (line in Coconut source)


@_coconut_tco  #95 (line in Coconut source)
def for_(start: int, end: int, func: _coconut.typing.Callable[[int], T.Any]) -> T.Any:  #95 (line in Coconut source)
    """
    for :: Monad m => Int -> Int -> (Int -> m ()) -> m ()
    -- func's action for each number from start up to end, without it
    """  #99 (line in Coconut source)
    return _coconut_tail_call_of(mapM_)(func, range(start, end))  #100 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(for_)  #95 (line in Coconut source)


@_coconut_tco  #103 (line in Coconut source)
def rfor(start: int, end: int, func: _coconut.typing.Callable[[int], T.Any]) -> T.Any:  #103 (line in Coconut source)
    """
    rfor :: Monad m => Int -> Int -> (Int -> m ()) -> m ()
    -- for each number from start - 1 down to end
    """  #107 (line in Coconut source)
    return _coconut_tail_call_of(mapM_)(func, range(start - 1, end - 1, -1))  #108 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rfor)  #103 (line in Coconut source)


__all__ = [  #111 (line in Coconut source)
    "minMax",  #112 (line in Coconut source)
    "sort",  #113 (line in Coconut source)
    "gsort",  #114 (line in Coconut source)
    "sortBy",  #115 (line in Coconut source)
    "partialSort",  #116 (line in Coconut source)
    "indexed",  #117 (line in Coconut source)
    "indices",  #118 (line in Coconut source)
    "nextHighestPowerOfTwo",  #119 (line in Coconut source)
    "square",  #120 (line in Coconut source)
    "for_",  #121 (line in Coconut source)
    "rfor"]  #122 (line in Coconut source)
