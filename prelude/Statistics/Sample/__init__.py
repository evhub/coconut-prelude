#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x397cacb0

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../prelude-source/Statistics/Sample/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Statistics.Sample (the statistics package): what describes a sample, a
sequence of floats.

    import prelude.Statistics.Sample as S

    xs = [2.0, 4.0, 4.0, 4.0, 5.0, 5.0, 7.0, 9.0]
    S.mean(xs), S.variance(xs), S.stdDev(xs)      # 5.0, 4.0, 2.138...

They add exactly, and those that start with fast don't, but
take only one pass.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__))))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-2])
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



import math as _math  #14 (line in Coconut source)

from prelude.base.types import error  #16 (line in Coconut source)
from prelude.Data.Vector import Vector  #17 (line in Coconut source)
from prelude.Statistics.Internal import _total  #18 (line in Coconut source)
from prelude.Statistics.Function import minMax  #19 (line in Coconut source)

if TYPE_CHECKING:  #21 (line in Coconut source)
    Sample = _coconut.TypeAliasType("Sample", '_coconut.typing.Sequence[float]')  # type: _coconut.typing.TypeAlias  #21 (line in Coconut source)
else:  #21 (line in Coconut source)
    Sample = _coconut_type_alias('Sample', '_coconut.typing.Sequence[float]', _coconut.globals())  #21 (line in Coconut source)

if TYPE_CHECKING:  #22 (line in Coconut source)
    WeightedSample = _coconut.TypeAliasType("WeightedSample", '_coconut.typing.Sequence[(_coconut.typing.Tuple[float, float])]')  # type: _coconut.typing.TypeAlias  #22 (line in Coconut source)
else:  #22 (line in Coconut source)
    WeightedSample = _coconut_type_alias('WeightedSample', '_coconut.typing.Sequence[(_coconut.typing.Tuple[float, float])]', _coconut.globals())  #22 (line in Coconut source)



def range(xs: Sample) -> float:  #25 (line in Coconut source)
    """
    range :: Vector v Double => v Double -> Double
    -- the greatest minus the least
    """  #29 (line in Coconut source)
    _coconut_where_low_0, _coconut_where_high_0 = minMax(xs)  #31 (line in Coconut source)


    return _coconut_where_high_0 - _coconut_where_low_0  #30 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(range)  #25 (line in Coconut source)


def mean(xs: Sample) -> float:  #34 (line in Coconut source)
    """
    mean :: Vector v Double => v Double -> Double
    -- (nan if there aren't any)
    """  #38 (line in Coconut source)
    return _total(xs) / len(xs) if xs else _math.nan  #39 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mean)  #34 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #42 (line in Coconut source)

@_coconut_tco  #46 (line in Coconut source)
def expectation(func: _coconut.typing.Callable[[_coconut_typevar_A_0], float], xs: _coconut.typing.Sequence[_coconut_typevar_A_0]) -> float:  #42 (line in Coconut source)
    """
    expectation :: Vector v a => (a -> Double) -> v a -> Double
    -- the mean of a function of each
    """  #46 (line in Coconut source)
    return _coconut_tail_call_of((mean))(  #47 (line in Coconut source)
        (list)(  #50 (line in Coconut source)
        (map)(func, xs)))  #49 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(expectation)  #42 (line in Coconut source)


def welfordMean(xs: _coconut.typing.Iterable[float]) -> float:  #55 (line in Coconut source)
    """
    welfordMean :: Vector v Double => v Double -> Double
    -- by moving it for each number, in one pass
    """  #59 (line in Coconut source)
    return _welford(xs)[1]  #60 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(welfordMean)  #55 (line in Coconut source)


