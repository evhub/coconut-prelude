#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x1e23d39f

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Statistics/Test/MannWhitneyU.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Statistics.Test.MannWhitneyU (the statistics package): the Mann-Whitney U test
(or the Wilcoxon rank-sum test), of whether numbers from one distribution are
usually greater than those from another.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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



import math as _math  #7 (line in Coconut source)
if TYPE_CHECKING:  #8 (line in Coconut source)
    import typing as T  #8 (line in Coconut source)
else:  #8 (line in Coconut source)
    try:  #8 (line in Coconut source)
        T = _coconut.typing  #8 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #8 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #8 (line in Coconut source)

from prelude.base.types import Just  #10 (line in Coconut source)
from prelude.base.types import Maybe  #10 (line in Coconut source)
from prelude.base.types import nothing  #10 (line in Coconut source)
from prelude.Numeric.SpecFunctions import choose  #11 (line in Coconut source)
from prelude.Statistics.Distribution import quantile  #12 (line in Coconut source)
from prelude.Statistics.Distribution.Normal import standard  #13 (line in Coconut source)
from prelude.Statistics.Types import PValue  #14 (line in Coconut source)
from prelude.Statistics.Types import pValue  #14 (line in Coconut source)
from prelude.Statistics.Test.Internal import rankUnsorted  #15 (line in Coconut source)
from prelude.Statistics.Test.Types import AGreater  #16 (line in Coconut source)
from prelude.Statistics.Test.Types import BGreater  #16 (line in Coconut source)
from prelude.Statistics.Test.Types import NotSignificant  #16 (line in Coconut source)
from prelude.Statistics.Test.Types import PositionTest  #16 (line in Coconut source)
from prelude.Statistics.Test.Types import SamplesDiffer  #16 (line in Coconut source)
from prelude.Statistics.Test.Types import Significant  #16 (line in Coconut source)
from prelude.Statistics.Test.Types import Test  #16 (line in Coconut source)
from prelude.Statistics.Test.Types import TestResult  #16 (line in Coconut source)
from prelude.Statistics.Test.Types import isSignificant  #16 (line in Coconut source)
from prelude.Statistics.Test.Types import significant  #16 (line in Coconut source)


def wilcoxonRankSums(xs: _coconut.typing.Sequence[T.Any], ys: _coconut.typing.Sequence[T.Any]) -> (_coconut.typing.Tuple[float, float]):  #22 (line in Coconut source)
    """
    wilcoxonRankSums :: (Ord a, Unbox a) => Vector a -> Vector a -> (Double, Double)
    -- the sums of each sample's ranks among both
    """  #26 (line in Coconut source)
    _coconut_where_ranks_0 = rankUnsorted([*xs, *ys])  #28 (line in Coconut source)


    return (sum(_coconut_where_ranks_0[:len(xs)]), sum(_coconut_where_ranks_0[len(xs):]))  #27 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(wilcoxonRankSums)  #22 (line in Coconut source)


def mannWhitneyU(xs: _coconut.typing.Sequence[T.Any], ys: _coconut.typing.Sequence[T.Any]) -> (_coconut.typing.Tuple[float, float]):  #31 (line in Coconut source)
    """
    mannWhitneyU :: (Ord a, Unbox a) => Vector a -> Vector a -> (Double, Double)
    -- in how many pairs of one from each sample the first, and the second, is
    --  greater
    """  #36 (line in Coconut source)
    _coconut_where_r1_0, _coconut_where_r2_0 = wilcoxonRankSums(xs, ys)  #38 (line in Coconut source)


    return (_coconut_where_r1_0 - len(xs) * (len(xs) + 1) / 2, _coconut_where_r2_0 - len(ys) * (len(ys) + 1) / 2)  #37 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(mannWhitneyU)  #31 (line in Coconut source)


