#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x427b95cf

# Compiled with Coconut version 3.4.0-post_dev38
# This file was compiled from ../../../../prelude-source/System/Random/MWC/Distributions.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
System.Random.MWC.Distributions (the mwc-random package): random numbers that
aren't uniformly distributed, from any generator of System.Random.Stateful's or
System.Random.MWC's.

    runStateGen_(mkStdGen(42), gen => normal(0, 1, gen))      # in State
    createSystemRandom `bind` (gen => exponential(2, gen))    # in IO
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev38', '39', True)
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



import math as _math  #10 (line in Coconut source)
if TYPE_CHECKING:  #11 (line in Coconut source)
    import typing as T  #11 (line in Coconut source)
else:  #11 (line in Coconut source)
    try:  #11 (line in Coconut source)
        T = _coconut.typing  #11 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #11 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #11 (line in Coconut source)

from bisect import bisect_left as _bisect_left  #13 (line in Coconut source)

from prelude.base.classes import bind  #15 (line in Coconut source)
from prelude.base.foldable import mapM_  #16 (line in Coconut source)
from prelude.base.types import error  #17 (line in Coconut source)
from prelude.Data.Vector import Vector  #18 (line in Coconut source)
from prelude.Data.Vector.Mutable import MVector  #19 (line in Coconut source)
from prelude.Data.Vector.Mutable import freeze  #19 (line in Coconut source)
from prelude.Data.Vector.Mutable import write  #19 (line in Coconut source)
from prelude.Numeric.SpecFunctions import logFactorial  #20 (line in Coconut source)
from prelude.System.Random import genWord64  #21 (line in Coconut source)
from prelude.System.Random import randomR  #21 (line in Coconut source)
from prelude.System.Random import uniformShuffleList  #21 (line in Coconut source)
from prelude.System.Random.Stateful import modifyGen  #22 (line in Coconut source)


# Each one is a function of a pure generator, that gives a value and the next
#  generator, so that those that try again are loops, in any monad.


def _positive(g: T.Any) -> (_coconut.typing.Tuple[float, T.Any]):  #29 (line in Coconut source)
    """More than 0, and at most 1."""  #30 (line in Coconut source)
    _coconut_where_w_0, _coconut_where_g2_0 = genWord64(g)  #32 (line in Coconut source)


# The normal distribution, by the modified ziggurat algorithm (Doornik's), whose
#  128 blocks have the same area:

    return ((_coconut_where_w_0 + 1) / 2**64, _coconut_where_g2_0)  #31 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_positive)  #29 (line in Coconut source)


_tail_start = 3.442619855899  #38 (line in Coconut source)


def _blocks() -> Vector[float]:  #41 (line in Coconut source)
    _coconut_where_area_0, _coconut_where_f_0 = 9.91256303526217e-3, _math.exp(-0.5 * _tail_start**2)  #43 (line in Coconut source)

    @_coconut_match_params('1 _coconut_match_arg_0')  #45 (line in Coconut source)
    def _coconut_where_step_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  # pyright: ignore[reportRedeclaration]  #45 (line in Coconut source)
        _coconut_match_check_0 = False  #45 (line in Coconut source)
        if TYPE_CHECKING:  #45 (line in Coconut source)
            _coconut_match_set_name_b = _coconut_sentinel  #45 (line in Coconut source)
            _coconut_match_set_name_height = _coconut_sentinel  #45 (line in Coconut source)
            b = _coconut_sentinel  #45 (line in Coconut source)
            height = _coconut_sentinel  #45 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #45 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #45 (line in Coconut source)
        if _coconut_match_args_len == 1:  #45 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_args[0]  #45 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_0) == 2):  #45 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_match_temp_0[0]  #45 (line in Coconut source)
                _coconut_match_set_name_height = _coconut_match_temp_0[1]  #45 (line in Coconut source)
                if not _coconut_match_kwargs:  #45 (line in Coconut source)
                    _coconut_match_check_0 = True  #45 (line in Coconut source)
        if _coconut_match_check_0:  #45 (line in Coconut source)
            b = _coconut_match_set_name_b  #45 (line in Coconut source)
            height = _coconut_match_set_name_height  #45 (line in Coconut source)
        if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #45 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def step((b, height)) =\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #45 (line in Coconut source)
        if _coconut_match_check_0 is False:  #45 (line in Coconut source)
            raise _coconut_FunctionMatchError('def step((b, height)) =', _coconut_match_args, _coconut_match_kwargs)  #45 (line in Coconut source)

        _coconut_where_h_0 = _math.sqrt(-2 * _math.log(_coconut_where_area_0 / b + height))  #47 (line in Coconut source)

        return (_coconut_where_h_0, (_coconut_where_h_0, _math.exp(-0.5 * _coconut_where_h_0 * _coconut_where_h_0)))  #46 (line in Coconut source)

    if TYPE_CHECKING:  #45 (line in Coconut source)
        @_coconut_match_signature(_coconut_where_step_0)  # type: ignore  #45 (line in Coconut source)
        def _coconut_where_step_0(_coconut_match_arg_0: _coconut.typing.Any, /): ...  #45 (line in Coconut source)


    _coconut_where_edges_0 = _coconut_iter_getitem(unfold(_coconut_where_step_0, (_tail_start, _coconut_where_f_0)), _coconut.slice(None, 126))  #49 (line in Coconut source)


    return (_coconut_where_area_0 / _coconut_where_f_0, _tail_start, *_coconut_where_edges_0, 0.0)  #42 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_blocks)  #41 (line in Coconut source)


_edges = _blocks()  #52 (line in Coconut source)
_ratios = tuple(map((_coconut.operator.truediv), _edges[1:], _edges))  #53 (line in Coconut source)


@_coconut_tco  #56 (line in Coconut source)
def _standard(g: T.Any) -> (_coconut.typing.Tuple[float, T.Any]):  #56 (line in Coconut source)
    while True:  #56 (line in Coconut source)
        x, g2 = _positive(g)  #57 (line in Coconut source)
        w, g3 = genWord64(g2)  #58 (line in Coconut source)
        u, i = 2 * x - 1, w & 127  #59 (line in Coconut source)
        if abs(u) < _ratios[i]:  #60 (line in Coconut source)
            return (u * _edges[i], g3)  #61 (line in Coconut source)
        elif i == 0:  #62 (line in Coconut source)
            y, g4 = _standard_tail(g3)  #63 (line in Coconut source)
            return (_math.copysign(y, u), g4)  #64 (line in Coconut source)
# between the block and the curve
        z = u * _edges[i]  #66 (line in Coconut source)
        d = _math.exp(-0.5 * (_edges[i]**2 - z * z))  #67 (line in Coconut source)
        e = _math.exp(-0.5 * (_edges[i + 1]**2 - z * z))  #68 (line in Coconut source)
        c, g5 = _positive(g3)  #69 (line in Coconut source)
        if e + c * (d - e) < 1:  #70 (line in Coconut source)
            return (z, g5)  #70 (line in Coconut source)
        try:  #70 (line in Coconut source)
            _coconut_tre_check_0 = _standard is _coconut_recursive_func_0  #70 (line in Coconut source)
        except _coconut.NameError:  #70 (line in Coconut source)
            _coconut_tre_check_0 = False  #70 (line in Coconut source)
        if _coconut_tre_check_0:  #70 (line in Coconut source)
            (g,) = (g5,)  #70 (line in Coconut source)
            continue  #70 (line in Coconut source)
        else:  #70 (line in Coconut source)
            return _coconut_tail_call_of(_standard)(g5)  #70 (line in Coconut source)
        return None  #56 (line in Coconut source)


_coconut_recursive_func_0 = _standard  #56 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_standard)  #56 (line in Coconut source)