def _welford(xs: _coconut.typing.Iterable[float]) -> (_coconut.typing.Tuple[int, float, float]):  #63 (line in Coconut source)
    """How many there are, their mean, and the sum of squares of what they are from it."""  #64 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0, x')  #65 (line in Coconut source)
    def _coconut_where_step_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  # pyright: ignore[reportRedeclaration]  #65 (line in Coconut source)
        if TYPE_CHECKING:  #66 (line in Coconut source)
            _coconut_match_set_name_n = _coconut.unmatched  #66 (line in Coconut source)
            _coconut_match_set_name_m = _coconut.unmatched  #66 (line in Coconut source)
            _coconut_match_set_name_s = _coconut.unmatched  #66 (line in Coconut source)
            _coconut_match_set_name_x = _coconut.unmatched  #66 (line in Coconut source)
            n = _coconut.unmatched  #66 (line in Coconut source)
            m = _coconut.unmatched  #66 (line in Coconut source)
            s = _coconut.unmatched  #66 (line in Coconut source)
            x = _coconut.unmatched  #66 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #66 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #66 (line in Coconut source)
        if not (_coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs))):  #66 (line in Coconut source)
            raise _coconut_FunctionMatchError('def step((n, m, s), x)', _coconut_match_args, _coconut_match_kwargs)  #66 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_args[0]  #66 (line in Coconut source)
        _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #66 (line in Coconut source)
        if not (((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 3)):  #66 (line in Coconut source)
            raise _coconut_FunctionMatchError('def step((n, m, s), x)', _coconut_match_args, _coconut_match_kwargs)  #66 (line in Coconut source)
        _coconut_match_set_name_n = _coconut_match_temp_0[0]  #66 (line in Coconut source)
        _coconut_match_set_name_m = _coconut_match_temp_0[1]  #66 (line in Coconut source)
        _coconut_match_set_name_s = _coconut_match_temp_0[2]  #66 (line in Coconut source)
        _coconut_match_set_name_x = _coconut_match_temp_1  #66 (line in Coconut source)
        if _coconut_match_kwargs:  #66 (line in Coconut source)
            raise _coconut_FunctionMatchError('def step((n, m, s), x)', _coconut_match_args, _coconut_match_kwargs)  #66 (line in Coconut source)
        n = _coconut_match_set_name_n  #66 (line in Coconut source)
        m = _coconut_match_set_name_m  #66 (line in Coconut source)
        s = _coconut_match_set_name_s  #66 (line in Coconut source)
        x = _coconut_match_set_name_x  #66 (line in Coconut source)
        if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #66 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def step((n, m, s), x)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #66 (line in Coconut source)

        _coconut_where_new_0 = m + (x - m) / (n + 1)  #68 (line in Coconut source)


        return (n + 1, _coconut_where_new_0, s + (x - m) * (x - _coconut_where_new_0))  #67 (line in Coconut source)

    if TYPE_CHECKING:  #66 (line in Coconut source)
        @_coconut_match_signature(_coconut_where_step_0)  # type: ignore  #66 (line in Coconut source)
        def _coconut_where_step_0(_coconut_match_arg_0: _coconut.typing.Any, /, x: _coconut.typing.Any): ...  #66 (line in Coconut source)


    return reduce(_coconut_where_step_0, xs, (0, 0.0, 0.0))  #65 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_welford)  #63 (line in Coconut source)


def meanWeighted(xs: _coconut.typing.Iterable[(_coconut.typing.Tuple[float, float])]) -> float:  #71 (line in Coconut source)
    """
    meanWeighted :: Vector v (Double, Double) => v (Double, Double) -> Double
    -- of numbers with their weights
    """  #75 (line in Coconut source)
    return _welford_weighted(xs)[1]  #76 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(meanWeighted)  #71 (line in Coconut source)


def _welford_weighted(xs: _coconut.typing.Iterable[(_coconut.typing.Tuple[float, float])]) -> (_coconut.typing.Tuple[float, float, float]):  #79 (line in Coconut source)
    @_coconut_match_params('2 _coconut_match_arg_0, _coconut_match_arg_1')  #80 (line in Coconut source)
    def _coconut_where_step_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  # pyright: ignore[reportRedeclaration]  #80 (line in Coconut source)
        if TYPE_CHECKING:  #81 (line in Coconut source)
            _coconut_match_set_name_total = _coconut.unmatched  #81 (line in Coconut source)
            _coconut_match_set_name_m = _coconut.unmatched  #81 (line in Coconut source)
            _coconut_match_set_name_s = _coconut.unmatched  #81 (line in Coconut source)
            _coconut_match_set_name_x = _coconut.unmatched  #81 (line in Coconut source)
            _coconut_match_set_name_w = _coconut.unmatched  #81 (line in Coconut source)
            total = _coconut.unmatched  #81 (line in Coconut source)
            m = _coconut.unmatched  #81 (line in Coconut source)
            s = _coconut.unmatched  #81 (line in Coconut source)
            x = _coconut.unmatched  #81 (line in Coconut source)
            w = _coconut.unmatched  #81 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #81 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #81 (line in Coconut source)
        if not (_coconut_match_args_len == 2):  #81 (line in Coconut source)
            raise _coconut_FunctionMatchError('def step((total, m, s), (x, w))', _coconut_match_args, _coconut_match_kwargs)  #81 (line in Coconut source)
        _coconut_match_temp_2 = _coconut_match_args[0]  #81 (line in Coconut source)
        _coconut_match_temp_3 = _coconut_match_args[1]  #81 (line in Coconut source)
        if not (((_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list) or _coconut.isinstance(_coconut_match_temp_2, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_2, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_2) == 3)):  #81 (line in Coconut source)
            raise _coconut_FunctionMatchError('def step((total, m, s), (x, w))', _coconut_match_args, _coconut_match_kwargs)  #81 (line in Coconut source)
        if not (((_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list) or _coconut.isinstance(_coconut_match_temp_3, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_3, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_3) == 2)):  #81 (line in Coconut source)
            raise _coconut_FunctionMatchError('def step((total, m, s), (x, w))', _coconut_match_args, _coconut_match_kwargs)  #81 (line in Coconut source)
        _coconut_match_set_name_total = _coconut_match_temp_2[0]  #81 (line in Coconut source)
        _coconut_match_set_name_m = _coconut_match_temp_2[1]  #81 (line in Coconut source)
        _coconut_match_set_name_s = _coconut_match_temp_2[2]  #81 (line in Coconut source)
        _coconut_match_set_name_x = _coconut_match_temp_3[0]  #81 (line in Coconut source)
        _coconut_match_set_name_w = _coconut_match_temp_3[1]  #81 (line in Coconut source)
        if _coconut_match_kwargs:  #81 (line in Coconut source)
            raise _coconut_FunctionMatchError('def step((total, m, s), (x, w))', _coconut_match_args, _coconut_match_kwargs)  #81 (line in Coconut source)
        total = _coconut_match_set_name_total  #81 (line in Coconut source)
        m = _coconut_match_set_name_m  #81 (line in Coconut source)
        s = _coconut_match_set_name_s  #81 (line in Coconut source)
        x = _coconut_match_set_name_x  #81 (line in Coconut source)
        w = _coconut_match_set_name_w  #81 (line in Coconut source)
        if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_2, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_3, _coconut.str_like_types)):  #81 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def step((total, m, s), (x, w))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #81 (line in Coconut source)

        _coconut_where_new_1 = m + w * (x - m) / (total + w) if total + w != 0 else 0.0  #83 (line in Coconut source)


        return (total + w, _coconut_where_new_1, s + w * (x - m) * (x - _coconut_where_new_1))  #82 (line in Coconut source)

    if TYPE_CHECKING:  #81 (line in Coconut source)
        @_coconut_match_signature(_coconut_where_step_1)  # type: ignore  #81 (line in Coconut source)
        def _coconut_where_step_1(_coconut_match_arg_0: _coconut.typing.Any, _coconut_match_arg_1: _coconut.typing.Any, /): ...  #81 (line in Coconut source)


    return reduce(_coconut_where_step_1, xs, (0.0, 0.0, 0.0))  #80 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_welford_weighted)  #79 (line in Coconut source)