def _arrangements(m: int, n: int) -> T.List[int]:  #41 (line in Coconut source)
    """How many ways there are to arrange m and n numbers so that U is 0, 1, ..., m * n."""  #42 (line in Coconut source)
    # the coefficients of a Gaussian binomial: the product of (1 - x^(n + i)) / (1 - x^i)
    size = m * n + 1  #44 (line in Coconut source)

    def times(cs: T.List[int], i: int) -> T.List[int]:  #46 (line in Coconut source)
        return [c - (cs[k - (n + i)] if k >= n + i else 0) for k, c in enumerate(cs)]  #47 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(times, None, lambda: {"T": lambda: T, "int": lambda: int})  #46 (line in Coconut source)


    def over_(cs: T.List[int], i: int) -> T.List[int]:  #49 (line in Coconut source)
        # (adding up every ith coefficient)
        _coconut_where_columns_0 = [list(scan((_coconut.operator.add), cs[start::i])) for start in range(i)]  #52 (line in Coconut source)

        return [_coconut_where_columns_0[k % i][k // i] for k in range(size)]  #51 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(over_, None, lambda: {"T": lambda: T, "int": lambda: int})  #49 (line in Coconut source)


    return reduce(  #54 (line in Coconut source)
        lambda cs, i: over_(times(cs, i), i), range(1, m + 1), [1,] + [0,] * (size - 1))  #55 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_arrangements)  #41 (line in Coconut source)


@_coconut_tco  #59 (line in Coconut source)
def mannWhitneyUCriticalValue(sizes: (_coconut.typing.Tuple[int, int]), p: PValue[float]) -> Maybe[int]:  #59 (line in Coconut source)
    """
    mannWhitneyUCriticalValue :: (Int, Int) -> PValue Double -> Maybe Int
    -- the greatest U that's significant, for samples of these sizes in a
    --  one-tailed test. Nothing if none is.
    """  #64 (line in Coconut source)
    m, n = min(sizes), max(sizes)  #65 (line in Coconut source)
    if m < 1:  #66 (line in Coconut source)
        return nothing  #67 (line in Coconut source)
    limit = choose(m + n, n) * pValue(p)  #68 (line in Coconut source)
    fewer = sum((1 for _ in takewhile((_coconut_complex_partial(_coconut.operator.le, {1: limit}, 2, ())), scan((_coconut.operator.add), _arrangements(m, n)))))  #69 (line in Coconut source)
    if fewer:  #70 (line in Coconut source)
        return _coconut_tail_call_of(Just)(fewer - 1)  #70 (line in Coconut source)
    return nothing  #70 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mannWhitneyUCriticalValue)  #59 (line in Coconut source)


if TYPE_CHECKING:  #73 (line in Coconut source)
    def _tails(test: PositionTest, us: (_coconut.typing.Tuple[float, float]), p: float) -> (_coconut.typing.Tuple[float, float]):  #73 (line in Coconut source)
        """What of U for the null hypothesis and the p-value has to be small enough."""  #73 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #73 (line in Coconut source)
            if _coconut.isinstance(test, _coconut.unhandled_data_type(AGreater, 0)[0] or AGreater) and (_coconut.isinstance(test, _coconut.unhandled_data_type(BGreater, 0)[0] or BGreater) or _coconut.isinstance(test, _coconut.unhandled_data_type(SamplesDiffer, 0)[0] or SamplesDiffer)) or _coconut.isinstance(test, _coconut.unhandled_data_type(BGreater, 0)[0] or BGreater) and _coconut.isinstance(test, _coconut.unhandled_data_type(SamplesDiffer, 0)[0] or SamplesDiffer):  #73 (line in Coconut source)
                pass  #73 (line in Coconut source)
            elif _coconut.isinstance(test, _coconut.unhandled_data_type(AGreater, 0)[0] or AGreater):  #73 (line in Coconut source)
                _coconut.match_unhandled(test)  #73 (line in Coconut source)
                if _coconut.isinstance(us, _coconut.tuple) and _coconut.len(us) == 2:  #73 (line in Coconut source)
                    pass  #73 (line in Coconut source)
                else:  #73 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut.tuple_leftover(us, us if not _coconut.isinstance(us, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #73 (line in Coconut source)
            elif _coconut.isinstance(test, _coconut.unhandled_data_type(BGreater, 0)[0] or BGreater):  #73 (line in Coconut source)
                _coconut.match_unhandled(test)  #73 (line in Coconut source)
                if _coconut.isinstance(us, _coconut.tuple) and _coconut.len(us) == 2:  #73 (line in Coconut source)
                    pass  #73 (line in Coconut source)
                else:  #73 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut.tuple_leftover(us, us if not _coconut.isinstance(us, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #73 (line in Coconut source)
            elif _coconut.isinstance(test, _coconut.unhandled_data_type(SamplesDiffer, 0)[0] or SamplesDiffer):  #73 (line in Coconut source)
                _coconut.match_unhandled(test)  #73 (line in Coconut source)
                if _coconut.isinstance(us, _coconut.tuple) and _coconut.len(us) == 2:  #73 (line in Coconut source)
                    pass  #73 (line in Coconut source)
                else:  #73 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut.tuple_leftover(us, us if not _coconut.isinstance(us, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #73 (line in Coconut source)
            else:  #73 (line in Coconut source)
                _coconut.match_must_be_total(test)  #73 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, AGreater, 'AGreater', 0)  # type: _coconut_matched_fields  #76 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, BGreater, 'BGreater', 0)  # type: _coconut_matched_fields  #77 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, SamplesDiffer, 'SamplesDiffer', 0)  # type: _coconut_matched_fields  #78 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(AGreater, _coconut.typing.cast(AGreater, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #76 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((us,)))  #76 (line in Coconut source)
        _coconut_case_item_0 = us  #76 (line in Coconut source)
        if _coconut.is_instance(test, _coconut_case_instance_0) and _coconut.bool():  #76 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, _coconut.abc.Sequence)  #76 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_0) == 2  #76 (line in Coconut source)
            _coconut_case_u2_0 = _coconut_case_item_0[1]  # pyright: ignore[reportGeneralTypeIssues]  #76 (line in Coconut source)
            return (_coconut_case_u2_0, p)  #76 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(BGreater, _coconut.typing.cast(BGreater, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #77 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((us,)))  #77 (line in Coconut source)
        _coconut_case_item_1 = us  #77 (line in Coconut source)
        if _coconut.is_instance(test, _coconut_case_instance_1) and _coconut.bool():  #77 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, _coconut.abc.Sequence)  #77 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_1) == 2  #77 (line in Coconut source)
            _coconut_case_u1_0 = _coconut_case_item_1[0]  # pyright: ignore[reportGeneralTypeIssues]  #77 (line in Coconut source)
            return (_coconut_case_u1_0, p)  #77 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(SamplesDiffer, _coconut.typing.cast(SamplesDiffer, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #78 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((us,)))  #78 (line in Coconut source)
        _coconut_case_item_2 = us  #78 (line in Coconut source)
        if _coconut.is_instance(test, _coconut_case_instance_2) and _coconut.bool():  #78 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_2, _coconut.abc.Sequence)  #78 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_2) == 2  #78 (line in Coconut source)
            _coconut_case_u1_1 = _coconut_case_item_2[0]  # pyright: ignore[reportGeneralTypeIssues]  #78 (line in Coconut source)
            _coconut_case_u2_1 = _coconut_case_item_2[1]  # pyright: ignore[reportGeneralTypeIssues]  #78 (line in Coconut source)
            return (min(_coconut_case_u1_1, _coconut_case_u2_1), p / 2)  #78 (line in Coconut source)


        raise _coconut.NotImplementedError  #73 (line in Coconut source)
else:  #73 (line in Coconut source)
    @_coconut_match_params('2 test, us, p', {"test": 'PositionTest', "us": '(_coconut.typing.Tuple[float, float])', "p": 'float', "return": '(_coconut.typing.Tuple[float, float])'})  #73 (line in Coconut source)
    def _tails(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #73 (line in Coconut source)
        """What of U for the null hypothesis and the p-value has to be small enough."""  #73 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #73 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #73 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #73 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #73 (line in Coconut source)
        if not _coconut_match_check_0:  #76 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #76 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("p" in _coconut_match_kwargs)):  #76 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #76 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1]  #76 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("p")  #76 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_0, AGreater if TYPE_CHECKING or _coconut_type(AGreater) is _coconut_type else _coconut_checkable(AGreater))) and ((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_1) == 2):  #76 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_0, AGreater, 'AGreater', 0)  # type: _coconut_matched_fields  #76 (line in Coconut source)
                    _coconut_match_set_name_u2 = _coconut_match_temp_1[1]  #76 (line in Coconut source)
                    _coconut_match_set_name_p = _coconut_match_temp_2  #76 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #76 (line in Coconut source)
                        if not _coconut_match_kwargs:  #76 (line in Coconut source)
                            _coconut_match_check_0 = True  #76 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_3 is None:  #76 (line in Coconut source)
                        _coconut_match_check_0 = None  #76 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_0, AGreater, 'AGreater', 0, ())  #76 (line in Coconut source)
            if _coconut_match_check_0:  #76 (line in Coconut source)
                u2 = _coconut_match_set_name_u2  #76 (line in Coconut source)
                p = _coconut_match_set_name_p  #76 (line in Coconut source)
                if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #76 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(AGreater(), (_, u2), p)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #76 (line in Coconut source)

                return (u2, p)  #76 (line in Coconut source)

        if not _coconut_match_check_0:  #77 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #77 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("p" in _coconut_match_kwargs)):  #77 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0]  #77 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[1]  #77 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("p")  #77 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_4, BGreater if TYPE_CHECKING or _coconut_type(BGreater) is _coconut_type else _coconut_checkable(BGreater))) and ((_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list) or _coconut.isinstance(_coconut_match_temp_5, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_5, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_5) == 2):  #77 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_4, BGreater, 'BGreater', 0)  # type: _coconut_matched_fields  #77 (line in Coconut source)
                    _coconut_match_set_name_u1 = _coconut_match_temp_5[0]  #77 (line in Coconut source)
                    _coconut_match_set_name_p = _coconut_match_temp_6  #77 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #77 (line in Coconut source)
                        if not _coconut_match_kwargs:  #77 (line in Coconut source)
                            _coconut_match_check_0 = True  #77 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_7 is None:  #77 (line in Coconut source)
                        _coconut_match_check_0 = None  #77 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_4, BGreater, 'BGreater', 0, ())  #77 (line in Coconut source)
            if _coconut_match_check_0:  #77 (line in Coconut source)
                u1 = _coconut_match_set_name_u1  #77 (line in Coconut source)
                p = _coconut_match_set_name_p  #77 (line in Coconut source)
                if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_5, _coconut.str_like_types)):  #77 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(BGreater(), (u1, _), p)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #77 (line in Coconut source)

                return (u1, p)  #77 (line in Coconut source)

        if not _coconut_match_check_0:  #78 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #78 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("p" in _coconut_match_kwargs)):  #78 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0]  #78 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[1]  #78 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("p")  #78 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_8, SamplesDiffer if TYPE_CHECKING or _coconut_type(SamplesDiffer) is _coconut_type else _coconut_checkable(SamplesDiffer))) and ((_coconut.isinstance(_coconut_match_temp_9, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_9, _coconut.list) or _coconut.isinstance(_coconut_match_temp_9, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_9, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_9) == 2):  #78 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_fields(_coconut_match_temp_8, SamplesDiffer, 'SamplesDiffer', 0)  # type: _coconut_matched_fields  #78 (line in Coconut source)
                    _coconut_match_set_name_u1 = _coconut_match_temp_9[0]  #78 (line in Coconut source)
                    _coconut_match_set_name_u2 = _coconut_match_temp_9[1]  #78 (line in Coconut source)
                    _coconut_match_set_name_p = _coconut_match_temp_10  #78 (line in Coconut source)
                    if _coconut_match_temp_11 is not None:  #78 (line in Coconut source)
                        if not _coconut_match_kwargs:  #78 (line in Coconut source)
                            _coconut_match_check_0 = True  #78 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_11 is None:  #78 (line in Coconut source)
                        _coconut_match_check_0 = None  #78 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_8, SamplesDiffer, 'SamplesDiffer', 0, ())  #78 (line in Coconut source)
            if _coconut_match_check_0:  #78 (line in Coconut source)
                u1 = _coconut_match_set_name_u1  #78 (line in Coconut source)
                u2 = _coconut_match_set_name_u2  #78 (line in Coconut source)
                p = _coconut_match_set_name_p  #78 (line in Coconut source)
                if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_9, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_9, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_9, _coconut.str_like_types)):  #78 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(SamplesDiffer(), (u1, u2), p)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #78 (line in Coconut source)

                return (min(u1, u2), p / 2)  #78 (line in Coconut source)



        if not _coconut_match_check_0:  #73 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _tails', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #73 (line in Coconut source)




