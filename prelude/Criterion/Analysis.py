#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x90daa3c5

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../prelude-source/Criterion/Analysis.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Criterion.Analysis: what a benchmark's measurements say.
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
if TYPE_CHECKING:
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, fmap, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, MatchError, CoconutWarning, MYPY, enumerate, filter, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType]
else:
    from __coconut__ import *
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



if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #5 (line in Coconut source)
import math as _math  #6 (line in Coconut source)

from prelude.base.classes import liftIO  #8 (line in Coconut source)
from prelude.base.classes import pure  #8 (line in Coconut source)
from prelude.base.do_notation import do  #9 (line in Coconut source)
from prelude.base.foldable import foldMap  #10 (line in Coconut source)
from prelude.base.types import Either  #11 (line in Coconut source)
from prelude.base.types import Left  #11 (line in Coconut source)
from prelude.base.types import Maybe  #11 (line in Coconut source)
from prelude.base.types import Nothing  #11 (line in Coconut source)
from prelude.base.types import Right  #11 (line in Coconut source)
from prelude.base.types import Unit  #11 (line in Coconut source)
from prelude.Control.Monad import mapM  #12 (line in Coconut source)
from prelude.Control.Monad import when  #12 (line in Coconut source)
from prelude.Control.Monad.Trans.Class import lift  #13 (line in Coconut source)
from prelude.Control.Monad.Trans.Except import ExceptT  #14 (line in Coconut source)
from prelude.Control.Monad.Trans.Except import except_  #14 (line in Coconut source)
from prelude.Control.Monad.Trans.Except import throwE  #14 (line in Coconut source)
from prelude.Criterion.IO.Printf import note  #15 (line in Coconut source)
from prelude.Criterion.IO.Printf import prolix  #15 (line in Coconut source)
from prelude.Criterion.Measurement import secs  #16 (line in Coconut source)
from prelude.Criterion.Measurement import threshold  #16 (line in Coconut source)
from prelude.Criterion.Monad import Criterion  #17 (line in Coconut source)
from prelude.Criterion.Monad import getConfig  #17 (line in Coconut source)
from prelude.Criterion.Monad import getGen  #17 (line in Coconut source)
from prelude.Criterion.Types import KDE  #18 (line in Coconut source)
from prelude.Criterion.Types import Estimated  #18 (line in Coconut source)
from prelude.Criterion.Types import Measured  #18 (line in Coconut source)
from prelude.Criterion.Types import Moderate  #18 (line in Coconut source)
from prelude.Criterion.Types import OutlierEffect  #18 (line in Coconut source)
from prelude.Criterion.Types import Outliers  #18 (line in Coconut source)
from prelude.Criterion.Types import OutlierVariance  #18 (line in Coconut source)
from prelude.Criterion.Types import Regression  #18 (line in Coconut source)
from prelude.Criterion.Types import Report  #18 (line in Coconut source)
from prelude.Criterion.Types import SampleAnalysis  #18 (line in Coconut source)
from prelude.Criterion.Types import Severe  #18 (line in Coconut source)
from prelude.Criterion.Types import Slight  #18 (line in Coconut source)
from prelude.Criterion.Types import Unaffected  #18 (line in Coconut source)
from prelude.Criterion.Types import measure  #18 (line in Coconut source)
from prelude.Criterion.Types import measureAccessors  #18 (line in Coconut source)
from prelude.Criterion.Types import measureKeys  #18 (line in Coconut source)
from prelude.Criterion.Types import rescale  #18 (line in Coconut source)
from prelude.Statistics.Quantile import weightedAvg  #31 (line in Coconut source)
from prelude.Statistics.Regression import bootstrapRegress  #32 (line in Coconut source)
from prelude.Statistics.Regression import olsRegress  #32 (line in Coconut source)
from prelude.Statistics.Resampling import Mean  #33 (line in Coconut source)
from prelude.Statistics.Resampling import StdDev  #33 (line in Coconut source)
from prelude.Statistics.Resampling import resample  #33 (line in Coconut source)
from prelude.Statistics.Resampling.Bootstrap import bootstrapBCA  #34 (line in Coconut source)
from prelude.Statistics.Sample import mean  #35 (line in Coconut source)
from prelude.Statistics.Sample.KernelDensity import kde  #36 (line in Coconut source)
from prelude.Statistics.Types import scale as _scale  #37 (line in Coconut source)


