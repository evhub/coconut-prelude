#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xf8ec99db

# Compiled with Coconut version 3.4.0-post_dev35
# This file was compiled from ../../prelude-source/Criterion/Analysis.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Criterion.Analysis: what a benchmark's measurements say.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev35', '39', True)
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
if _coconut_pop_path:
    _coconut_sys.path.pop(0)
    _coconut_loaded_header = _coconut_sys.modules.get('__coconut__')
    if _coconut_loaded_header is not None:
        _coconut_headers = _coconut_sys.__dict__.setdefault("_coconut_headers", {})
        _coconut_headers.setdefault(getattr(_coconut_loaded_header, "_coconut_header_info", None), _coconut_loaded_header)
        _coconut_headers.setdefault(_coconut_os.path.dirname(getattr(_coconut_loaded_header, "__file__", None) or ""), _coconut_loaded_header)
if _coconut_other_header is not None:
    _coconut_sys.modules['__coconut__'] = _coconut_other_header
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
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #5 (line in Coconut source)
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
from prelude.Statistics.Quantile import weightedAvg  #22 (line in Coconut source)
from prelude.Statistics.Regression import bootstrapRegress  #23 (line in Coconut source)
from prelude.Statistics.Regression import olsRegress  #23 (line in Coconut source)
from prelude.Statistics.Resampling import Mean  #24 (line in Coconut source)
from prelude.Statistics.Resampling import StdDev  #24 (line in Coconut source)
from prelude.Statistics.Resampling import resample  #24 (line in Coconut source)
from prelude.Statistics.Resampling.Bootstrap import bootstrapBCA  #25 (line in Coconut source)
from prelude.Statistics.Sample import mean  #26 (line in Coconut source)
from prelude.Statistics.Sample.KernelDensity import kde  #27 (line in Coconut source)
from prelude.Statistics.Types import scale as _scale  #28 (line in Coconut source)


if TYPE_CHECKING:  #31 (line in Coconut source)
    _Accessor = _coconut.TypeAliasType("_Accessor", '_coconut.typing.Callable[[Measured], Maybe[float]]')  # type: _coconut.typing.TypeAlias  #31 (line in Coconut source)
else:  #31 (line in Coconut source)
    _Accessor = _coconut_type_alias('_Accessor', '_coconut.typing.Callable[[Measured], Maybe[float]]', _coconut.globals())  #31 (line in Coconut source)



@_coconut_tco  #34 (line in Coconut source)
def classifyOutliers(sample: _coconut.typing.Sequence[float]) -> Outliers:  #34 (line in Coconut source)
    """
    classifyOutliers :: Sample -> Outliers
    -- the boxplot technique
    """  #38 (line in Coconut source)
    if not sample:  #39 (line in Coconut source)
        return _coconut_tail_call_of(Outliers)()  #40 (line in Coconut source)
    q1, q3 = weightedAvg(1, 4, sample), weightedAvg(3, 4, sample)  #41 (line in Coconut source)
    size = q3 - q1  #42 (line in Coconut source)
    low_severe, low_mild, high_mild, high_severe = q1 - size * 3, q1 - size * 1.5, q3 + size * 1.5, q3 + size * 3  #43 (line in Coconut source)
    return _coconut_tail_call_of(foldMap)(lambda x: Outliers(  #44 (line in Coconut source)
        1, int(x <= low_severe and x < high_mild), int(low_severe < x <= low_mild),  #45 (line in Coconut source)
        int(high_mild <= x < high_severe), int(x >= high_severe and x > low_mild)),  #46 (line in Coconut source)
        sample)  #47 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(classifyOutliers)  #34 (line in Coconut source)


