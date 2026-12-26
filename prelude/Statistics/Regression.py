#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xef902580

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../prelude-source/Statistics/Regression.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Statistics.Regression (the statistics package): multiple linear regression.

    (a, b, c), r2 = olsRegress([xs, ys], zs)       # z is about a * x + b * y + c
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



if TYPE_CHECKING:  #7 (line in Coconut source)
    import typing as T  #7 (line in Coconut source)
else:  #7 (line in Coconut source)
    try:  #7 (line in Coconut source)
        T = _coconut.typing  #7 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #7 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #7 (line in Coconut source)
import math as _math  #8 (line in Coconut source)

from prelude.base.classes import bind  #10 (line in Coconut source)
from prelude.base.io import IO  #11 (line in Coconut source)
from prelude.base.types import error  #12 (line in Coconut source)
from prelude.Control.Concurrent import getNumCapabilities  #13 (line in Coconut source)
from prelude.Control.Concurrent.Async import forConcurrently  #14 (line in Coconut source)
from prelude.Control.Monad import replicateM  #15 (line in Coconut source)
from prelude.Data.Vector import Vector  #16 (line in Coconut source)
from prelude.Statistics.Internal import _total  #17 (line in Coconut source)
from prelude.Statistics.Matrix import Matrix  #18 (line in Coconut source)
from prelude.Statistics.Matrix import dimension  #18 (line in Coconut source)
from prelude.Statistics.Matrix import fromColumns  #18 (line in Coconut source)
from prelude.Statistics.Matrix import multiplyV  #18 (line in Coconut source)
from prelude.Statistics.Matrix import row  #18 (line in Coconut source)
from prelude.Statistics.Matrix import transpose  #18 (line in Coconut source)
from prelude.Statistics.Matrix import unsafeIndex  #18 (line in Coconut source)
from prelude.Statistics.Matrix.Algorithms import qr  #27 (line in Coconut source)
from prelude.Statistics.Resampling.Internal import _balance  #28 (line in Coconut source)
from prelude.Statistics.Resampling.Internal import _indices  #28 (line in Coconut source)
from prelude.Statistics.Resampling.Internal import splitGen  #28 (line in Coconut source)
from prelude.Statistics.Resampling.Bootstrap import _middle  #29 (line in Coconut source)
from prelude.Statistics.Sample import mean  #30 (line in Coconut source)
from prelude.Statistics.Types import CL  #31 (line in Coconut source)
from prelude.Statistics.Types import ConfInt  #31 (line in Coconut source)
from prelude.Statistics.Types import Estimate  #31 (line in Coconut source)
from prelude.Statistics.Types import estimateFromInterval  #31 (line in Coconut source)
from prelude.System.Random.MWC import Gen  #32 (line in Coconut source)


@_coconut_tco  #35 (line in Coconut source)
def olsRegress(preds: _coconut.typing.Sequence[_coconut.typing.Sequence[float]], resps: _coconut.typing.Sequence[float]) -> (_coconut.typing.Tuple[Vector[float], float]):  #35 (line in Coconut source)
    """
    olsRegress :: [Vector] -> Vector -> (Vector, Double)
    -- the coefficients of each predictor, and a constant, that a linear
    --  combination of them is nearest to resps with; and its rSquare
    """  #40 (line in Coconut source)
    if not preds:  #41 (line in Coconut source)
        return _coconut_tail_call_of(error)("olsRegress: no predictors given")  #42 (line in Coconut source)
    elif any((len(xs) != len(resps) for xs in preds)):  #43 (line in Coconut source)
        return _coconut_tail_call_of(error)(  #44 (line in Coconut source)
            f"olsRegress: responder/predictor length mismatch {(len(resps), list(map(len, preds)))}")  #45 (line in Coconut source)
    m = fromColumns([*preds, (1.0,) * len(resps)])  #47 (line in Coconut source)
    coefficients = ols(m, resps)  #48 (line in Coconut source)
    return (coefficients, rSquare(m, resps, coefficients))  #49 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(olsRegress)  #35 (line in Coconut source)


@_coconut_tco  #52 (line in Coconut source)
def ols(a: Matrix, b: _coconut.typing.Sequence[float]) -> Vector[float]:  #52 (line in Coconut source)
    """
    ols :: Matrix -> Vector -> Vector
    -- the x that a @ x is nearest to b for, by ordinary least squares
    """  #56 (line in Coconut source)
    _coconut_where_q_0, _coconut_where_r_0 = qr(a) if a.rows >= a.cols else (a, a)  #62 (line in Coconut source)


    if a.rows >= a.cols:  #59 (line in Coconut source)
        return _coconut_tail_call_of(_solve)(_coconut_where_r_0, multiplyV(transpose(_coconut_where_q_0), b))  #58 (line in Coconut source)
    return _coconut_tail_call_of(error)(f"ols: fewer rows than columns {dimension(a)}")  #60 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(ols)  #52 (line in Coconut source)