@_coconut_tco  #73 (line in Coconut source)
def _standard_tail(g: T.Any) -> (_coconut.typing.Tuple[float, T.Any]):  #73 (line in Coconut source)
    """More than _tail_start."""  #74 (line in Coconut source)
    while True:  #73 (line in Coconut source)
        u, g2 = _positive(g)  #75 (line in Coconut source)
        v, g3 = _positive(g2)  #76 (line in Coconut source)
        x = _math.log(u) / _tail_start  #77 (line in Coconut source)
        if -2 * _math.log(v) >= x * x:  #78 (line in Coconut source)
            return (_tail_start - x, g3)  #78 (line in Coconut source)
        try:  #78 (line in Coconut source)
            _coconut_tre_check_0 = _standard_tail is _coconut_recursive_func_1  #78 (line in Coconut source)
        except _coconut.NameError:  #78 (line in Coconut source)
            _coconut_tre_check_0 = False  #78 (line in Coconut source)
        if _coconut_tre_check_0:  #78 (line in Coconut source)
            (g,) = (g3,)  #78 (line in Coconut source)
            continue  #78 (line in Coconut source)
        else:  #78 (line in Coconut source)
            return _coconut_tail_call_of(_standard_tail)(g3)  #78 (line in Coconut source)
        return None  #73 (line in Coconut source)


_coconut_recursive_func_1 = _standard_tail  #73 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_standard_tail)  #73 (line in Coconut source)


@_coconut_tco  #81 (line in Coconut source)
def standard(gen: T.Any) -> T.Any:  #81 (line in Coconut source)
    """
    standard :: StatefulGen g m => g -> m Double
    -- a normally distributed number, with a mean of 0 and a standard deviation
    --  of 1
    """  #86 (line in Coconut source)
    return _coconut_tail_call_of(modifyGen)(gen, _standard)  #87 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(standard)  #81 (line in Coconut source)


@_coconut_tco  #90 (line in Coconut source)
def normal(m: float, s: float, gen: T.Any) -> T.Any:  #90 (line in Coconut source)
    """
    normal :: StatefulGen g m => Double -> Double -> g -> m Double
    -- with this mean and standard deviation
    """  #94 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #95 (line in Coconut source)
    def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #95 (line in Coconut source)
        _coconut_match_check_1 = False  #95 (line in Coconut source)
        if TYPE_CHECKING:  #95 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #95 (line in Coconut source)
            _coconut_match_set_name_g = _coconut_sentinel  #95 (line in Coconut source)
            x = _coconut_sentinel  #95 (line in Coconut source)
            g = _coconut_sentinel  #95 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #95 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #95 (line in Coconut source)
        if _coconut_match_args_len == 1:  #95 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_args[0]  #95 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_1) == 2):  #95 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_1[0]  #95 (line in Coconut source)
                _coconut_match_set_name_g = _coconut_match_temp_1[1]  #95 (line in Coconut source)
                if not _coconut_match_kwargs:  #95 (line in Coconut source)
                    _coconut_match_check_1 = True  #95 (line in Coconut source)
        if _coconut_match_check_1:  #95 (line in Coconut source)
            x = _coconut_match_set_name_x  #95 (line in Coconut source)
            g = _coconut_match_set_name_g  #95 (line in Coconut source)
        if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #95 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'modifyGen(gen, _standard ..> def ((x, g)) => (m + s * x, g))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #95 (line in Coconut source)
        if _coconut_match_check_1 is False:  #95 (line in Coconut source)
            raise _coconut_FunctionMatchError('modifyGen(gen, _standard ..> def ((x, g)) => (m + s * x, g))', _coconut_match_args, _coconut_match_kwargs)  #95 (line in Coconut source)
        return (m + s * x, g)  #95 (line in Coconut source)

    return _coconut_tail_call_of(modifyGen)(gen, _coconut_base_compose(_standard, (_coconut_lambda_0, 0, False)))  #95 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(normal)  #90 (line in Coconut source)


@_coconut_tco  #98 (line in Coconut source)
def exponential(rate: float, gen: T.Any) -> T.Any:  #98 (line in Coconut source)
    """
    exponential :: StatefulGen g m => Double -> g -> m Double
    -- with a mean of 1 / rate
    """  #102 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #103 (line in Coconut source)
    def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #103 (line in Coconut source)
        _coconut_match_check_2 = False  #103 (line in Coconut source)
        if TYPE_CHECKING:  #103 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #103 (line in Coconut source)
            _coconut_match_set_name_g = _coconut_sentinel  #103 (line in Coconut source)
            x = _coconut_sentinel  #103 (line in Coconut source)
            g = _coconut_sentinel  #103 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #103 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #103 (line in Coconut source)
        if _coconut_match_args_len == 1:  #103 (line in Coconut source)
            _coconut_match_temp_2 = _coconut_match_args[0]  #103 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list) or _coconut.isinstance(_coconut_match_temp_2, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_2) == 2):  #103 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_2[0]  #103 (line in Coconut source)
                _coconut_match_set_name_g = _coconut_match_temp_2[1]  #103 (line in Coconut source)
                if not _coconut_match_kwargs:  #103 (line in Coconut source)
                    _coconut_match_check_2 = True  #103 (line in Coconut source)
        if _coconut_match_check_2:  #103 (line in Coconut source)
            x = _coconut_match_set_name_x  #103 (line in Coconut source)
            g = _coconut_match_set_name_g  #103 (line in Coconut source)
        if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_2, _coconut.str_like_types)):  #103 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'modifyGen(gen, _positive ..> def ((x, g)) => (-_math.log(x) / rate, g))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #103 (line in Coconut source)
        if _coconut_match_check_2 is False:  #103 (line in Coconut source)
            raise _coconut_FunctionMatchError('modifyGen(gen, _positive ..> def ((x, g)) => (-_math.log(x) / rate, g))', _coconut_match_args, _coconut_match_kwargs)  #103 (line in Coconut source)
        return (-_math.log(x) / rate, g)  #103 (line in Coconut source)

    return _coconut_tail_call_of(modifyGen)(gen, _coconut_base_compose(_positive, (_coconut_lambda_1, 0, False)))  #103 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(exponential)  #98 (line in Coconut source)


@_coconut_tco  #106 (line in Coconut source)
def truncatedExp(rate: float, bounds: (_coconut.typing.Tuple[float, float]), gen: T.Any) -> T.Any:  #106 (line in Coconut source)
    """
    truncatedExp :: StatefulGen g m => Double -> (Double, Double) -> g -> m Double
    -- an exponentially distributed number that's between two bounds
    """  #110 (line in Coconut source)
    _coconut_where_a_0, _coconut_where_b_0 = bounds  #115 (line in Coconut source)


