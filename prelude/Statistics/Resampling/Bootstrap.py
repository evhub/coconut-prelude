#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xcdf49d2a

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../prelude-source/Statistics/Resampling/Bootstrap.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Statistics.Resampling.Bootstrap (the statistics package): confidence intervals
from Statistics.Resampling's results.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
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



import math as _math  #6 (line in Coconut source)
if TYPE_CHECKING:  #7 (line in Coconut source)
    import typing as T  #7 (line in Coconut source)
else:  #7 (line in Coconut source)
    try:  #7 (line in Coconut source)
        T = _coconut.typing  #7 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #7 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #7 (line in Coconut source)

from prelude.Data.Vector import Vector  #9 (line in Coconut source)
from prelude.Statistics.Distribution import cumulative  #10 (line in Coconut source)
from prelude.Statistics.Distribution import quantile  #10 (line in Coconut source)
from prelude.Statistics.Distribution.Normal import standard  #11 (line in Coconut source)
from prelude.Statistics.Resampling.Internal import Bootstrap  #12 (line in Coconut source)
from prelude.Statistics.Resampling.Internal import Estimator  #12 (line in Coconut source)
from prelude.Statistics.Resampling.Internal import jackknife  #12 (line in Coconut source)
from prelude.Statistics.Sample import mean  #13 (line in Coconut source)
from prelude.Statistics.Types import CL  #14 (line in Coconut source)
from prelude.Statistics.Types import ConfInt  #14 (line in Coconut source)
from prelude.Statistics.Types import Estimate  #14 (line in Coconut source)
from prelude.Statistics.Types import estimateFromErr  #14 (line in Coconut source)
from prelude.Statistics.Types import estimateFromInterval  #14 (line in Coconut source)
from prelude.Statistics.Types import significanceLevel  #14 (line in Coconut source)


if TYPE_CHECKING:  #19 (line in Coconut source)
    _Result = _coconut.TypeAliasType("_Result", '(_coconut.typing.Tuple[Estimator, Bootstrap[Vector[float], float]])')  # type: _coconut.typing.TypeAlias  #19 (line in Coconut source)
else:  #19 (line in Coconut source)
    _Result = _coconut_type_alias('_Result', '(_coconut.typing.Tuple[Estimator, Bootstrap[Vector[float], float]])', _coconut.globals())  #19 (line in Coconut source)



def bootstrapBCA(  #22 (line in Coconut source)
    cl: CL[float],  #23 (line in Coconut source)
    xs: _coconut.typing.Sequence[float],  #24 (line in Coconut source)
    results: _coconut.typing.Sequence[_Result]  #25 (line in Coconut source)
    ) -> T.List[Estimate[ConfInt[float], float]]:  #26 (line in Coconut source)
    """
    bootstrapBCA :: CL Double -> Sample -> [(Estimator, Bootstrap Vector Double)] -> [Estimate ConfInt Double]
    -- bias-corrected and accelerated, which is better for statistics whose
    --  distribution isn't symmetric
    """  #31 (line in Coconut source)
    return [_corrected(cl, xs, est, b) for est, b in results]  #32 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bootstrapBCA)  #22 (line in Coconut source)


@_coconut_tco  #35 (line in Coconut source)
def _corrected(  #35 (line in Coconut source)
    cl: CL[float],  #36 (line in Coconut source)
    xs: _coconut.typing.Sequence[float],  #37 (line in Coconut source)
    est: Estimator,  #38 (line in Coconut source)
    b: Bootstrap[Vector[float], float]  #39 (line in Coconut source)
    ) -> Estimate[ConfInt[float], float]:  #40 (line in Coconut source)
    n = len(b.resamples)  #41 (line in Coconut source)
    bias = quantile(standard, sum((1 for x in b.resamples if x < b.fullSample)) / n)  #42 (line in Coconut source)
    if len(xs) == 1 or not _math.isfinite(bias):  #43 (line in Coconut source)
        return _coconut_tail_call_of(estimateFromErr)(b.fullSample, (0.0, 0.0), cl)  #44 (line in Coconut source)
    without = jackknife(est, xs)  #45 (line in Coconut source)
    m = mean(without)  #46 (line in Coconut source)
    squares = sum(((m - x)**2 for x in without))  #47 (line in Coconut source)
    acceleration = sum(((m - x)**3 for x in without)) / (6 * squares**1.5)  #48 (line in Coconut source)
    z = quantile(standard, significanceLevel(cl) / 2)  #49 (line in Coconut source)

    def bound(b1: float) -> float:  #51 (line in Coconut source)
        _coconut_where_corrected_0 = bias + b1 / (1 - acceleration * b1)  #55 (line in Coconut source)

        return b.resamples[  #52 (line in Coconut source)
            min(n - 1, max(0, round(n * cumulative(standard, _coconut_where_corrected_0))))]  #53 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(bound, None, lambda: {"float": lambda: float})  #51 (line in Coconut source)


    return _coconut_tail_call_of(estimateFromInterval)(b.fullSample, (bound(bias + z), bound(bias - z)), cl)  #57 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_corrected)  #35 (line in Coconut source)


@_coconut_tco  #60 (line in Coconut source)
def basicBootstrap(  #60 (line in Coconut source)
    cl: CL[float],  #61 (line in Coconut source)
    b: Bootstrap[Vector[float], float]  #62 (line in Coconut source)
    ) -> Estimate[ConfInt[float], float]:  #63 (line in Coconut source)
    """
    basicBootstrap :: (Vector v a, Ord a, Num a) => CL Double -> Bootstrap v a -> Estimate ConfInt a
    -- the quantiles of the results
    """  #67 (line in Coconut source)
    return _coconut_tail_call_of(estimateFromInterval)(b.fullSample, _middle(cl, b.resamples), cl)  #68 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(basicBootstrap)  #60 (line in Coconut source)


def _middle(cl: CL[float], xs: _coconut.typing.Sequence[float]) -> (_coconut.typing.Tuple[float, float]):  #71 (line in Coconut source)
    """What the middle of xs is between, leaving out as many on each side as the confidence level says."""  #72 (line in Coconut source)
    _coconut_where_ys_0 = sorted(xs)  #74 (line in Coconut source)
    _coconut_where_cut_0 = len(_coconut_where_ys_0) * significanceLevel(cl) / 2  #75 (line in Coconut source)
    def _coconut_lambda_0(i: int) -> int:  #76 (line in Coconut source)
        return max(0, min(len(_coconut_where_ys_0) - 1, i))  #76 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_0, None, lambda: {"int": lambda: int})  #76 (line in Coconut source)



    _coconut_where_bounded_0 = (_coconut_lambda_0)  #76 (line in Coconut source)


    return (_coconut_where_ys_0[_coconut_where_bounded_0(round(_coconut_where_cut_0))], _coconut_where_ys_0[_coconut_where_bounded_0(int(len(_coconut_where_ys_0) - _coconut_where_cut_0))])  #73 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_middle)  #71 (line in Coconut source)


__all__ = [  #79 (line in Coconut source)
    "bootstrapBCA",  #80 (line in Coconut source)
    "basicBootstrap"]  #81 (line in Coconut source)