def harmonicMean(xs: Sample) -> float:  #86 (line in Coconut source)
    """
    harmonicMean :: Vector v Double => v Double -> Double
    """  #89 (line in Coconut source)
    return len(xs) / reduce((_coconut.operator.add), map((_coconut_left_section(_coconut.operator.truediv, 1)), xs), 0.0)  #90 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(harmonicMean)  #86 (line in Coconut source)


@_coconut_tco  #93 (line in Coconut source)
def geometricMean(xs: Sample) -> float:  #93 (line in Coconut source)
    """
    geometricMean :: Vector v Double => v Double -> Double
    """  #96 (line in Coconut source)
    return _coconut_tail_call_of((_math.exp))(  #97 (line in Coconut source)
        (mean)(  #101 (line in Coconut source)
        (list)(  #100 (line in Coconut source)
        (map)(_math.log, xs))))  #99 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(geometricMean)  #93 (line in Coconut source)


@_coconut_tco  #106 (line in Coconut source)
def centralMoment(k: int, xs: Sample) -> float:  #106 (line in Coconut source)
    """
    centralMoment :: Vector v Double => Int -> v Double -> Double
    -- the mean of the kth powers of how far they are from the mean
    """  #110 (line in Coconut source)
    if k < 0:  #111 (line in Coconut source)
        return _coconut_tail_call_of(error)("centralMoment: negative input")  #112 (line in Coconut source)
    elif k < 2:  #113 (line in Coconut source)
        return 1.0 - k  #114 (line in Coconut source)
    m = mean(xs)  #115 (line in Coconut source)
    return _total([(x - m)**k for x in xs]) / len(xs)  #116 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(centralMoment)  #106 (line in Coconut source)