if TYPE_CHECKING:  #40 (line in Coconut source)
    _Accessor = _coconut.TypeAliasType("_Accessor", '_coconut.typing.Callable[[Measured], Maybe[float]]')  # type: _coconut.typing.TypeAlias  #40 (line in Coconut source)
else:  #40 (line in Coconut source)
    _Accessor = _coconut_type_alias('_Accessor', '_coconut.typing.Callable[[Measured], Maybe[float]]', _coconut.globals())  #40 (line in Coconut source)



@_coconut_tco  #43 (line in Coconut source)
def classifyOutliers(sample: _coconut.typing.Sequence[float]) -> Outliers:  #43 (line in Coconut source)
    """
    classifyOutliers :: Sample -> Outliers
    -- the boxplot technique
    """  #47 (line in Coconut source)
    if not sample:  #48 (line in Coconut source)
        return _coconut_tail_call_of(Outliers)()  #49 (line in Coconut source)
    q1, q3 = weightedAvg(1, 4, sample), weightedAvg(3, 4, sample)  #50 (line in Coconut source)
    size = q3 - q1  #51 (line in Coconut source)
    low_severe, low_mild, high_mild, high_severe = (  #52 (line in Coconut source)
        q1 - size * 3, q1 - size * 1.5, q3 + size * 1.5, q3 + size * 3)  #53 (line in Coconut source)
    return _coconut_tail_call_of(foldMap)(lambda x: Outliers(  #55 (line in Coconut source)
        1, int(x <= low_severe and x < high_mild), int(low_severe < x <= low_mild),  #56 (line in Coconut source)
        int(high_mild <= x < high_severe), int(x >= high_severe and x > low_mild)),  #57 (line in Coconut source)
        sample)  #58 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(classifyOutliers)  #43 (line in Coconut source)


@_coconut_tco  #61 (line in Coconut source)
def outlierVariance(mean_: Estimated, stdev: Estimated, n: float) -> OutlierVariance:  #61 (line in Coconut source)
    """
    outlierVariance :: Estimate ConfInt Double -> Estimate ConfInt Double -> Double -> OutlierVariance
    -- how much of the variance of n samples is because of outliers, given
    --  estimates of the mean and the standard deviation
    """  #66 (line in Coconut source)
    variance = stdev.estPoint**2  #67 (line in Coconut source)
    if not variance:  #68 (line in Coconut source)
        return _coconut_tail_call_of(OutlierVariance)(Unaffected(), "no", 0.0)  #69 (line in Coconut source)
    mean_n = mean_.estPoint / n  #70 (line in Coconut source)
    least = mean_n / 2  #71 (line in Coconut source)
    group_variance = min(least / 4, stdev.estPoint / _math.sqrt(n))**2  #72 (line in Coconut source)

    def var_out(c: float) -> float:  #74 (line in Coconut source)
        return ((n - c) / n) * (  #74 (line in Coconut source)
            variance - (n - c) * group_variance)  #75 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(var_out, None, lambda: {"float": lambda: float})  #74 (line in Coconut source)


    @_coconut_tco  #78 (line in Coconut source)
    def c_max(x: float) -> float:  #78 (line in Coconut source)
        d = n * (mean_n - x)**2  #79 (line in Coconut source)
        k0, k1 = -n * d, variance - n * group_variance + d  #80 (line in Coconut source)
        return _coconut_tail_call_of(_math.floor)(-2 * k0 / (k1 + _math.sqrt(k1**2 - 4 * group_variance * k0)))  #81 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(c_max, None, lambda: {"float": lambda: float})  #78 (line in Coconut source)


    fraction = min(map(var_out, (1, min(c_max(0), c_max(least))))) / variance  #83 (line in Coconut source)
    effect, description = _effect_of(fraction)  #84 (line in Coconut source)
    return _coconut_tail_call_of(OutlierVariance)(effect, description, fraction)  #85 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(outlierVariance)  #61 (line in Coconut source)