# The gamma distribution, by Marsaglia and Tsang's method:


    @_coconut_match_params('1 _coconut_match_arg_0')  #121 (line in Coconut source)
    def _coconut_lambda_2(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #121 (line in Coconut source)
        _coconut_match_check_3 = False  #121 (line in Coconut source)
        if TYPE_CHECKING:  #121 (line in Coconut source)
            _coconut_match_set_name_p = _coconut_sentinel  #121 (line in Coconut source)
            _coconut_match_set_name_g = _coconut_sentinel  #121 (line in Coconut source)
            p = _coconut_sentinel  #121 (line in Coconut source)
            g = _coconut_sentinel  #121 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #121 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #121 (line in Coconut source)
        if _coconut_match_args_len == 1:  #121 (line in Coconut source)
            _coconut_match_temp_3 = _coconut_match_args[0]  #121 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list) or _coconut.isinstance(_coconut_match_temp_3, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_3) == 2):  #121 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_3[0]  #121 (line in Coconut source)
                _coconut_match_set_name_g = _coconut_match_temp_3[1]  #121 (line in Coconut source)
                if not _coconut_match_kwargs:  #121 (line in Coconut source)
                    _coconut_match_check_3 = True  #121 (line in Coconut source)
        if _coconut_match_check_3:  #121 (line in Coconut source)
            p = _coconut_match_set_name_p  #121 (line in Coconut source)
            g = _coconut_match_set_name_g  #121 (line in Coconut source)
        if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_3, _coconut.str_like_types)):  #121 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'_positive ..> (def ((p, g)) => (a - _math.log((1 - p) + p * _math.exp(-rate * (b - a))) / rate, g)),\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #121 (line in Coconut source)
        if _coconut_match_check_3 is False:  #121 (line in Coconut source)
            raise _coconut_FunctionMatchError('_positive ..> (def ((p, g)) => (a - _math.log((1 - p) + p * _math.exp(-rate * (b - a))) / rate, g)),', _coconut_match_args, _coconut_match_kwargs)  #121 (line in Coconut source)
        return (_coconut_where_a_0 - _math.log((1 - p) + p * _math.exp(-rate * (_coconut_where_b_0 - _coconut_where_a_0))) / rate, g)  #121 (line in Coconut source)

    return _coconut_tail_call_of(modifyGen)(  #111 (line in Coconut source)
        gen,  #112 (line in Coconut source)
        _coconut_base_compose(_positive, ((_coconut_lambda_2), 0, False)))  #113 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(truncatedExp)  #106 (line in Coconut source)


@_coconut_tco  #121 (line in Coconut source)
def _gamma(a: float, g: T.Any) -> (_coconut.typing.Tuple[float, T.Any]):  #121 (line in Coconut source)
    while True:  #121 (line in Coconut source)
        a1 = (a + 1 if a < 1 else a) - 1 / 3  #122 (line in Coconut source)
        x, g2 = _standard(g)  #123 (line in Coconut source)
        u, g3 = _positive(g2)  #124 (line in Coconut source)
        v = (1 + x / _math.sqrt(9 * a1))**3  #125 (line in Coconut source)
        if (  #126 (line in Coconut source)
            v <= 0  #127 (line in Coconut source)
            or u > 1 - 0.0331 * x**4  #128 (line in Coconut source)
            and _math.log(u) > 0.5 * x * x + a1 * (1 - v + _math.log(v))):  #129 (line in Coconut source)
            try:  #131 (line in Coconut source)
                _coconut_tre_check_0 = _gamma is _coconut_recursive_func_2  #131 (line in Coconut source)
            except _coconut.NameError:  #131 (line in Coconut source)
                _coconut_tre_check_0 = False  #131 (line in Coconut source)
            if _coconut_tre_check_0:  #131 (line in Coconut source)
                (a, g,) = (a, g3,)  #131 (line in Coconut source)
                continue  #131 (line in Coconut source)
            else:  #131 (line in Coconut source)
                return _coconut_tail_call_of(_gamma)(a, g3)  #131 (line in Coconut source)

        elif a >= 1:  #132 (line in Coconut source)
            return (a1 * v, g3)  #133 (line in Coconut source)
        y, g4 = _positive(g3)  #134 (line in Coconut source)
        return (y**(1 / a) * a1 * v, g4)  #135 (line in Coconut source)
        return None  #121 (line in Coconut source)


_coconut_recursive_func_2 = _gamma  #121 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_gamma)  #121 (line in Coconut source)


@_coconut_tco  #138 (line in Coconut source)
def gamma(a: float, b: float, gen: T.Any) -> T.Any:  #138 (line in Coconut source)
    """
    gamma :: StatefulGen g m => Double -> Double -> g -> m Double
    -- with this shape and scale
    """  #142 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #143 (line in Coconut source)
    def _coconut_lambda_3(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #143 (line in Coconut source)
        _coconut_match_check_4 = False  #143 (line in Coconut source)
        if TYPE_CHECKING:  #143 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #143 (line in Coconut source)
            _coconut_match_set_name_g = _coconut_sentinel  #143 (line in Coconut source)
            x = _coconut_sentinel  #143 (line in Coconut source)
            g = _coconut_sentinel  #143 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #144 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #143 (line in Coconut source)
        if _coconut_match_args_len == 1:  #143 (line in Coconut source)
            _coconut_match_temp_4 = _coconut_match_args[0]  #143 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list) or _coconut.isinstance(_coconut_match_temp_4, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_4) == 2):  #143 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_4[0]  #143 (line in Coconut source)
                _coconut_match_set_name_g = _coconut_match_temp_4[1]  #143 (line in Coconut source)
                if not _coconut_match_kwargs:  #143 (line in Coconut source)
                    _coconut_match_check_4 = True  #143 (line in Coconut source)
        if _coconut_match_check_4:  #143 (line in Coconut source)
            x = _coconut_match_set_name_x  #143 (line in Coconut source)
            g = _coconut_match_set_name_g  #143 (line in Coconut source)
        if _coconut_match_check_4 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_4, _coconut.str_like_types)):  #143 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'modifyGen(gen, _gamma$(a) ..> def ((x, g)) => (b * x, g)) if a > 0\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #143 (line in Coconut source)
        if _coconut_match_check_4 is False:  #143 (line in Coconut source)
            raise _coconut_FunctionMatchError('modifyGen(gen, _gamma$(a) ..> def ((x, g)) => (b * x, g)) if a > 0', _coconut_match_args, _coconut_match_kwargs)  #143 (line in Coconut source)
        return (b * x, g)  #144 (line in Coconut source)

    if a > 0:  #144 (line in Coconut source)
        return _coconut_tail_call_of(modifyGen)(gen, _coconut_base_compose(_coconut_partial(_gamma, a), (_coconut_lambda_3, 0, False)))  #144 (line in Coconut source)
    return _coconut_tail_call_of(error)("gamma: negative alpha parameter")  #145 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(gamma)  #138 (line in Coconut source)


@_coconut_tco  #149 (line in Coconut source)
def chiSquare(n: int, gen: T.Any) -> T.Any:  #149 (line in Coconut source)
    """
    chiSquare :: StatefulGen g m => Int -> g -> m Double
    -- with n degrees of freedom
    """  #153 (line in Coconut source)
    if n > 0:  #156 (line in Coconut source)
        return _coconut_tail_call_of(gamma)(0.5 * n, 2, gen)  #155 (line in Coconut source)
    return _coconut_tail_call_of(error)("chiSquare: number of degrees of freedom must be positive")  #157 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(chiSquare)  #149 (line in Coconut source)