def _solve(r: Matrix, b: _coconut.typing.Sequence[float]) -> Vector[float]:  #65 (line in Coconut source)
    """The x that r @ x is b for, where r is upper triangular, from the last one to the first."""  #66 (line in Coconut source)
    _coconut_where_no_results_0: Vector[float] = ()  #68 (line in Coconut source)

    def _coconut_where_prepended_0(xs: Vector[float], i: int) -> Vector[float]:  #70 (line in Coconut source)
        return (  #71 (line in Coconut source)
            (b[i] - _total(map((_coconut.operator.mul), row(r, i)[i + 1:], xs))) / unsafeIndex(r, i, i),  #72 (line in Coconut source)
            *xs)  #73 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_prepended_0, None, lambda: {"Vector": lambda: Vector, "float": lambda: float, "int": lambda: int})  #70 (line in Coconut source)


    return reduce(_coconut_where_prepended_0, reversed(range(r.rows)), _coconut_where_no_results_0)  #67 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_solve)  #65 (line in Coconut source)


def rSquare(a: Matrix, b: _coconut.typing.Sequence[float], x: _coconut.typing.Sequence[float]) -> float:  #77 (line in Coconut source)
    """
    rSquare :: Matrix -> Vector -> Vector -> Double
    -- how much of b's variance a @ x accounts for, at most 1. If it doesn't
    --  have any, that's NaN
    """  #82 (line in Coconut source)
    _coconut_where_m_0 = mean(b)  #88 (line in Coconut source)
    _coconut_where_total_0 = _total([(y - _coconut_where_m_0)**2 for y in b])  #89 (line in Coconut source)


    return (  #83 (line in Coconut source)
        1 - _total([(y - p)**2 for y, p in zip(b, multiplyV(a, x))]) / _coconut_where_total_0 if  #84 (line in Coconut source)
        _coconut_where_total_0 else _math.nan)  #86 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(rSquare)  #77 (line in Coconut source)


if TYPE_CHECKING:  #92 (line in Coconut source)
    _Regression = _coconut.TypeAliasType("_Regression", '_coconut.typing.Callable[[_coconut.typing.Sequence[_coconut.typing.Sequence[float]], _coconut.typing.Sequence[float]], (_coconut.typing.Tuple[Vector[float], float])]')  # type: _coconut.typing.TypeAlias  #92 (line in Coconut source)
else:  #92 (line in Coconut source)
    _Regression = _coconut_type_alias('_Regression', '_coconut.typing.Callable[[_coconut.typing.Sequence[_coconut.typing.Sequence[float]], _coconut.typing.Sequence[float]], (_coconut.typing.Tuple[Vector[float], float])]', _coconut.globals())  #92 (line in Coconut source)