@_coconut_tco  #50 (line in Coconut source)
def outlierVariance(mean_: Estimated, stdev: Estimated, n: float) -> OutlierVariance:  #50 (line in Coconut source)
    """
    outlierVariance :: Estimate ConfInt Double -> Estimate ConfInt Double -> Double -> OutlierVariance
    -- how much of the variance of n samples is because of outliers, given
    --  estimates of the mean and the standard deviation
    """  #55 (line in Coconut source)
    variance = stdev.estPoint**2  #56 (line in Coconut source)
    if not variance:  #57 (line in Coconut source)
        return _coconut_tail_call_of(OutlierVariance)(Unaffected(), "no", 0.0)  #58 (line in Coconut source)
    mean_n = mean_.estPoint / n  #59 (line in Coconut source)
    least = mean_n / 2  #60 (line in Coconut source)
    group_variance = min(least / 4, stdev.estPoint / _math.sqrt(n))**2  #61 (line in Coconut source)

    def var_out(c: float) -> float:  #63 (line in Coconut source)
        return ((n - c) / n) * (variance - (n - c) * group_variance)  #63 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(var_out, None, lambda: {"float": lambda: float})  #63 (line in Coconut source)


    @_coconut_tco  #65 (line in Coconut source)
    def c_max(x: float) -> float:  #65 (line in Coconut source)
        d = n * (mean_n - x)**2  #66 (line in Coconut source)
        k0, k1 = -n * d, variance - n * group_variance + d  #67 (line in Coconut source)
        return _coconut_tail_call_of(_math.floor)(-2 * k0 / (k1 + _math.sqrt(k1**2 - 4 * group_variance * k0)))  #68 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(c_max, None, lambda: {"float": lambda: float})  #65 (line in Coconut source)


    fraction = min(map(var_out, (1, min(c_max(0), c_max(least))))) / variance  #70 (line in Coconut source)
    effect, description = _effect_of(fraction)  #71 (line in Coconut source)
    return _coconut_tail_call_of(OutlierVariance)(effect, description, fraction)  #72 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(outlierVariance)  #50 (line in Coconut source)


if TYPE_CHECKING:  #75 (line in Coconut source)
    def _effect_of(fraction: float) -> (_coconut.typing.Tuple[OutlierEffect, str]):  #75 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #75 (line in Coconut source)