if TYPE_CHECKING:  #88 (line in Coconut source)
    def _effect_of(fraction: float) -> (_coconut.typing.Tuple[OutlierEffect, str]):  #88 (line in Coconut source)

        if fraction < 0.01:  #90 (line in Coconut source)
            _coconut_case_x_0 = fraction  #90 (line in Coconut source)
            return (Unaffected(), "no")  #90 (line in Coconut source)
        if fraction < 0.1:  #91 (line in Coconut source)
            _coconut_case_x_1 = fraction  #91 (line in Coconut source)
            return (Slight(), "a slight")  #91 (line in Coconut source)
        if fraction < 0.5:  #92 (line in Coconut source)
            _coconut_case_x_2 = fraction  #92 (line in Coconut source)
            return (Moderate(), "a moderate")  #92 (line in Coconut source)
        return (Severe(), "a severe")  #93 (line in Coconut source)


else:  #88 (line in Coconut source)
    @_coconut_match_params('1 fraction', {"fraction": 'float', "return": '(_coconut.typing.Tuple[OutlierEffect, str])'})  #88 (line in Coconut source)
    def _effect_of(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #88 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #88 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #88 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #88 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #88 (line in Coconut source)
        if not _coconut_match_check_0:  #90 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #90 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #90 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #90 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_0  #90 (line in Coconut source)
                if not _coconut_match_kwargs:  #90 (line in Coconut source)
                    _coconut_match_check_0 = True  #90 (line in Coconut source)
            if _coconut_match_check_0:  #90 (line in Coconut source)
                x = _coconut_match_set_name_x  #90 (line in Coconut source)
                if x < 0.01:  #90 (line in Coconut source)

                    return (Unaffected(), "no")  #90 (line in Coconut source)
                else:  #90 (line in Coconut source)
                    _coconut_match_check_0 = False  #90 (line in Coconut source)

        if not _coconut_match_check_0:  #91 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #91 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #91 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #91 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_1  #91 (line in Coconut source)
                if not _coconut_match_kwargs:  #91 (line in Coconut source)
                    _coconut_match_check_0 = True  #91 (line in Coconut source)
            if _coconut_match_check_0:  #91 (line in Coconut source)
                x = _coconut_match_set_name_x  #91 (line in Coconut source)
                if x < 0.1:  #91 (line in Coconut source)

                    return (Slight(), "a slight")  #91 (line in Coconut source)
                else:  #91 (line in Coconut source)
                    _coconut_match_check_0 = False  #91 (line in Coconut source)

        if not _coconut_match_check_0:  #92 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #92 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #92 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #92 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_2  #92 (line in Coconut source)
                if not _coconut_match_kwargs:  #92 (line in Coconut source)
                    _coconut_match_check_0 = True  #92 (line in Coconut source)
            if _coconut_match_check_0:  #92 (line in Coconut source)
                x = _coconut_match_set_name_x  #92 (line in Coconut source)
                if x < 0.5:  #92 (line in Coconut source)

                    return (Moderate(), "a moderate")  #92 (line in Coconut source)
                else:  #92 (line in Coconut source)
                    _coconut_match_check_0 = False  #92 (line in Coconut source)

        if not _coconut_match_check_0:  #93 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #93 (line in Coconut source)
            if _coconut_match_args_len == 1:  #93 (line in Coconut source)
                if not _coconut_match_kwargs:  #93 (line in Coconut source)
                    _coconut_match_check_0 = True  #93 (line in Coconut source)
            if _coconut_match_check_0:  #93 (line in Coconut source)

                return (Severe(), "a severe")  #93 (line in Coconut source)



        if _coconut_match_check_0 is False:  #88 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _effect_of', _coconut_match_args, _coconut_match_kwargs)  #88 (line in Coconut source)




def countOutliers(outliers: Outliers) -> int:  #96 (line in Coconut source)
    """
    countOutliers :: Outliers -> Int64
    """  #99 (line in Coconut source)
    return sum(outliers[1:])  #100 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(countOutliers)  #96 (line in Coconut source)


@do  #103 (line in Coconut source)
async def analyseMean(sample: _coconut.typing.Sequence[float], iters: int) -> Criterion[float]:  #104 (line in Coconut source)
    """
    analyseMean :: Sample -> Int -> Criterion Double
    -- says what the mean is, and about outliers
    """  #108 (line in Coconut source)
    m = mean(sample)  #109 (line in Coconut source)
    await note("mean is %s (%d iterations)\n", secs(m), iters)  #110 (line in Coconut source)
    await noteOutliers(classifyOutliers(sample))  #111 (line in Coconut source)
    return pure(m)  #112 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(analyseMean)  #103 (line in Coconut source)


@do  #115 (line in Coconut source)
async def noteOutliers(outliers: Outliers) -> Criterion[Unit]:  #116 (line in Coconut source)
    """
    noteOutliers :: Outliers -> Criterion ()
    """  #119 (line in Coconut source)
    def percent(n: int) -> float:  #120 (line in Coconut source)
        return 100 * n / outliers.samplesSeen  #120 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(percent, None, lambda: {"int": lambda: int, "float": lambda: float})  #120 (line in Coconut source)


    count_ = countOutliers(outliers)  #121 (line in Coconut source)
    kinds = [  #122 (line in Coconut source)
        (outliers.lowSevere, 0, "low severe"), (outliers.lowMild, 1, "low mild"),  #123 (line in Coconut source)
        (outliers.highMild, 1, "high mild"), (outliers.highSevere, 0, "high severe")]  #124 (line in Coconut source)
    await when(count_ > 0, note(  #126 (line in Coconut source)
        "found %d outliers among %d samples (%.1f%%)\n%s", count_, outliers.samplesSeen,  #127 (line in Coconut source)
        percent(count_) if count_ else 0.0,  #128 (line in Coconut source)
        "".join(  #129 (line in Coconut source)
            (f"  {n} ({percent(n):.1f}%) {kind}\n"  #130 (line in Coconut source)
            for n, least, kind in kinds  #131 (line in Coconut source)
            if n and percent(n) > least))))  #132 (line in Coconut source)
    return pure(())  #135 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(noteOutliers)  #115 (line in Coconut source)


@_coconut_tco  #138 (line in Coconut source)
def scale(factor: float, analysis: SampleAnalysis) -> SampleAnalysis:  #138 (line in Coconut source)
    """
    scale :: Double -> SampleAnalysis -> SampleAnalysis
    -- the mean and the standard deviation, multiplied by a number
    """  #142 (line in Coconut source)
    return _coconut_tail_call_of(analysis._replace)(  #143 (line in Coconut source)
        anMean=_scale(factor, analysis.anMean),  #144 (line in Coconut source)
        anStdDev=_scale(factor, analysis.anStdDev))  #145 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scale)  #138 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #149 (line in Coconut source)
if TYPE_CHECKING:  #149 (line in Coconut source)
    _Analysis = _coconut.TypeAliasType("_Analysis", 'ExceptT[str, Criterion[T.Any], _coconut_typevar_A_0]', type_params=(_coconut_typevar_A_0,))  # type: _coconut.typing.TypeAlias  #149 (line in Coconut source)
else:  #149 (line in Coconut source)
    _Analysis = _coconut_type_alias('_Analysis', 'ExceptT[str, Criterion[T.Any], _coconut_typevar_A_0]', _coconut.globals(), None, None, (_coconut_typevar_A_0,))  #149 (line in Coconut source)



@do  #152 (line in Coconut source)
async def analyseSample(  #153 (line in Coconut source)
    number: int,  #154 (line in Coconut source)
    name: str,  #155 (line in Coconut source)
    measured: _coconut.typing.Sequence[Measured]  #156 (line in Coconut source)
    ) -> _Analysis[Report]:  #157 (line in Coconut source)
    """
    analyseSample :: Int -> String -> Vector Measured -> ExceptT String Criterion Report
    """  #160 (line in Coconut source)
    config = await lift(getConfig)  #161 (line in Coconut source)
    # (what's too short to say anything still counts for the regressions)
    times = measure(  #163 (line in Coconut source)
        (((lambda _coconut_obj: _coconut_obj.measTime) if TYPE_CHECKING else _coconut.operator.attrgetter("measTime"))), [rescale(m) for m in measured if m.measTime >= threshold])  #164 (line in Coconut source)
    if not times:  #166 (line in Coconut source)
        await throwE("every measurement was too short")  #167 (line in Coconut source)
    await lift(prolix(  #168 (line in Coconut source)
        "bootstrapping with %d of %d samples (%d%%)\n",  #169 (line in Coconut source)
        len(times),  #170 (line in Coconut source)
        len(measured),  #171 (line in Coconut source)
        len(times) * 100 // len(measured)))  #172 (line in Coconut source)
    gen = await lift(getGen)  #174 (line in Coconut source)
    if TYPE_CHECKING:  #175 (line in Coconut source)
        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(regress(gen, predictors, responder, measured)) for [predictors, responder] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #176 (line in Coconut source)
    else:  #175 (line in Coconut source)
        @_coconut_tco  #175 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #175 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #175 (line in Coconut source)
            if TYPE_CHECKING:  #175 (line in Coconut source)
                _coconut_match_set_name_predictors = _coconut_sentinel  #175 (line in Coconut source)
                _coconut_match_set_name_responder = _coconut_sentinel  #175 (line in Coconut source)
                predictors = _coconut_sentinel  #175 (line in Coconut source)
                responder = _coconut_sentinel  #175 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #176 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #175 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #175 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((predictors, responder))', _coconut_match_args, _coconut_match_kwargs)  #175 (line in Coconut source)
            _coconut_match_temp_3 = _coconut_match_args[0]  #175 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list) or _coconut.isinstance(_coconut_match_temp_3, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_3) == 2)):  #175 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((predictors, responder))', _coconut_match_args, _coconut_match_kwargs)  #175 (line in Coconut source)
            _coconut_match_set_name_predictors = _coconut_match_temp_3[0]  #175 (line in Coconut source)
            _coconut_match_set_name_responder = _coconut_match_temp_3[1]  #175 (line in Coconut source)
            if _coconut_match_kwargs:  #175 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((predictors, responder))', _coconut_match_args, _coconut_match_kwargs)  #175 (line in Coconut source)
            predictors = _coconut_match_set_name_predictors  #175 (line in Coconut source)
            responder = _coconut_match_set_name_responder  #175 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_3, _coconut.str_like_types)):  #175 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((predictors, responder))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #175 (line in Coconut source)
            return _coconut_tail_call_of(regress)(gen, predictors, responder, measured)  #176 (line in Coconut source)

    regressions = await mapM(  #175 (line in Coconut source)
        (((lambda _coconut_lambda_arg_0: ([(regress(gen, predictors, responder, measured)) for [predictors, responder] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)),  #176 (line in Coconut source)
        [(["iters",], "time"), *config.regressions])  #177 (line in Coconut source)
    resamples = await liftIO(resample(gen, [Mean(), StdDev()], config.resamples, times))  #179 (line in Coconut source)
    mean_, stdev = bootstrapBCA(config.confInterval, times, resamples)  #180 (line in Coconut source)
    xs, density = kde(128, times)  #181 (line in Coconut source)
    return pure(Report(  #182 (line in Coconut source)
        number, name, measureKeys, list(measured),  #183 (line in Coconut source)
        SampleAnalysis(  #184 (line in Coconut source)
            regressions, mean_, stdev, outlierVariance(mean_, stdev, len(measured))),  #185 (line in Coconut source)
        classifyOutliers(times), [KDE("time", list(xs), list(density)),]))  #187 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(analyseSample)  #152 (line in Coconut source)


@do  #191 (line in Coconut source)
async def regress(  #192 (line in Coconut source)
    gen: T.Any,  #193 (line in Coconut source)
    predictors: _coconut.typing.Sequence[str],  #194 (line in Coconut source)
    responder: str,  #195 (line in Coconut source)
    measured: _coconut.typing.Sequence[Measured]  #196 (line in Coconut source)
    ) -> _Analysis[Regression]:  #197 (line in Coconut source)
    """
    regress :: GenIO -> [String] -> String -> Vector Measured -> ExceptT String Criterion Regression
    """  #200 (line in Coconut source)
    if not measured:  #201 (line in Coconut source)
        await throwE("no measurements")  #202 (line in Coconut source)
    accessors = await except_(validateAccessors(predictors, responder))  #203 (line in Coconut source)
    missing = [name for name, get in accessors if get(measured[0]) == Nothing()]  #204 (line in Coconut source)
    if missing:  #205 (line in Coconut source)
        await throwE(f"no data available for {_names(missing)}")  #206 (line in Coconut source)
    config = await lift(getConfig)  #207 (line in Coconut source)
    responses, *values = [  #208 (line in Coconut source)
        [x for m in measured for x in get(m)] for _, get in accessors]  #209 (line in Coconut source)
    coefficients, r2 = await liftIO(  #211 (line in Coconut source)
        bootstrapRegress(  #212 (line in Coconut source)
            gen, config.resamples, config.confInterval, olsRegress, values, responses))  #213 (line in Coconut source)
    return pure(Regression(responder, dict(zip([*predictors, "y"], coefficients)), r2))  #216 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(regress)  #191 (line in Coconut source)


@_coconut_tco  #219 (line in Coconut source)
def resolveAccessors(names: _coconut.typing.Sequence[str]) -> Either[str, T.List[(_coconut.typing.Tuple[str, _Accessor])]]:  #219 (line in Coconut source)
    """
    resolveAccessors :: [String] -> Either String [(String, Measured -> Maybe Double)]
    """  #222 (line in Coconut source)
    _coconut_where_unknown_0 = [name for name in names if name not in measureAccessors]  #228 (line in Coconut source)


    if _coconut_where_unknown_0:  #224 (line in Coconut source)
        return _coconut_tail_call_of(Left)(f"unknown metric {_names(_coconut_where_unknown_0)}")  #224 (line in Coconut source)
    return _coconut_tail_call_of(Right)([(x, measureAccessors[x][0]) for x in names])  #226 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(resolveAccessors)  #219 (line in Coconut source)


@_coconut_tco  #231 (line in Coconut source)
def validateAccessors(  #231 (line in Coconut source)
    predictors: _coconut.typing.Sequence[str],  #232 (line in Coconut source)
    responder: str  #233 (line in Coconut source)
    ) -> Either[str, T.List[(_coconut.typing.Tuple[str, _Accessor])]]:  #234 (line in Coconut source)
    """
    validateAccessors :: [String] -> String -> Either String [(String, Measured -> Maybe Double)]
    -- the responder's is first
    """  #238 (line in Coconut source)
    _coconut_where_names_0 = [responder, *predictors]  #244 (line in Coconut source)
    _coconut_where_repeated_0 = sorted({name for name in _coconut_where_names_0 if _coconut_where_names_0.count(name) > 1})  #245 (line in Coconut source)


    if not predictors:  #240 (line in Coconut source)
        return _coconut_tail_call_of(Left)("no predictors specified")  #240 (line in Coconut source)
    if _coconut_where_repeated_0:  #241 (line in Coconut source)
        return _coconut_tail_call_of(Left)(f"duplicated metric {_names(_coconut_where_repeated_0)}")  #241 (line in Coconut source)
    return _coconut_tail_call_of(resolveAccessors)(_coconut_where_names_0)  #242 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(validateAccessors)  #231 (line in Coconut source)


def _names(names: _coconut.typing.Sequence[str]) -> str:  #248 (line in Coconut source)
    return ", ".join((f'"{name}"' for name in names))  #248 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_names)  #248 (line in Coconut source)


__all__ = [  #251 (line in Coconut source)
    "classifyOutliers",  #252 (line in Coconut source)
    "outlierVariance",  #253 (line in Coconut source)
    "countOutliers",  #254 (line in Coconut source)
    "analyseMean",  #255 (line in Coconut source)
    "noteOutliers",  #256 (line in Coconut source)
    "scale",  #257 (line in Coconut source)
    "analyseSample",  #258 (line in Coconut source)
    "regress",  #259 (line in Coconut source)
    "resolveAccessors",  #260 (line in Coconut source)
    "validateAccessors"]  #261 (line in Coconut source)