def _dirichlet(weights: _coconut.typing.Iterable[float], g: T.Any) -> (_coconut.typing.Tuple[T.List[float], T.Any]):  #161 (line in Coconut source)
    """Numbers that add up to 1."""  #162 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0, a')  #163 (line in Coconut source)
    def _coconut_where_draw_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  # pyright: ignore[reportRedeclaration]  #163 (line in Coconut source)
        _coconut_match_check_5 = False  #164 (line in Coconut source)
        if TYPE_CHECKING:  #164 (line in Coconut source)
            _coconut_match_set_name_xs = _coconut_sentinel  #164 (line in Coconut source)
            _coconut_match_set_name_g1 = _coconut_sentinel  #164 (line in Coconut source)
            _coconut_match_set_name_a = _coconut_sentinel  #164 (line in Coconut source)
            xs = _coconut_sentinel  #164 (line in Coconut source)
            g1 = _coconut_sentinel  #164 (line in Coconut source)
            a = _coconut_sentinel  #164 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #164 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #164 (line in Coconut source)
        if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("a" in _coconut_match_kwargs)):  #164 (line in Coconut source)
            _coconut_match_temp_5 = _coconut_match_args[0]  #164 (line in Coconut source)
            _coconut_match_temp_6 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("a")  #164 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list) or _coconut.isinstance(_coconut_match_temp_5, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_5) == 2):  #164 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_match_temp_5[0]  #164 (line in Coconut source)
                _coconut_match_set_name_g1 = _coconut_match_temp_5[1]  #164 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_match_temp_6  #164 (line in Coconut source)
                if not _coconut_match_kwargs:  #164 (line in Coconut source)
                    _coconut_match_check_5 = True  #164 (line in Coconut source)
        if _coconut_match_check_5:  #164 (line in Coconut source)
            xs = _coconut_match_set_name_xs  #164 (line in Coconut source)
            g1 = _coconut_match_set_name_g1  #164 (line in Coconut source)
            a = _coconut_match_set_name_a  #164 (line in Coconut source)
        if _coconut_match_check_5 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_5, _coconut.str_like_types)):  #164 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def draw((xs, g1), a) =\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #164 (line in Coconut source)
        if _coconut_match_check_5 is False:  #164 (line in Coconut source)
            raise _coconut_FunctionMatchError('def draw((xs, g1), a) =', _coconut_match_args, _coconut_match_kwargs)  #164 (line in Coconut source)

        _coconut_where_x_0, _coconut_where_new_g_0 = _gamma(a, g1)  #166 (line in Coconut source)

        return ([*xs, _coconut_where_x_0], _coconut_where_new_g_0)  #165 (line in Coconut source)

    if TYPE_CHECKING:  #164 (line in Coconut source)
        @_coconut_match_signature(_coconut_where_draw_0)  # type: ignore  #164 (line in Coconut source)
        def _coconut_where_draw_0(_coconut_match_arg_0: _coconut.typing.Any, /, a: _coconut.typing.Any): ...  #164 (line in Coconut source)


    _coconut_where_xs_0, _coconut_where_g2_1 = reduce(_coconut_where_draw_0, weights, ([], g))  #168 (line in Coconut source)
    _coconut_where_total_0 = sum(_coconut_where_xs_0)  #169 (line in Coconut source)


    return ([x / _coconut_where_total_0 for x in _coconut_where_xs_0], _coconut_where_g2_1)  #163 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_dirichlet)  #161 (line in Coconut source)


@_coconut_tco  #172 (line in Coconut source)
def beta(a: float, b: float, gen: T.Any) -> T.Any:  #172 (line in Coconut source)
    """
    beta :: StatefulGen g m => Double -> Double -> g -> m Double
    """  #175 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #176 (line in Coconut source)
    def _coconut_lambda_4(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #176 (line in Coconut source)
        _coconut_match_check_6 = False  #176 (line in Coconut source)
        if TYPE_CHECKING:  #176 (line in Coconut source)
            _coconut_match_set_name_xs = _coconut_sentinel  #176 (line in Coconut source)
            _coconut_match_set_name_g = _coconut_sentinel  #176 (line in Coconut source)
            xs = _coconut_sentinel  #176 (line in Coconut source)
            g = _coconut_sentinel  #176 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #176 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #176 (line in Coconut source)
        if _coconut_match_args_len == 1:  #176 (line in Coconut source)
            _coconut_match_temp_7 = _coconut_match_args[0]  #176 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list) or _coconut.isinstance(_coconut_match_temp_7, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_7) == 2):  #176 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_match_temp_7[0]  #176 (line in Coconut source)
                _coconut_match_set_name_g = _coconut_match_temp_7[1]  #176 (line in Coconut source)
                if not _coconut_match_kwargs:  #176 (line in Coconut source)
                    _coconut_match_check_6 = True  #176 (line in Coconut source)
        if _coconut_match_check_6:  #176 (line in Coconut source)
            xs = _coconut_match_set_name_xs  #176 (line in Coconut source)
            g = _coconut_match_set_name_g  #176 (line in Coconut source)
        if _coconut_match_check_6 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_7, _coconut.str_like_types)):  #176 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'modifyGen(gen, _dirichlet$((a, b)) ..> def ((xs, g)) => (xs[0], g))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #176 (line in Coconut source)
        if _coconut_match_check_6 is False:  #176 (line in Coconut source)
            raise _coconut_FunctionMatchError('modifyGen(gen, _dirichlet$((a, b)) ..> def ((xs, g)) => (xs[0], g))', _coconut_match_args, _coconut_match_kwargs)  #176 (line in Coconut source)
        return (xs[0], g)  #176 (line in Coconut source)

    return _coconut_tail_call_of(modifyGen)(gen, _coconut_base_compose(_coconut_partial(_dirichlet, (a, b)), (_coconut_lambda_4, 0, False)))  #176 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(beta)  #172 (line in Coconut source)


@_coconut_tco  #179 (line in Coconut source)
def dirichlet(weights: T.Any, gen: T.Any) -> T.Any:  #179 (line in Coconut source)
    """
    dirichlet :: (StatefulGen g m, Traversable t) => t Double -> g -> m (t Double)
    -- numbers from 0 to 1 that add up to 1, given a sequence of parameters
    """  #183 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #184 (line in Coconut source)
    def _coconut_lambda_5(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #184 (line in Coconut source)
        _coconut_match_check_7 = False  #184 (line in Coconut source)
        if TYPE_CHECKING:  #184 (line in Coconut source)
            _coconut_match_set_name_xs = _coconut_sentinel  #184 (line in Coconut source)
            _coconut_match_set_name_g = _coconut_sentinel  #184 (line in Coconut source)
            xs = _coconut_sentinel  #184 (line in Coconut source)
            g = _coconut_sentinel  #184 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #184 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #184 (line in Coconut source)
        if _coconut_match_args_len == 1:  #184 (line in Coconut source)
            _coconut_match_temp_8 = _coconut_match_args[0]  #184 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_8, _coconut.list) or _coconut.isinstance(_coconut_match_temp_8, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_8) == 2):  #184 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_match_temp_8[0]  #184 (line in Coconut source)
                _coconut_match_set_name_g = _coconut_match_temp_8[1]  #184 (line in Coconut source)
                if not _coconut_match_kwargs:  #184 (line in Coconut source)
                    _coconut_match_check_7 = True  #184 (line in Coconut source)
        if _coconut_match_check_7:  #184 (line in Coconut source)
            xs = _coconut_match_set_name_xs  #184 (line in Coconut source)
            g = _coconut_match_set_name_g  #184 (line in Coconut source)
        if _coconut_match_check_7 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_8, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_8, _coconut.str_like_types)):  #184 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'modifyGen(gen, _dirichlet$(weights) ..> def ((xs, g)) => (type(weights)(xs), g))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #184 (line in Coconut source)
        if _coconut_match_check_7 is False:  #184 (line in Coconut source)
            raise _coconut_FunctionMatchError('modifyGen(gen, _dirichlet$(weights) ..> def ((xs, g)) => (type(weights)(xs), g))', _coconut_match_args, _coconut_match_kwargs)  #184 (line in Coconut source)
        return (type(weights)(xs), g)  #184 (line in Coconut source)

    return _coconut_tail_call_of(modifyGen)(gen, _coconut_base_compose(_coconut_partial(_dirichlet, weights), (_coconut_lambda_5, 0, False)))  #184 (line in Coconut source)


# Discrete distributions:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dirichlet)  #179 (line in Coconut source)