def centralMoments(j: int, k: int, xs: Sample) -> (_coconut.typing.Tuple[float, float]):  #119 (line in Coconut source)
    """
    centralMoments :: Vector v Double => Int -> Int -> v Double -> (Double, Double)
    """  #122 (line in Coconut source)
    return (centralMoment(j, xs), centralMoment(k, xs))  #123 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(centralMoments)  #119 (line in Coconut source)


def skewness(xs: Sample) -> float:  #126 (line in Coconut source)
    """
    skewness :: Vector v Double => v Double -> Double
    -- positive if the tail above the mean is longer
    """  #130 (line in Coconut source)
    return centralMoment(3, xs) * centralMoment(2, xs)**(-1.5)  #131 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(skewness)  #126 (line in Coconut source)


def kurtosis(xs: Sample) -> float:  #134 (line in Coconut source)
    """
    kurtosis :: Vector v Double => v Double -> Double
    -- the excess kurtosis, 0 for a normal distribution
    """  #138 (line in Coconut source)
    return centralMoment(4, xs) / centralMoment(2, xs)**2 - 3  #139 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(kurtosis)  #134 (line in Coconut source)


@_coconut_tco  #142 (line in Coconut source)
def _square_errors(m: float, xs: Sample) -> float:  #142 (line in Coconut source)
    return _coconut_tail_call_of(_total)([(x - m)**2 for x in xs])  #142 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_square_errors)  #142 (line in Coconut source)


def variance(xs: Sample) -> float:  #145 (line in Coconut source)
    """
    variance :: Vector v Double => v Double -> Double
    -- of the sample itself, dividing by how many there are
    """  #149 (line in Coconut source)
    return meanVariance(xs)[1]  #150 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(variance)  #145 (line in Coconut source)


def varianceUnbiased(xs: Sample) -> float:  #153 (line in Coconut source)
    """
    varianceUnbiased :: Vector v Double => v Double -> Double
    -- an estimate of what the sample is from's, dividing by one less
    """  #157 (line in Coconut source)
    return meanVarianceUnb(xs)[1]  #158 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(varianceUnbiased)  #153 (line in Coconut source)


def meanVariance(xs: Sample) -> (_coconut.typing.Tuple[float, float]):  #161 (line in Coconut source)
    """
    meanVariance :: Vector v Double => v Double -> (Double, Double)
    """  #164 (line in Coconut source)
    _coconut_where_m_0 = mean(xs)  #166 (line in Coconut source)


    return (_coconut_where_m_0, _square_errors(_coconut_where_m_0, xs) / len(xs) if len(xs) > 1 else 0.0)  #165 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(meanVariance)  #161 (line in Coconut source)