else:  #75 (line in Coconut source)
    @_coconut_match_params('1 fraction', {"fraction": 'float', "return": '(_coconut.typing.Tuple[OutlierEffect, str])'})  #75 (line in Coconut source)
    def _effect_of(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #75 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #75 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #75 (line in Coconut source)

        if TYPE_CHECKING:  #75 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #75 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #75 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #75 (line in Coconut source)
        if not _coconut_match_check_0:  #77 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #77 (line in Coconut source)
            if TYPE_CHECKING:  #77 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #77 (line in Coconut source)
                x = _coconut_sentinel  #77 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #77 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #77 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_0  #77 (line in Coconut source)
                if not _coconut_match_kwargs:  #77 (line in Coconut source)
                    _coconut_match_check_0 = True  #77 (line in Coconut source)
            if _coconut_match_check_0:  #77 (line in Coconut source)
                x = _coconut_match_set_name_x  #77 (line in Coconut source)
                if x < 0.01:  #77 (line in Coconut source)

                    return (Unaffected(), "no")  #77 (line in Coconut source)
                else:  #77 (line in Coconut source)
                    _coconut_match_check_0 = False  #77 (line in Coconut source)

        if not _coconut_match_check_0:  #78 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #78 (line in Coconut source)
            if TYPE_CHECKING:  #78 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #78 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #78 (line in Coconut source)
                x = _coconut_sentinel  #78 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #78 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #78 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_1  #78 (line in Coconut source)
                if not _coconut_match_kwargs:  #78 (line in Coconut source)
                    _coconut_match_check_0 = True  #78 (line in Coconut source)
            if _coconut_match_check_0:  #78 (line in Coconut source)
                x = _coconut_match_set_name_x  #78 (line in Coconut source)
                if x < 0.1:  #78 (line in Coconut source)

                    return (Slight(), "a slight")  #78 (line in Coconut source)
                else:  #78 (line in Coconut source)
                    _coconut_match_check_0 = False  #78 (line in Coconut source)

        if not _coconut_match_check_0:  #79 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #79 (line in Coconut source)
            if TYPE_CHECKING:  #79 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #79 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #79 (line in Coconut source)
                x = _coconut_sentinel  #79 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #79 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #79 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_2  #79 (line in Coconut source)
                if not _coconut_match_kwargs:  #79 (line in Coconut source)
                    _coconut_match_check_0 = True  #79 (line in Coconut source)
            if _coconut_match_check_0:  #79 (line in Coconut source)
                x = _coconut_match_set_name_x  #79 (line in Coconut source)
                if x < 0.5:  #79 (line in Coconut source)

                    return (Moderate(), "a moderate")  #79 (line in Coconut source)
                else:  #79 (line in Coconut source)
                    _coconut_match_check_0 = False  #79 (line in Coconut source)

        if not _coconut_match_check_0:  #80 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #80 (line in Coconut source)
            if TYPE_CHECKING:  #80 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #80 (line in Coconut source)
            if _coconut_match_args_len == 1:  #80 (line in Coconut source)
                if not _coconut_match_kwargs:  #80 (line in Coconut source)
                    _coconut_match_check_0 = True  #80 (line in Coconut source)
            if _coconut_match_check_0:  #80 (line in Coconut source)

                return (Severe(), "a severe")  #80 (line in Coconut source)



        if _coconut_match_check_0 is False:  #75 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _effect_of:', _coconut_match_args, _coconut_match_kwargs)  #75 (line in Coconut source)




def countOutliers(outliers: Outliers) -> int:  #83 (line in Coconut source)
    """
    countOutliers :: Outliers -> Int64
    """  #86 (line in Coconut source)
    return sum(outliers[1:])  #87 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(countOutliers)  #83 (line in Coconut source)


@do  #90 (line in Coconut source)
async def analyseMean(sample: _coconut.typing.Sequence[float], iters: int) -> Criterion[float]:  #91 (line in Coconut source)
    """
    analyseMean :: Sample -> Int -> Criterion Double
    -- says what the mean is, and about outliers
    """  #95 (line in Coconut source)
    m = mean(sample)  #96 (line in Coconut source)
    await note("mean is %s (%d iterations)\n", secs(m), iters)  #97 (line in Coconut source)
    await noteOutliers(classifyOutliers(sample))  #98 (line in Coconut source)
    return pure(m)  #99 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(analyseMean)  #90 (line in Coconut source)


@do  #102 (line in Coconut source)
async def noteOutliers(outliers: Outliers) -> Criterion[Unit]:  #103 (line in Coconut source)
    """
    noteOutliers :: Outliers -> Criterion ()
    """  #106 (line in Coconut source)
    def percent(n: int) -> float:  #107 (line in Coconut source)
        return 100 * n / outliers.samplesSeen  #107 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(percent, None, lambda: {"int": lambda: int, "float": lambda: float})  #107 (line in Coconut source)


    count_ = countOutliers(outliers)  #108 (line in Coconut source)
    kinds = [  #109 (line in Coconut source)
        (outliers.lowSevere, 0, "low severe"), (outliers.lowMild, 1, "low mild"),  #110 (line in Coconut source)
        (outliers.highMild, 1, "high mild"), (outliers.highSevere, 0, "high severe")]  #111 (line in Coconut source)
    await when(count_ > 0, note(  #113 (line in Coconut source)
        "found %d outliers among %d samples (%.1f%%)\n%s", count_, outliers.samplesSeen,  #114 (line in Coconut source)
        percent(count_) if count_ else 0.0,  #115 (line in Coconut source)
        "".join((f"  {n} ({percent(n):.1f}%) {kind}\n" for n, least, kind in kinds if n and percent(n) > least))))  #116 (line in Coconut source)
    return pure(())  #118 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(noteOutliers)  #102 (line in Coconut source)


@_coconut_tco  #121 (line in Coconut source)
def scale(factor: float, analysis: SampleAnalysis) -> SampleAnalysis:  #121 (line in Coconut source)
    """
    scale :: Double -> SampleAnalysis -> SampleAnalysis
    -- the mean and the standard deviation, multiplied by a number
    """  #125 (line in Coconut source)
    return _coconut_tail_call_of(analysis._replace)(anMean=_scale(factor, analysis.anMean), anStdDev=_scale(factor, analysis.anStdDev))  #126 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scale)  #121 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #129 (line in Coconut source)
if TYPE_CHECKING:  #129 (line in Coconut source)
    _Analysis = _coconut.TypeAliasType("_Analysis", 'ExceptT[str, Criterion[T.Any], _coconut_typevar_A_0]', type_params=(_coconut_typevar_A_0,))  # type: _coconut.typing.TypeAlias  #129 (line in Coconut source)
else:  #129 (line in Coconut source)
    _Analysis = _coconut_type_alias('_Analysis', 'ExceptT[str, Criterion[T.Any], _coconut_typevar_A_0]', _coconut.globals(), None, None, (_coconut_typevar_A_0,))  #129 (line in Coconut source)



@do  #132 (line in Coconut source)
async def analyseSample(number: int, name: str, measured: _coconut.typing.Sequence[Measured]) -> _Analysis[Report]:  #133 (line in Coconut source)
    """
    analyseSample :: Int -> String -> Vector Measured -> ExceptT String Criterion Report
    """  #136 (line in Coconut source)
    config = await lift(getConfig)  #137 (line in Coconut source)
# (what's too short to say anything still counts for the regressions)
    times = measure((((lambda _coconut_obj: _coconut_obj.measTime) if TYPE_CHECKING else _coconut.operator.attrgetter("measTime"))), [rescale(m) for m in measured if m.measTime >= threshold])  #139 (line in Coconut source)
    if not times:  #140 (line in Coconut source)
        await throwE("every measurement was too short")  #141 (line in Coconut source)
    await lift(prolix(  #142 (line in Coconut source)
        "bootstrapping with %d of %d samples (%d%%)\n", len(times), len(measured), len(times) * 100 // len(measured)))  #143 (line in Coconut source)
    gen = await lift(getGen)  #145 (line in Coconut source)
    if TYPE_CHECKING:  #146 (line in Coconut source)
        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(regress(gen, predictors, responder, measured)) for [predictors, responder] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #147 (line in Coconut source)
    else:  #146 (line in Coconut source)
        @_coconut_tco  #146 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #146 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #146 (line in Coconut source)
            _coconut_match_check_1 = False  #146 (line in Coconut source)
            if TYPE_CHECKING:  #146 (line in Coconut source)
                _coconut_match_set_name_predictors = _coconut_sentinel  #146 (line in Coconut source)
                _coconut_match_set_name_responder = _coconut_sentinel  #146 (line in Coconut source)
                predictors = _coconut_sentinel  #146 (line in Coconut source)
                responder = _coconut_sentinel  #146 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #147 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #146 (line in Coconut source)
            if _coconut_match_args_len == 1:  #146 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0]  #146 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list) or _coconut.isinstance(_coconut_match_temp_3, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_3) == 2):  #146 (line in Coconut source)
                    _coconut_match_set_name_predictors = _coconut_match_temp_3[0]  #146 (line in Coconut source)
                    _coconut_match_set_name_responder = _coconut_match_temp_3[1]  #146 (line in Coconut source)
                    if not _coconut_match_kwargs:  #146 (line in Coconut source)
                        _coconut_match_check_1 = True  #146 (line in Coconut source)
            if _coconut_match_check_1:  #146 (line in Coconut source)
                predictors = _coconut_match_set_name_predictors  #146 (line in Coconut source)
                responder = _coconut_match_set_name_responder  #146 (line in Coconut source)
            if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_3, _coconut.str_like_types)):  #146 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'(def ((predictors, responder)) => regress(gen, predictors, responder, measured)),\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #146 (line in Coconut source)
            if _coconut_match_check_1 is False:  #146 (line in Coconut source)
                raise _coconut_FunctionMatchError('(def ((predictors, responder)) => regress(gen, predictors, responder, measured)),', _coconut_match_args, _coconut_match_kwargs)  #146 (line in Coconut source)
            return _coconut_tail_call_of(regress)(gen, predictors, responder, measured)  #147 (line in Coconut source)

    regressions = await mapM(  #146 (line in Coconut source)
        (((lambda _coconut_lambda_arg_0: ([(regress(gen, predictors, responder, measured)) for [predictors, responder] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)),  #147 (line in Coconut source)
        [(["iters",], "time"), *config.regressions])  #148 (line in Coconut source)
    resamples = await liftIO(resample(gen, [Mean(), StdDev()], config.resamples, times))  #150 (line in Coconut source)
    mean_, stdev = bootstrapBCA(config.confInterval, times, resamples)  #151 (line in Coconut source)
    xs, density = kde(128, times)  #152 (line in Coconut source)
    return pure(Report(  #153 (line in Coconut source)
        number, name, measureKeys, list(measured),  #154 (line in Coconut source)
        SampleAnalysis(regressions, mean_, stdev, outlierVariance(mean_, stdev, len(measured))),  #155 (line in Coconut source)
        classifyOutliers(times), [KDE("time", list(xs), list(density)),]))  #156 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(analyseSample)  #132 (line in Coconut source)


@do  #160 (line in Coconut source)
async def regress(gen: T.Any, predictors: _coconut.typing.Sequence[str], responder: str, measured: _coconut.typing.Sequence[Measured]) -> _Analysis[Regression]:  #161 (line in Coconut source)
    """
    regress :: GenIO -> [String] -> String -> Vector Measured -> ExceptT String Criterion Regression
    """  #164 (line in Coconut source)
    if not measured:  #165 (line in Coconut source)
        await throwE("no measurements")  #166 (line in Coconut source)
    accessors = await except_(validateAccessors(predictors, responder))  #167 (line in Coconut source)
    missing = [name for name, get in accessors if get(measured[0]) == Nothing()]  #168 (line in Coconut source)
    if missing:  #169 (line in Coconut source)
        await throwE(f"no data available for {_names(missing)}")  #170 (line in Coconut source)
    config = await lift(getConfig)  #171 (line in Coconut source)
    responses, *values = [  #172 (line in Coconut source)
        [x for m in measured for x in get(m)] for _, get in accessors]  #173 (line in Coconut source)
    coefficients, r2 = await liftIO(  #175 (line in Coconut source)
        bootstrapRegress(gen, config.resamples, config.confInterval, olsRegress, values, responses))  #176 (line in Coconut source)
    return pure(Regression(responder, dict(zip([*predictors, "y"], coefficients)), r2))  #178 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(regress)  #160 (line in Coconut source)


@_coconut_tco  #181 (line in Coconut source)
def resolveAccessors(names: _coconut.typing.Sequence[str]) -> Either[str, T.List[(_coconut.typing.Tuple[str, _Accessor])]]:  #181 (line in Coconut source)
    """
    resolveAccessors :: [String] -> Either String [(String, Measured -> Maybe Double)]
    """  #184 (line in Coconut source)
    _coconut_where_unknown_0 = [name for name in names if name not in measureAccessors]  #186 (line in Coconut source)


    if _coconut_where_unknown_0:  #185 (line in Coconut source)
        return _coconut_tail_call_of(Left)(f"unknown metric {_names(_coconut_where_unknown_0)}")  #185 (line in Coconut source)
    return _coconut_tail_call_of(Right)([(x, measureAccessors[x][0]) for x in names])  #185 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(resolveAccessors)  #181 (line in Coconut source)


@_coconut_tco  #189 (line in Coconut source)
def validateAccessors(predictors: _coconut.typing.Sequence[str], responder: str) -> Either[str, T.List[(_coconut.typing.Tuple[str, _Accessor])]]:  #189 (line in Coconut source)
    """
    validateAccessors :: [String] -> String -> Either String [(String, Measured -> Maybe Double)]
    -- the responder's is first
    """  #193 (line in Coconut source)
    _coconut_where_names_0 = [responder, *predictors]  #199 (line in Coconut source)
    _coconut_where_repeated_0 = sorted({name for name in _coconut_where_names_0 if _coconut_where_names_0.count(name) > 1})  #200 (line in Coconut source)


    if not predictors:  #195 (line in Coconut source)
        return _coconut_tail_call_of(Left)("no predictors specified")  #195 (line in Coconut source)
    if _coconut_where_repeated_0:  #196 (line in Coconut source)
        return _coconut_tail_call_of(Left)(f"duplicated metric {_names(_coconut_where_repeated_0)}")  #196 (line in Coconut source)
    return _coconut_tail_call_of(resolveAccessors)(_coconut_where_names_0)  #197 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(validateAccessors)  #189 (line in Coconut source)


def _names(names: _coconut.typing.Sequence[str]) -> str:  #203 (line in Coconut source)
    return ", ".join((f'"{name}"' for name in names))  #203 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_names)  #203 (line in Coconut source)


__all__ = [  #206 (line in Coconut source)
    "classifyOutliers",  #207 (line in Coconut source)
    "outlierVariance",  #208 (line in Coconut source)
    "countOutliers",  #209 (line in Coconut source)
    "analyseMean",  #210 (line in Coconut source)
    "noteOutliers",  #211 (line in Coconut source)
    "scale",  #212 (line in Coconut source)
    "analyseSample",  #213 (line in Coconut source)
    "regress",  #214 (line in Coconut source)
    "resolveAccessors",  #215 (line in Coconut source)
    "validateAccessors"]  #216 (line in Coconut source)