@_coconut_tco  #190 (line in Coconut source)
def bernoulli(p: float, gen: T.Any) -> T.Any:  #190 (line in Coconut source)
    """
    bernoulli :: StatefulGen g m => Double -> g -> m Bool
    -- True with probability p
    """  #194 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #195 (line in Coconut source)
    def _coconut_lambda_6(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #195 (line in Coconut source)
        _coconut_match_check_8 = False  #195 (line in Coconut source)
        if TYPE_CHECKING:  #195 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #195 (line in Coconut source)
            _coconut_match_set_name_g = _coconut_sentinel  #195 (line in Coconut source)
            x = _coconut_sentinel  #195 (line in Coconut source)
            g = _coconut_sentinel  #195 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #195 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #195 (line in Coconut source)
        if _coconut_match_args_len == 1:  #195 (line in Coconut source)
            _coconut_match_temp_9 = _coconut_match_args[0]  #195 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_9, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_9, _coconut.list) or _coconut.isinstance(_coconut_match_temp_9, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_9) == 2):  #195 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_9[0]  #195 (line in Coconut source)
                _coconut_match_set_name_g = _coconut_match_temp_9[1]  #195 (line in Coconut source)
                if not _coconut_match_kwargs:  #195 (line in Coconut source)
                    _coconut_match_check_8 = True  #195 (line in Coconut source)
        if _coconut_match_check_8:  #195 (line in Coconut source)
            x = _coconut_match_set_name_x  #195 (line in Coconut source)
            g = _coconut_match_set_name_g  #195 (line in Coconut source)
        if _coconut_match_check_8 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_9, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_9, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_9, _coconut.str_like_types)):  #195 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'modifyGen(gen, _positive ..> def ((x, g)) => (x < p, g))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #195 (line in Coconut source)
        if _coconut_match_check_8 is False:  #195 (line in Coconut source)
            raise _coconut_FunctionMatchError('modifyGen(gen, _positive ..> def ((x, g)) => (x < p, g))', _coconut_match_args, _coconut_match_kwargs)  #195 (line in Coconut source)
        return (x < p, g)  #195 (line in Coconut source)

    return _coconut_tail_call_of(modifyGen)(gen, _coconut_base_compose(_positive, (_coconut_lambda_6, 0, False)))  #195 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bernoulli)  #190 (line in Coconut source)


@_coconut_tco  #198 (line in Coconut source)
def geometric0(p: float, gen: T.Any) -> T.Any:  #198 (line in Coconut source)
    """
    geometric0 :: StatefulGen g m => Double -> g -> m Int
    -- how many trials fail before one succeeds
    """  #202 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #203 (line in Coconut source)
    def _coconut_lambda_7(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #203 (line in Coconut source)
        _coconut_match_check_9 = False  #203 (line in Coconut source)
        if TYPE_CHECKING:  #203 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #203 (line in Coconut source)
            _coconut_match_set_name_g = _coconut_sentinel  #203 (line in Coconut source)
            x = _coconut_sentinel  #203 (line in Coconut source)
            g = _coconut_sentinel  #203 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #207 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #203 (line in Coconut source)
        if _coconut_match_args_len == 1:  #203 (line in Coconut source)
            _coconut_match_temp_10 = _coconut_match_args[0]  #203 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_10, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_10, _coconut.list) or _coconut.isinstance(_coconut_match_temp_10, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_10) == 2):  #203 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_10[0]  #203 (line in Coconut source)
                _coconut_match_set_name_g = _coconut_match_temp_10[1]  #203 (line in Coconut source)
                if not _coconut_match_kwargs:  #203 (line in Coconut source)
                    _coconut_match_check_9 = True  #203 (line in Coconut source)
        if _coconut_match_check_9:  #203 (line in Coconut source)
            x = _coconut_match_set_name_x  #203 (line in Coconut source)
            g = _coconut_match_set_name_g  #203 (line in Coconut source)
        if _coconut_match_check_9 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_10, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_10, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_10, _coconut.str_like_types)):  #203 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'_positive ..> (def ((x, g)) => (_math.floor(_math.log(x) / _math.log1p(-p)) if p < 1 else 0, g)),\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #203 (line in Coconut source)
        if _coconut_match_check_9 is False:  #203 (line in Coconut source)
            raise _coconut_FunctionMatchError('_positive ..> (def ((x, g)) => (_math.floor(_math.log(x) / _math.log1p(-p)) if p < 1 else 0, g)),', _coconut_match_args, _coconut_match_kwargs)  #203 (line in Coconut source)
        return (_math.floor(_math.log(x) / _math.log1p(-p)) if p < 1 else 0, g)  #207 (line in Coconut source)

    if not 0 < p <= 1:  #204 (line in Coconut source)
        return _coconut_tail_call_of(error)("geometric0: probability out of [0,1] range")  #204 (line in Coconut source)
    return _coconut_tail_call_of(modifyGen)(  #205 (line in Coconut source)
            gen,  #206 (line in Coconut source)
            _coconut_base_compose(_positive, ((_coconut_lambda_7), 0, False)))  #207 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(geometric0)  #198 (line in Coconut source)


def geometric1(p: float, gen: T.Any) -> T.Any:  #212 (line in Coconut source)
    """
    geometric1 :: StatefulGen g m => Double -> g -> m Int
    -- how many trials it takes until one succeeds
    """  #216 (line in Coconut source)
    return (fmap)((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), geometric0(p, gen))  #217 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(geometric1)  #212 (line in Coconut source)


@_coconut_tco  #220 (line in Coconut source)
def categorical(weights: _coconut.typing.Sequence[float], gen: T.Any) -> T.Any:  #220 (line in Coconut source)
    """
    categorical :: (StatefulGen g m, Vector v Double) => v Double -> g -> m Int
    -- an index, with a probability in proportion to its weight
    """  #224 (line in Coconut source)
    _coconut_where_sums_0 = (list)(scan((_coconut.operator.add), weights))  #229 (line in Coconut source)


    @_coconut_match_params('1 _coconut_match_arg_0')  #232 (line in Coconut source)
    def _coconut_lambda_8(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #232 (line in Coconut source)
        _coconut_match_check_10 = False  #232 (line in Coconut source)
        if TYPE_CHECKING:  #232 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #232 (line in Coconut source)
            _coconut_match_set_name_g = _coconut_sentinel  #232 (line in Coconut source)
            x = _coconut_sentinel  #232 (line in Coconut source)
            g = _coconut_sentinel  #232 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #232 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #232 (line in Coconut source)
        if _coconut_match_args_len == 1:  #232 (line in Coconut source)
            _coconut_match_temp_11 = _coconut_match_args[0]  #232 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_11, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_11, _coconut.list) or _coconut.isinstance(_coconut_match_temp_11, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_11) == 2):  #232 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_11[0]  #232 (line in Coconut source)
                _coconut_match_set_name_g = _coconut_match_temp_11[1]  #232 (line in Coconut source)
                if not _coconut_match_kwargs:  #232 (line in Coconut source)
                    _coconut_match_check_10 = True  #232 (line in Coconut source)
        if _coconut_match_check_10:  #232 (line in Coconut source)
            x = _coconut_match_set_name_x  #232 (line in Coconut source)
            g = _coconut_match_set_name_g  #232 (line in Coconut source)
        if _coconut_match_check_10 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_11, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_11, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_11, _coconut.str_like_types)):  #232 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'modifyGen(gen, _positive ..> def ((x, g)) => (_bisect_left(sums, x * sums[-1]), g)) if weights\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #232 (line in Coconut source)
        if _coconut_match_check_10 is False:  #232 (line in Coconut source)
            raise _coconut_FunctionMatchError('modifyGen(gen, _positive ..> def ((x, g)) => (_bisect_left(sums, x * sums[-1]), g)) if weights', _coconut_match_args, _coconut_match_kwargs)  #232 (line in Coconut source)
        return (_bisect_left(_coconut_where_sums_0, x * _coconut_where_sums_0[-1]), g)  #232 (line in Coconut source)

    if weights:  #226 (line in Coconut source)
        return _coconut_tail_call_of(modifyGen)(gen, _coconut_base_compose(_positive, (_coconut_lambda_8, 0, False)))  #226 (line in Coconut source)
    return _coconut_tail_call_of(error)("categorical: empty weights!")  #227 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(categorical)  #220 (line in Coconut source)