@_coconut_tco  #95 (line in Coconut source)
def bootstrapRegress(  #95 (line in Coconut source)
    gen: Gen,  #96 (line in Coconut source)
    n: int,  #97 (line in Coconut source)
    cl: CL[float],  #98 (line in Coconut source)
    regress: _Regression,  #99 (line in Coconut source)
    preds: _coconut.typing.Sequence[_coconut.typing.Sequence[float]],  #100 (line in Coconut source)
    resps: _coconut.typing.Sequence[float]  #101 (line in Coconut source)
    ) -> IO[(_coconut.typing.Tuple[Vector[Estimate[ConfInt[float], float]], Estimate[ConfInt[float], float]])]:  #102 (line in Coconut source)
    """
    bootstrapRegress :: GenIO -> Int -> CL Double -> ([Vector] -> Vector -> (Vector, Double)) -> [Vector] -> Vector -> IO (Vector (Estimate ConfInt Double), Estimate ConfInt Double)
    -- confidence intervals of a regression's coefficients and rSquare, from n
    --  samples of the points
    """  #107 (line in Coconut source)
    if n < 1:  #108 (line in Coconut source)
        return _coconut_tail_call_of(error)("bootstrapRegress: number of resamples must be positive")  #109 (line in Coconut source)
    elif any((len(xs) != len(resps) for xs in preds)):  #110 (line in Coconut source)
        return _coconut_tail_call_of(error)("bootstrapRegress: every vector must have the same length")  #111 (line in Coconut source)

    @_coconut_tco  #113 (line in Coconut source)
    def again(ks: _coconut.typing.Sequence[int]) -> (_coconut.typing.Tuple[Vector[float], float]):  #113 (line in Coconut source)
        return _coconut_tail_call_of(regress)([[xs[k] for k in ks] for xs in preds], [resps[k] for k in ks])  #114 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(again, None, lambda: {"_coconut": lambda: _coconut, "int": lambda: int, "Vector": lambda: Vector, "float": lambda: float})  #113 (line in Coconut source)


    @_coconut_tco  #116 (line in Coconut source)
    def estimated(x: float, xs: _coconut.typing.Sequence[float]) -> Estimate[ConfInt[float], float]:  #116 (line in Coconut source)
        return _coconut_tail_call_of(estimateFromInterval)(x, _middle(cl, xs), cl)  #117 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(estimated, None, lambda: {"float": lambda: float, "_coconut": lambda: _coconut, "Estimate": lambda: Estimate, "ConfInt": lambda: ConfInt})  #116 (line in Coconut source)


    def summarized(results: _coconut.typing.Sequence[(_coconut.typing.Tuple[Vector[float], float])]) -> T.Any:  #119 (line in Coconut source)
        _coconut_where_coefficients_0, _coconut_where_r2_0 = regress(preds, resps)  #127 (line in Coconut source)

        return (  #120 (line in Coconut source)
            tuple(  #121 (line in Coconut source)
                (estimated(c, [cs[i] for cs, _ in results])  #122 (line in Coconut source)
                for i, c in enumerate(_coconut_where_coefficients_0))),  #123 (line in Coconut source)
            estimated(_coconut_where_r2_0, [r for _, r in results]))  #125 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(summarized, None, lambda: {"_coconut": lambda: _coconut, "Vector": lambda: Vector, "float": lambda: float, "T": lambda: T})  #119 (line in Coconut source)


    def _coconut_lambda_builder_0(_coconut_lambda_locals_0, _coconut_lambda_refs_0):  #129 (line in Coconut source)
        if TYPE_CHECKING:  #129 (line in Coconut source)
            gens = _coconut.typing.cast(_coconut.typing.Any, None)  #129 (line in Coconut source)
        else:  #129 (line in Coconut source)
            try: gens = _coconut_lambda_locals_0['gens'] if 'gens' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[0]()  #129 (line in Coconut source)
            except _coconut.NameError: pass  #129 (line in Coconut source)
        if TYPE_CHECKING:  #129 (line in Coconut source)
            _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(replicateM(m, (fmap)(again, _indices(g, len(resps))))) for [g, m] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #134 (line in Coconut source)
        else:  #129 (line in Coconut source)
            @_coconut_tco  #129 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #129 (line in Coconut source)
            def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #129 (line in Coconut source)
                if TYPE_CHECKING:  #129 (line in Coconut source)
                    _coconut_match_set_name_g = _coconut_sentinel  #129 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_sentinel  #129 (line in Coconut source)
                    g = _coconut_sentinel  #129 (line in Coconut source)
                    m = _coconut_sentinel  #129 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #134 (line in Coconut source)

                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #129 (line in Coconut source)
                if not (_coconut_match_args_len == 1):  #129 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((g, m))', _coconut_match_args, _coconut_match_kwargs)  #129 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #129 (line in Coconut source)
                if not (((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_0) == 2)):  #129 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((g, m))', _coconut_match_args, _coconut_match_kwargs)  #129 (line in Coconut source)
                _coconut_match_set_name_g = _coconut_match_temp_0[0]  #129 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_temp_0[1]  #129 (line in Coconut source)
                if _coconut_match_kwargs:  #129 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((g, m))', _coconut_match_args, _coconut_match_kwargs)  #129 (line in Coconut source)
                g = _coconut_match_set_name_g  #129 (line in Coconut source)
                m = _coconut_match_set_name_m  #129 (line in Coconut source)
                if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #129 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((g, m))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #129 (line in Coconut source)
                return _coconut_tail_call_of(replicateM)(m, (fmap)(again, _indices(g, len(resps))))  #134 (line in Coconut source)

        return _coconut_lambda_0  #129 (line in Coconut source)
    return (  #129 (line in Coconut source)
        (fmap)(_coconut_base_compose(flatten, (list, 0, False), (summarized, 0, False)),  #136 (line in Coconut source)
        (bind)(  #132 (line in Coconut source)
        (bind)(getNumCapabilities, (lambda k: splitGen(k, gen))),  #131 (line in Coconut source)
        (lambda gens: forConcurrently(  #132 (line in Coconut source)
            list(zip(gens, _balance(len(gens), n))),  #133 (line in Coconut source)
            (((lambda _coconut_lambda_arg_0: ([(replicateM(m, (fmap)(again, _indices(g, len(resps))))) for [g, m] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_builder_0(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: gens, ))))))))))  #134 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bootstrapRegress)  #95 (line in Coconut source)


__all__ = [  #140 (line in Coconut source)
    "olsRegress",  #141 (line in Coconut source)
    "ols",  #142 (line in Coconut source)
    "rSquare",  #143 (line in Coconut source)
    "bootstrapRegress"]  #144 (line in Coconut source)