@_coconut_tco  #81 (line in Coconut source)
def mannWhitneyUSignificant(  #81 (line in Coconut source)
    test: PositionTest,  #82 (line in Coconut source)
    sizes: (_coconut.typing.Tuple[int, int]),  #83 (line in Coconut source)
    p: PValue[float],  #84 (line in Coconut source)
    us: (_coconut.typing.Tuple[float, float])  #85 (line in Coconut source)
    ) -> Maybe[TestResult]:  #86 (line in Coconut source)
    """
    mannWhitneyUSignificant :: PositionTest -> (Int, Int) -> PValue Double -> (Double, Double) -> Maybe TestResult
    -- given the sizes of the samples, and mannWhitneyU's result. Nothing if
    --  they're too small for any to be significant.
    """  #91 (line in Coconut source)
    n, m = sizes  #92 (line in Coconut source)
    u, tail = _tails(test, us, pValue(p))  #93 (line in Coconut source)
    if max(n, m) > 20:  #94 (line in Coconut source)
        # (nearly normal)
        z = (u - n * m / 2) / _math.sqrt(n * m * (n + m + 1) / 12)  #96 (line in Coconut source)
        return _coconut_tail_call_of(Just)(significant(z < quantile(standard, tail)))  #97 (line in Coconut source)
    return (fmap)(  #98 (line in Coconut source)
        lambda critical: significant(u <= critical),  #99 (line in Coconut source)
        mannWhitneyUCriticalValue(sizes, PValue(tail)))  #98 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mannWhitneyUSignificant)  #81 (line in Coconut source)