@_coconut_tco  #232 (line in Coconut source)
def logCategorical(weights: _coconut.typing.Sequence[float], gen: T.Any) -> T.Any:  #232 (line in Coconut source)
    """
    logCategorical :: (StatefulGen g m, Vector v Double) => v Double -> g -> m Int
    -- given the logarithms of the weights
    """  #236 (line in Coconut source)
    if weights:  #238 (line in Coconut source)
        return _coconut_tail_call_of(categorical)([_math.exp(w - max(weights)) for w in weights], gen)  #238 (line in Coconut source)
    return _coconut_tail_call_of(error)("logCategorical: empty weights!")  #239 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(logCategorical)  #232 (line in Coconut source)


@_coconut_tco  #243 (line in Coconut source)
def binomial(n: int, p: float, gen: T.Any) -> T.Any:  #243 (line in Coconut source)
    """
    binomial :: StatefulGen g m => Int -> Double -> g -> m Int
    -- how many of n trials succeed
    """  #247 (line in Coconut source)
    _coconut_where_draw_1 = lambda q, g: (  #254 (line in Coconut source)
        _binomial_by_inversion if n * q < 10 else _binomial_by_rejection  #255 (line in Coconut source)
        )(n, q, g)  #256 (line in Coconut source)


    @_coconut_match_params('1 _coconut_match_arg_0')  #259 (line in Coconut source)
    def _coconut_lambda_9(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #259 (line in Coconut source)
        _coconut_match_check_11 = False  #259 (line in Coconut source)
        if TYPE_CHECKING:  #259 (line in Coconut source)
            _coconut_match_set_name_k = _coconut_sentinel  #259 (line in Coconut source)
            _coconut_match_set_name_g = _coconut_sentinel  #259 (line in Coconut source)
            k = _coconut_sentinel  #259 (line in Coconut source)
            g = _coconut_sentinel  #259 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #259 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #259 (line in Coconut source)
        if _coconut_match_args_len == 1:  #259 (line in Coconut source)
            _coconut_match_temp_12 = _coconut_match_args[0]  #259 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_12, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_12, _coconut.list) or _coconut.isinstance(_coconut_match_temp_12, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_12) == 2):  #259 (line in Coconut source)
                _coconut_match_set_name_k = _coconut_match_temp_12[0]  #259 (line in Coconut source)
                _coconut_match_set_name_g = _coconut_match_temp_12[1]  #259 (line in Coconut source)
                if not _coconut_match_kwargs:  #259 (line in Coconut source)
                    _coconut_match_check_11 = True  #259 (line in Coconut source)
        if _coconut_match_check_11:  #259 (line in Coconut source)
            k = _coconut_match_set_name_k  #259 (line in Coconut source)
            g = _coconut_match_set_name_g  #259 (line in Coconut source)
        if _coconut_match_check_11 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_12, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_12, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_12, _coconut.str_like_types)):  #259 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'else modifyGen(gen, draw$(1 - p) ..> def ((k, g)) => (n - k, g))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #259 (line in Coconut source)
        if _coconut_match_check_11 is False:  #259 (line in Coconut source)
            raise _coconut_FunctionMatchError('else modifyGen(gen, draw$(1 - p) ..> def ((k, g)) => (n - k, g))', _coconut_match_args, _coconut_match_kwargs)  #259 (line in Coconut source)
        return (n - k, g)  #259 (line in Coconut source)

    if n <= 0:  #249 (line in Coconut source)
        return _coconut_tail_call_of(error)("binomial: number of trials must be positive")  #249 (line in Coconut source)
    if not 0 <= p <= 1:  #250 (line in Coconut source)
        return _coconut_tail_call_of(error)("binomial: probability must be >= 0 and <= 1")  #250 (line in Coconut source)
    if p <= 0.5:  #251 (line in Coconut source)
        return _coconut_tail_call_of(modifyGen)(gen, _coconut_partial(_coconut_where_draw_1, p))  #251 (line in Coconut source)
    return _coconut_tail_call_of(modifyGen)(gen, _coconut_base_compose(_coconut_partial(_coconut_where_draw_1, 1 - p), (_coconut_lambda_9, 0, False)))  #252 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(binomial)  #243 (line in Coconut source)


def _binomial_by_inversion(n: int, p: float, g: T.Any) -> (_coconut.typing.Tuple[int, T.Any]):  #259 (line in Coconut source)
    _coconut_where_u_0, _coconut_where_g2_2 = _positive(g)  #261 (line in Coconut source)


    return (_invert(n, p, _coconut_where_u_0, (1 - p)**n, 0), _coconut_where_g2_2)  #260 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_binomial_by_inversion)  #259 (line in Coconut source)


@_coconut_tco  #264 (line in Coconut source)
def _invert(n: int, p: float, u: float, height: float, k: int) -> int:  #264 (line in Coconut source)
    """The least k whose cumulative probability is at least u, given k's probability."""  #265 (line in Coconut source)
    while True:  #264 (line in Coconut source)
        if u <= height or k == n:  #266 (line in Coconut source)
            return k  #267 (line in Coconut source)
        try:  #268 (line in Coconut source)
            _coconut_tre_check_0 = _invert is _coconut_recursive_func_3  #268 (line in Coconut source)
        except _coconut.NameError:  #268 (line in Coconut source)
            _coconut_tre_check_0 = False  #268 (line in Coconut source)
        if _coconut_tre_check_0:  #268 (line in Coconut source)
            (n, p, u, height, k,) = (n, p, u - height, height * ((n - k) * p / ((k + 1) * (1 - p))), k + 1,)  #268 (line in Coconut source)
            continue  #268 (line in Coconut source)
        else:  #268 (line in Coconut source)
            return _coconut_tail_call_of(_invert)(n, p, u - height, height * ((n - k) * p / ((k + 1) * (1 - p))), k + 1)  #268 (line in Coconut source)
        return None  #264 (line in Coconut source)


_coconut_recursive_func_3 = _invert  #264 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_invert)  #264 (line in Coconut source)