def meanVarianceUnb(xs: Sample) -> (_coconut.typing.Tuple[float, float]):  #169 (line in Coconut source)
    """
    meanVarianceUnb :: Vector v Double => v Double -> (Double, Double)
    """  #172 (line in Coconut source)
    _coconut_where_m_1 = mean(xs)  #174 (line in Coconut source)


    return (_coconut_where_m_1, _square_errors(_coconut_where_m_1, xs) / (len(xs) - 1) if len(xs) > 1 else 0.0)  #173 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(meanVarianceUnb)  #169 (line in Coconut source)


@_coconut_tco  #177 (line in Coconut source)
def stdDev(xs: Sample) -> float:  #177 (line in Coconut source)
    """
    stdDev :: Vector v Double => v Double -> Double
    -- the square root of varianceUnbiased
    """  #181 (line in Coconut source)
    return _coconut_tail_call_of((_math.sqrt))(varianceUnbiased(xs))  #182 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(stdDev)  #177 (line in Coconut source)


def stdErrMean(xs: Sample) -> float:  #185 (line in Coconut source)
    """
    stdErrMean :: Vector v Double => v Double -> Double
    -- the standard error of the mean
    """  #189 (line in Coconut source)
    return stdDev(xs) / _math.sqrt(len(xs))  #190 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(stdErrMean)  #185 (line in Coconut source)


def varianceWeighted(xs: WeightedSample) -> float:  #193 (line in Coconut source)
    """
    varianceWeighted :: Vector v (Double, Double) => v (Double, Double) -> Double
    """  #196 (line in Coconut source)
    _coconut_where_total_0, _coconut_where___0, _coconut_where_s_0 = _welford_weighted(xs)  #198 (line in Coconut source)


    return _coconut_where_s_0 / _coconut_where_total_0 if len(xs) > 1 else 0.0  #197 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(varianceWeighted)  #193 (line in Coconut source)


def fastVariance(xs: _coconut.typing.Iterable[float]) -> float:  #201 (line in Coconut source)
    """
    fastVariance :: Vector v Double => v Double -> Double
    """  #204 (line in Coconut source)
    _coconut_where_n_0, _coconut_where___1, _coconut_where_s_1 = _welford(xs)  #206 (line in Coconut source)


    return _coconut_where_s_1 / _coconut_where_n_0 if _coconut_where_n_0 > 1 else 0.0  #205 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(fastVariance)  #201 (line in Coconut source)


def fastVarianceUnbiased(xs: _coconut.typing.Iterable[float]) -> float:  #209 (line in Coconut source)
    """
    fastVarianceUnbiased :: Vector v Double => v Double -> Double
    """  #212 (line in Coconut source)
    _coconut_where_n_1, _coconut_where___2, _coconut_where_s_2 = _welford(xs)  #214 (line in Coconut source)


    return _coconut_where_s_2 / (_coconut_where_n_1 - 1) if _coconut_where_n_1 > 1 else 0.0  #213 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(fastVarianceUnbiased)  #209 (line in Coconut source)


@_coconut_tco  #217 (line in Coconut source)
def fastStdDev(xs: _coconut.typing.Iterable[float]) -> float:  #217 (line in Coconut source)
    """
    fastStdDev :: Vector v Double => v Double -> Double
    """  #220 (line in Coconut source)
    return _coconut_tail_call_of((_math.sqrt))(fastVariance(xs))  #221 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fastStdDev)  #217 (line in Coconut source)


@_coconut_tco  #224 (line in Coconut source)
def covariance(xys: _coconut.typing.Sequence[(_coconut.typing.Tuple[float, float])]) -> float:  #224 (line in Coconut source)
    """
    covariance :: (Vector v (Double, Double), Vector v Double) => v (Double, Double) -> Double
    """  #227 (line in Coconut source)
    if not xys:  #228 (line in Coconut source)
        return 0.0  #229 (line in Coconut source)
    mx, my = mean([x for x, _ in xys]), mean([y for _, y in xys])  #230 (line in Coconut source)
    return _coconut_tail_call_of(mean)([(x - mx) * (y - my) for x, y in xys])  #231 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(covariance)  #224 (line in Coconut source)