@_coconut_tco  #103 (line in Coconut source)
def mannWhitneyUtest(  #103 (line in Coconut source)
    test: PositionTest,  #104 (line in Coconut source)
    p: PValue[float],  #105 (line in Coconut source)
    xs: _coconut.typing.Sequence[T.Any],  #106 (line in Coconut source)
    ys: _coconut.typing.Sequence[T.Any]  #107 (line in Coconut source)
    ) -> Maybe[TestResult]:  #108 (line in Coconut source)
    """
    mannWhitneyUtest :: (Ord a, Unbox a) => PositionTest -> PValue Double -> Vector a -> Vector a -> Maybe TestResult
    """  #111 (line in Coconut source)
    return _coconut_tail_call_of(mannWhitneyUSignificant)(test, (len(xs), len(ys)), p, mannWhitneyU(xs, ys))  #112 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mannWhitneyUtest)  #103 (line in Coconut source)


__all__ = [  #115 (line in Coconut source)
    "wilcoxonRankSums",  #116 (line in Coconut source)
    "mannWhitneyU",  #117 (line in Coconut source)
    "mannWhitneyUCriticalValue",  #118 (line in Coconut source)
    "mannWhitneyUSignificant",  #119 (line in Coconut source)
    "mannWhitneyUtest",  #120 (line in Coconut source)
    "AGreater",  #121 (line in Coconut source)
    "BGreater",  #122 (line in Coconut source)
    "NotSignificant",  #123 (line in Coconut source)
    "PositionTest",  #124 (line in Coconut source)
    "SamplesDiffer",  #125 (line in Coconut source)
    "Significant",  #126 (line in Coconut source)
    "Test",  #127 (line in Coconut source)
    "TestResult",  #128 (line in Coconut source)
    "isSignificant",  #129 (line in Coconut source)
    "significant"]  #130 (line in Coconut source)