@_coconut_tco  #271 (line in Coconut source)
def _binomial_by_rejection(n: int, p: float, g: T.Any) -> (_coconut.typing.Tuple[int, T.Any]):  #271 (line in Coconut source)
    """Kachitvichyanukul and Schmeiser's BTPE: under a triangle, two parallelograms, and two tails."""  #272 (line in Coconut source)
    q = 1 - p  #273 (line in Coconut source)
    np = n * p  #274 (line in Coconut source)
    mode = _math.floor(np + p)  #275 (line in Coconut source)
    middle = mode + 0.5  #276 (line in Coconut source)
    p1 = _math.floor(2.195 * _math.sqrt(np * q) - 4.6 * q) + 0.5  #277 (line in Coconut source)
    left, right = middle - p1, middle + p1  #278 (line in Coconut source)
    c = 0.134 + 20.5 / (15.3 + mode)  #279 (line in Coconut source)
    p2 = p1 * (1 + 2 * c)  #280 (line in Coconut source)
    a_left = (np + p - left) / (np + p - left * p)  #281 (line in Coconut source)
    a_right = (right - (np + p)) / (right * q)  #282 (line in Coconut source)
    rate_left, rate_right = a_left * (1 + 0.5 * a_left), a_right * (1 + 0.5 * a_right)  #283 (line in Coconut source)
    p3 = p2 + c / rate_left  #284 (line in Coconut source)
    p4 = p3 + c / rate_right  #285 (line in Coconut source)
    peak = logFactorial(mode) + logFactorial(n - mode)  #286 (line in Coconut source)

    @_coconut_tco  #288 (line in Coconut source)
    def attempt(g1: T.Any) -> (_coconut.typing.Tuple[int, T.Any]):  #288 (line in Coconut source)
        while True:  #288 (line in Coconut source)
            u, g2 = randomR((0.0, p4), g1)  #289 (line in Coconut source)
            v, g3 = _positive(g2)  #290 (line in Coconut source)
            if u <= p1:  #291 (line in Coconut source)
                return (_math.floor(middle - p1 * v + u), g3)  #292 (line in Coconut source)
            x = (  #293 (line in Coconut source)
                left + (u - p1) / c if u <= p2  #294 (line in Coconut source)
                else left + _math.log(v) / rate_left if u <= p3  #295 (line in Coconut source)
                else right - _math.log(v) / rate_right)  #296 (line in Coconut source)
            w = (  #298 (line in Coconut source)
                v * c + 1 - abs(x - middle) / p1 if u <= p2  #299 (line in Coconut source)
                else v * (u - p2) * rate_left if u <= p3  #300 (line in Coconut source)
                else v * (u - p3) * rate_right)  #301 (line in Coconut source)
            k = _math.floor(x)  #303 (line in Coconut source)
            if (  #304 (line in Coconut source)
                0 <= k <= n and 0 < w and (w <= 1 or u > p2)  #305 (line in Coconut source)
                and _math.log(w) <= peak - logFactorial(k) - logFactorial(n - k) + (  #306 (line in Coconut source)
                    k - mode  #307 (line in Coconut source)
                ) * _math.log(p / q)):  #308 (line in Coconut source)
                return (k, g3)  #310 (line in Coconut source)
            try:  #311 (line in Coconut source)
                _coconut_tre_check_0 = attempt is _coconut_recursive_func_4  #311 (line in Coconut source)
            except _coconut.NameError:  #311 (line in Coconut source)
                _coconut_tre_check_0 = False  #311 (line in Coconut source)
            if _coconut_tre_check_0:  #311 (line in Coconut source)
                (g1,) = (g3,)  #311 (line in Coconut source)
                continue  #311 (line in Coconut source)
            else:  #311 (line in Coconut source)
                return _coconut_tail_call_of(attempt)(g3)  #311 (line in Coconut source)
            return None  #288 (line in Coconut source)

    _coconut_recursive_func_4 = attempt  #288 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(attempt, None, lambda: {"T": lambda: T, "_coconut": lambda: _coconut, "int": lambda: int})  #288 (line in Coconut source)


    return _coconut_tail_call_of(attempt)(g)  #313 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_binomial_by_rejection)  #271 (line in Coconut source)


@_coconut_tco  #316 (line in Coconut source)
def poisson(rate: float, gen: T.Any) -> T.Any:  #316 (line in Coconut source)
    """
    poisson :: StatefulGen g m => Double -> g -> m Int
    -- with this mean
    """  #320 (line in Coconut source)
    if not rate >= 0:  #322 (line in Coconut source)
        return _coconut_tail_call_of(error)("poisson: negative lambda")  #322 (line in Coconut source)
    return _coconut_tail_call_of(modifyGen)(  #323 (line in Coconut source)
            gen, _coconut_partial((_poisson_by_inversion if rate < 10 else _poisson_by_rejection), rate))  #324 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(poisson)  #316 (line in Coconut source)


def _poisson_by_inversion(rate: float, g: T.Any) -> (_coconut.typing.Tuple[int, T.Any]):  #329 (line in Coconut source)
    _coconut_where_u_1, _coconut_where_g2_3 = _positive(g)  #331 (line in Coconut source)


    return (_invert_poisson(rate, _coconut_where_u_1, _math.exp(-rate), 0), _coconut_where_g2_3)  #330 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_poisson_by_inversion)  #329 (line in Coconut source)


@_coconut_tco  #334 (line in Coconut source)
def _invert_poisson(rate: float, u: float, height: float, k: int) -> int:  #334 (line in Coconut source)
    while True:  #334 (line in Coconut source)
        if u <= height or height == 0:  #335 (line in Coconut source)
            return k  #336 (line in Coconut source)
        try:  #337 (line in Coconut source)
            _coconut_tre_check_0 = _invert_poisson is _coconut_recursive_func_5  #337 (line in Coconut source)
        except _coconut.NameError:  #337 (line in Coconut source)
            _coconut_tre_check_0 = False  #337 (line in Coconut source)
        if _coconut_tre_check_0:  #337 (line in Coconut source)
            (rate, u, height, k,) = (rate, u - height, height * rate / (k + 1), k + 1,)  #337 (line in Coconut source)
            continue  #337 (line in Coconut source)
        else:  #337 (line in Coconut source)
            return _coconut_tail_call_of(_invert_poisson)(rate, u - height, height * rate / (k + 1), k + 1)  #337 (line in Coconut source)
        return None  #334 (line in Coconut source)


_coconut_recursive_func_5 = _invert_poisson  #334 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_invert_poisson)  #334 (line in Coconut source)


@_coconut_tco  #340 (line in Coconut source)
def _poisson_by_rejection(rate: float, g: T.Any) -> (_coconut.typing.Tuple[int, T.Any]):  #340 (line in Coconut source)
    """Hörmann's PTRS."""  #341 (line in Coconut source)
    while True:  #340 (line in Coconut source)
        b = 0.931 + 2.53 * _math.sqrt(rate)  #342 (line in Coconut source)
        a = 0.02483 * b - 0.059  #343 (line in Coconut source)
        u, g2 = _positive(g)  #344 (line in Coconut source)
        v, g3 = _positive(g2)  #345 (line in Coconut source)
        x = u - 0.5  #346 (line in Coconut source)
        edge = max(0.5 - abs(x), 1e-300)  #347 (line in Coconut source)
        k = _math.floor((2 * a / edge + b) * x + rate + 0.43)  #348 (line in Coconut source)
        surely = edge >= 0.07 and v <= 0.9277 - 3.6224 / (b - 2)  #349 (line in Coconut source)
        height = _math.log(v * (1.1239 + 1.1328 / (b - 3.4)) / (a / (edge * edge) + b))  #350 (line in Coconut source)
        if (  #351 (line in Coconut source)
            surely  #352 (line in Coconut source)
            or k >= 0  #353 (line in Coconut source)
            and (edge >= 0.013 or v <= edge)  #354 (line in Coconut source)
            and height <= k * _math.log(rate) - rate - logFactorial(k)):  #355 (line in Coconut source)
            return (k, g3)  #357 (line in Coconut source)
        try:  #358 (line in Coconut source)
            _coconut_tre_check_0 = _poisson_by_rejection is _coconut_recursive_func_6  #358 (line in Coconut source)
        except _coconut.NameError:  #358 (line in Coconut source)
            _coconut_tre_check_0 = False  #358 (line in Coconut source)
        if _coconut_tre_check_0:  #358 (line in Coconut source)
            (rate, g,) = (rate, g3,)  #358 (line in Coconut source)
            continue  #358 (line in Coconut source)
        else:  #358 (line in Coconut source)
            return _coconut_tail_call_of(_poisson_by_rejection)(rate, g3)  #358 (line in Coconut source)
        return None  #340 (line in Coconut source)





_coconut_recursive_func_6 = _poisson_by_rejection  #340 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_poisson_by_rejection)  #340 (line in Coconut source)