def correlation(xys: _coconut.typing.Sequence[(_coconut.typing.Tuple[float, float])]) -> float:  #234 (line in Coconut source)
    """
    correlation :: (Vector v (Double, Double), Vector v Double) => v (Double, Double) -> Double
    -- Pearson's, from -1 to 1 (nan if either side is all the same)
    """  #238 (line in Coconut source)
    if not xys:  #239 (line in Coconut source)
        return 0.0  #240 (line in Coconut source)
    spread = _math.sqrt(variance([x for x, _ in xys]) * variance([y for _, y in xys]))  #241 (line in Coconut source)
    return covariance(xys) / spread if spread != 0 else _math.nan  #242 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(correlation)  #234 (line in Coconut source)


@_coconut_tco  #245 (line in Coconut source)
def covariance2(xs: Sample, ys: Sample) -> float:  #245 (line in Coconut source)
    """
    covariance2 :: Vector v Double => v Double -> v Double -> Double
    -- of two samples of the same length
    """  #249 (line in Coconut source)
    return _coconut_tail_call_of(covariance)(pair(xs, ys))  #250 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(covariance2)  #245 (line in Coconut source)


@_coconut_tco  #253 (line in Coconut source)
def correlation2(xs: Sample, ys: Sample) -> float:  #253 (line in Coconut source)
    """
    correlation2 :: Vector v Double => v Double -> v Double -> Double
    """  #256 (line in Coconut source)
    return _coconut_tail_call_of(correlation)(pair(xs, ys))  #257 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(correlation2)  #253 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #260 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #260 (line in Coconut source)

@_coconut_tco  #264 (line in Coconut source)
def pair(xs: _coconut.typing.Sequence[_coconut_typevar_A_1], ys: _coconut.typing.Sequence[_coconut_typevar_B_0]) -> Vector[(_coconut.typing.Tuple[_coconut_typevar_A_1, _coconut_typevar_B_0])]:  #260 (line in Coconut source)
    """
    pair :: (Vector v a, Vector v b, Vector v (a, b)) => v a -> v b -> v (a, b)
    -- zip, for vectors of the same length
    """  #264 (line in Coconut source)
    if len(xs) == len(ys):  #267 (line in Coconut source)
        return tuple(zip(xs, ys))  #266 (line in Coconut source)
    return _coconut_tail_call_of(error)("pair: vector must have same length")  #268 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pair)  #260 (line in Coconut source)


__all__ = [  #272 (line in Coconut source)
    "range",  #273 (line in Coconut source)
    "mean",  #274 (line in Coconut source)
    "expectation",  #275 (line in Coconut source)
    "welfordMean",  #276 (line in Coconut source)
    "meanWeighted",  #277 (line in Coconut source)
    "harmonicMean",  #278 (line in Coconut source)
    "geometricMean",  #279 (line in Coconut source)
    "centralMoment",  #280 (line in Coconut source)
    "centralMoments",  #281 (line in Coconut source)
    "skewness",  #282 (line in Coconut source)
    "kurtosis",  #283 (line in Coconut source)
    "variance",  #284 (line in Coconut source)
    "varianceUnbiased",  #285 (line in Coconut source)
    "meanVariance",  #286 (line in Coconut source)
    "meanVarianceUnb",  #287 (line in Coconut source)
    "stdDev",  #288 (line in Coconut source)
    "stdErrMean",  #289 (line in Coconut source)
    "varianceWeighted",  #290 (line in Coconut source)
    "fastVariance",  #291 (line in Coconut source)
    "fastVarianceUnbiased",  #292 (line in Coconut source)
    "fastStdDev",  #293 (line in Coconut source)
    "covariance",  #294 (line in Coconut source)
    "correlation",  #295 (line in Coconut source)
    "covariance2",  #296 (line in Coconut source)
    "correlation2",  #297 (line in Coconut source)
    "pair",  #298 (line in Coconut source)
    "Sample",  #299 (line in Coconut source)
    "WeightedSample"]  #300 (line in Coconut source)