@_coconut_tco  #364 (line in Coconut source)
def uniformShuffle(xs: _coconut.typing.Iterable[T.Any], gen: T.Any) -> T.Any:  #364 (line in Coconut source)
    """
    uniformShuffle :: (StatefulGen g m, PrimMonad m, Vector v a) => v a -> g -> m (v a)
    """  #367 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #368 (line in Coconut source)
    def _coconut_lambda_10(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #368 (line in Coconut source)
        _coconut_match_check_12 = False  #368 (line in Coconut source)
        if TYPE_CHECKING:  #368 (line in Coconut source)
            _coconut_match_set_name_ys = _coconut_sentinel  #368 (line in Coconut source)
            _coconut_match_set_name_g = _coconut_sentinel  #368 (line in Coconut source)
            ys = _coconut_sentinel  #368 (line in Coconut source)
            g = _coconut_sentinel  #368 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #368 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #368 (line in Coconut source)
        if _coconut_match_args_len == 1:  #368 (line in Coconut source)
            _coconut_match_temp_13 = _coconut_match_args[0]  #368 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_13, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_13, _coconut.list) or _coconut.isinstance(_coconut_match_temp_13, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_13) == 2):  #368 (line in Coconut source)
                _coconut_match_set_name_ys = _coconut_match_temp_13[0]  #368 (line in Coconut source)
                _coconut_match_set_name_g = _coconut_match_temp_13[1]  #368 (line in Coconut source)
                if not _coconut_match_kwargs:  #368 (line in Coconut source)
                    _coconut_match_check_12 = True  #368 (line in Coconut source)
        if _coconut_match_check_12:  #368 (line in Coconut source)
            ys = _coconut_match_set_name_ys  #368 (line in Coconut source)
            g = _coconut_match_set_name_g  #368 (line in Coconut source)
        if _coconut_match_check_12 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_13, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_13, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_13, _coconut.str_like_types)):  #368 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'modifyGen(gen, uniformShuffleList$(tuple(xs)) ..> def ((ys, g)) => (tuple(ys), g))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #368 (line in Coconut source)
        if _coconut_match_check_12 is False:  #368 (line in Coconut source)
            raise _coconut_FunctionMatchError('modifyGen(gen, uniformShuffleList$(tuple(xs)) ..> def ((ys, g)) => (tuple(ys), g))', _coconut_match_args, _coconut_match_kwargs)  #368 (line in Coconut source)
        return (tuple(ys), g)  #368 (line in Coconut source)

    return _coconut_tail_call_of(modifyGen)(gen, _coconut_base_compose(_coconut_partial(uniformShuffleList, tuple(xs)), (_coconut_lambda_10, 0, False)))  #368 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(uniformShuffle)  #364 (line in Coconut source)


@_coconut_tco  #371 (line in Coconut source)
def uniformPermutation(n: int, gen: T.Any) -> T.Any:  #371 (line in Coconut source)
    """
    uniformPermutation :: (StatefulGen g m, PrimMonad m, Vector v Int) => Int -> g -> m (v Int)
    -- the numbers from 0 to n - 1, in a random order
    """  #375 (line in Coconut source)
    if n >= 0:  #378 (line in Coconut source)
        return _coconut_tail_call_of(uniformShuffle)(range(n), gen)  #377 (line in Coconut source)
    return _coconut_tail_call_of(error)("uniformPermutation: size must be >=0")  #379 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(uniformPermutation)  #371 (line in Coconut source)


@_coconut_tco  #383 (line in Coconut source)
def uniformShuffleM(vec: MVector[T.Any], gen: T.Any) -> T.Any:  #383 (line in Coconut source)
    """
    uniformShuffleM :: (StatefulGen g m, PrimMonad m, MVector v a) => v (PrimState m) a -> g -> m ()
    -- in place
    """  #387 (line in Coconut source)
    def _coconut_lambda_builder_0(_coconut_lambda_locals_0, _coconut_lambda_refs_0):  #388 (line in Coconut source)
        if TYPE_CHECKING:  #388 (line in Coconut source)
            ys = _coconut.typing.cast(_coconut.typing.Any, None)  #388 (line in Coconut source)
        else:  #388 (line in Coconut source)
            try: ys = _coconut_lambda_locals_0['ys'] if 'ys' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[0]()  #388 (line in Coconut source)
            except _coconut.NameError: pass  #388 (line in Coconut source)
        if TYPE_CHECKING:  #388 (line in Coconut source)
            _coconut_lambda_11 = (lambda _coconut_lambda_arg_0: ([(write(vec, i, y)) for [i, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #388 (line in Coconut source)
        else:  #388 (line in Coconut source)
            @_coconut_tco  #388 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #388 (line in Coconut source)
            def _coconut_lambda_11(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #388 (line in Coconut source)
                _coconut_match_check_13 = False  #388 (line in Coconut source)
                if TYPE_CHECKING:  #388 (line in Coconut source)
                    _coconut_match_set_name_i = _coconut_sentinel  #388 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_sentinel  #388 (line in Coconut source)
                    i = _coconut_sentinel  #388 (line in Coconut source)
                    y = _coconut_sentinel  #388 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #388 (line in Coconut source)

                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #388 (line in Coconut source)
                if _coconut_match_args_len == 1:  #388 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_args[0]  #388 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_14, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_14, _coconut.list) or _coconut.isinstance(_coconut_match_temp_14, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_14) == 2):  #388 (line in Coconut source)
                        _coconut_match_set_name_i = _coconut_match_temp_14[0]  #388 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_14[1]  #388 (line in Coconut source)
                        if not _coconut_match_kwargs:  #388 (line in Coconut source)
                            _coconut_match_check_13 = True  #388 (line in Coconut source)
                if _coconut_match_check_13:  #388 (line in Coconut source)
                    i = _coconut_match_set_name_i  #388 (line in Coconut source)
                    y = _coconut_match_set_name_y  #388 (line in Coconut source)
                if _coconut_match_check_13 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_14, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_14, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_14, _coconut.str_like_types)):  #388 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'freeze(vec) `bind` (xs => uniformShuffle(xs, gen)) `bind` (ys => mapM_((def ((i, y)) => write(vec, i, y)), enumerate(ys)))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #388 (line in Coconut source)
                if _coconut_match_check_13 is False:  #388 (line in Coconut source)
                    raise _coconut_FunctionMatchError('freeze(vec) `bind` (xs => uniformShuffle(xs, gen)) `bind` (ys => mapM_((def ((i, y)) => write(vec, i, y)), enumerate(ys)))', _coconut_match_args, _coconut_match_kwargs)  #388 (line in Coconut source)
                return _coconut_tail_call_of(write)(vec, i, y)  #388 (line in Coconut source)

        return _coconut_lambda_11  #388 (line in Coconut source)
    return _coconut_tail_call_of((bind))((bind)(freeze(vec), (lambda xs: uniformShuffle(xs, gen))), (lambda ys: mapM_((((lambda _coconut_lambda_arg_0: ([(write(vec, i, y)) for [i, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_builder_0(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: ys, ))))), enumerate(ys))))  #388 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(uniformShuffleM)  #383 (line in Coconut source)


__all__ = [  #391 (line in Coconut source)
    "standard",  #392 (line in Coconut source)
    "normal",  #393 (line in Coconut source)
    "exponential",  #394 (line in Coconut source)
    "truncatedExp",  #395 (line in Coconut source)
    "gamma",  #396 (line in Coconut source)
    "chiSquare",  #397 (line in Coconut source)
    "beta",  #398 (line in Coconut source)
    "dirichlet",  #399 (line in Coconut source)
    "bernoulli",  #400 (line in Coconut source)
    "geometric0",  #401 (line in Coconut source)
    "geometric1",  #402 (line in Coconut source)
    "categorical",  #403 (line in Coconut source)
    "logCategorical",  #404 (line in Coconut source)
    "binomial",  #405 (line in Coconut source)
    "poisson",  #406 (line in Coconut source)
    "uniformShuffle",  #407 (line in Coconut source)
    "uniformPermutation",  #408 (line in Coconut source)
    "uniformShuffleM"]  #409 (line in Coconut source)
