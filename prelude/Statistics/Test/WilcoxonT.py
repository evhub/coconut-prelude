#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xcbdd3353

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../prelude-source/Statistics/Test/WilcoxonT.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Statistics.Test.WilcoxonT (the statistics package): the Wilcoxon matched-pairs
signed-rank test, of whether one of two measurements of each thing is usually
greater.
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
from prelude.base.types import Unit  #10 (line in Coconut source)
from prelude.base.types import nothing  #10 (line in Coconut source)
from prelude.Statistics.Distribution import cumulative  #11 (line in Coconut source)
from prelude.Statistics.Distribution import quantile  #11 (line in Coconut source)
from prelude.Statistics.Distribution.Normal import NormalDistribution  #12 (line in Coconut source)
from prelude.Statistics.Distribution.Normal import normalDistr  #12 (line in Coconut source)
from prelude.Statistics.Types import PValue  #13 (line in Coconut source)
from prelude.Statistics.Types import mkPValue  #13 (line in Coconut source)
from prelude.Statistics.Types import pValue  #13 (line in Coconut source)
from prelude.Statistics.Test.Internal import rankUnsorted  #14 (line in Coconut source)
from prelude.Statistics.Test.Types import AGreater  #15 (line in Coconut source)
from prelude.Statistics.Test.Types import BGreater  #15 (line in Coconut source)
from prelude.Statistics.Test.Types import NotSignificant  #15 (line in Coconut source)
from prelude.Statistics.Test.Types import PositionTest  #15 (line in Coconut source)
from prelude.Statistics.Test.Types import SamplesDiffer  #15 (line in Coconut source)
from prelude.Statistics.Test.Types import Significant  #15 (line in Coconut source)
from prelude.Statistics.Test.Types import Test  #15 (line in Coconut source)
from prelude.Statistics.Test.Types import TestResult  #15 (line in Coconut source)
from prelude.Statistics.Test.Types import isSignificant  #15 (line in Coconut source)
from prelude.Statistics.Test.Types import significant  #15 (line in Coconut source)


def wilcoxonMatchedPairSignedRank(xys: _coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, T.Any])]) -> (_coconut.typing.Tuple[int, float, float]):  #21 (line in Coconut source)
    """
    wilcoxonMatchedPairSignedRank :: (Ord a, Num a, Unbox a) => Vector (a, a) -> (Int, Double, Double)
    -- how many pairs aren't of the same number, and the sum of the ranks of
    --  those whose first number is greater, and minus the sum for the others
    """  #26 (line in Coconut source)
    _coconut_where_differences_0 = [x - y for x, y in xys if x != y]  #32 (line in Coconut source)
    _coconut_where_ranks_0 = (  #33 (line in Coconut source)
        (rankUnsorted)(  #37 (line in Coconut source)
        (list)(  #36 (line in Coconut source)
        (_coconut.map)(abs, _coconut_where_differences_0))))  #35 (line in Coconut source)


    return (  #27 (line in Coconut source)
        len(_coconut_where_differences_0),  #28 (line in Coconut source)
        sum((r for d, r in zip(_coconut_where_differences_0, _coconut_where_ranks_0) if d > 0), 0.0),  #29 (line in Coconut source)
        -sum((r for d, r in zip(_coconut_where_differences_0, _coconut_where_ranks_0) if d < 0), 0.0))  #30 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(wilcoxonMatchedPairSignedRank)  #21 (line in Coconut source)


def _subsets(n: int) -> T.List[int]:  #41 (line in Coconut source)
    """How many sets of the numbers from 1 to n add up to at most 0, 1, ..., n * (n + 1) / 2."""  #42 (line in Coconut source)
    # the coefficients of the product of 1 + x^i
    return (  #44 (line in Coconut source)
        (list)(  #48 (line in Coconut source)
        (scan)((_coconut.operator.add),  #47 (line in Coconut source)
        (reduce)(lambda cs, i: list(map((_coconut.operator.add), cs + [0,] * i, [0,] * i + cs)),  #46 (line in Coconut source)
        range(1, n + 1), [1,]))))  #45 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_subsets)  #41 (line in Coconut source)


@_coconut_tco  #52 (line in Coconut source)
def _approximately(n: int) -> NormalDistribution:  #52 (line in Coconut source)
    return _coconut_tail_call_of(normalDistr)(n * (n + 1) / 4, _math.sqrt(n * (n + 1) * (2 * n + 1) / 24))  #53 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_approximately)  #52 (line in Coconut source)


@_coconut_tco  #56 (line in Coconut source)
def wilcoxonMatchedPairCriticalValue(n: int, p: PValue[float]) -> Maybe[int]:  #56 (line in Coconut source)
    """
    wilcoxonMatchedPairCriticalValue :: Int -> PValue Double -> Maybe Int
    -- the greatest sum of ranks that's significant, for n pairs in a one-tailed
    --  test. Nothing if none is.
    """  #61 (line in Coconut source)
    critical = (  #62 (line in Coconut source)
        sum((1 for _ in takewhile((_coconut_complex_partial(_coconut.operator.le, {1: 2**n * pValue(p)}, 2, ())), _subsets(n)))) - 1 if n < 100  #63 (line in Coconut source)
        else round(quantile(_approximately(n), pValue(p))))  #64 (line in Coconut source)
    if critical >= 0:  #66 (line in Coconut source)
        return _coconut_tail_call_of(Just)(critical)  #66 (line in Coconut source)
    return nothing  #66 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(wilcoxonMatchedPairCriticalValue)  #56 (line in Coconut source)


@_coconut_tco  #69 (line in Coconut source)
def wilcoxonMatchedPairSignificance(n: int, t: float) -> PValue[float]:  #69 (line in Coconut source)
    """
    wilcoxonMatchedPairSignificance :: Int -> Double -> PValue Double
    -- how likely a sum of ranks of at most t is, for n pairs in a one-tailed
    --  test
    """  #74 (line in Coconut source)
    return _coconut_tail_call_of(mkPValue)(  #75 (line in Coconut source)
        _subsets(n)[min(int(t), n * (n + 1) // 2)] / 2**n if n < 100  #76 (line in Coconut source)
        else cumulative(_approximately(n), t))  #77 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(wilcoxonMatchedPairSignificance)  #69 (line in Coconut source)


if TYPE_CHECKING:  #81 (line in Coconut source)
    def _tails(test: PositionTest, plus: float, minus: float) -> (_coconut.typing.Tuple[float, int]):  #81 (line in Coconut source)
        """The sum of ranks that has to be small enough, and how many tails there are."""  #81 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #81 (line in Coconut source)
            if _coconut.isinstance(test, _coconut.unhandled_data_type(AGreater, 0)[0] or AGreater) or _coconut.isinstance(test, _coconut.unhandled_data_type(BGreater, 0)[0] or BGreater) or _coconut.isinstance(test, _coconut.unhandled_data_type(SamplesDiffer, 0)[0] or SamplesDiffer):  #81 (line in Coconut source)
                pass  #81 (line in Coconut source)
            else:  #81 (line in Coconut source)
                _coconut.match_must_be_total(test)  #81 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, AGreater, 'AGreater', 0)  # type: _coconut_matched_fields  #84 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, BGreater, 'BGreater', 0)  # type: _coconut_matched_fields  #85 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, SamplesDiffer, 'SamplesDiffer', 0)  # type: _coconut_matched_fields  #86 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(AGreater, _coconut.typing.cast(AGreater, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #84 (line in Coconut source)
        if _coconut.is_instance(test, _coconut_case_instance_0):  #84 (line in Coconut source)
            return (abs(minus), 1)  #84 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(BGreater, _coconut.typing.cast(BGreater, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #85 (line in Coconut source)
        if _coconut.is_instance(test, _coconut_case_instance_1):  #85 (line in Coconut source)
            return (abs(plus), 1)  #85 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(SamplesDiffer, _coconut.typing.cast(SamplesDiffer, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #86 (line in Coconut source)
        if _coconut.is_instance(test, _coconut_case_instance_2):  #86 (line in Coconut source)
            return (min(abs(plus), abs(minus)), 2)  #86 (line in Coconut source)


        raise _coconut.NotImplementedError  #81 (line in Coconut source)
else:  #81 (line in Coconut source)
    @_coconut_match_params('1 test, plus, minus', {"test": 'PositionTest', "plus": 'float', "minus": 'float', "return": '(_coconut.typing.Tuple[float, int])'})  #81 (line in Coconut source)
    def _tails(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #81 (line in Coconut source)
        """The sum of ranks that has to be small enough, and how many tails there are."""  #81 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #81 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #81 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #81 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #81 (line in Coconut source)
        if not _coconut_match_check_0:  #84 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #84 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("minus" in _coconut_match_kwargs)):  #84 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #84 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("minus")  #84 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, AGreater if TYPE_CHECKING or _coconut_type(AGreater) is _coconut_type else _coconut_checkable(AGreater)):  #84 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_fields(_coconut_match_temp_0, AGreater, 'AGreater', 0)  # type: _coconut_matched_fields  #84 (line in Coconut source)
                    _coconut_match_set_name_minus = _coconut_match_temp_1  #84 (line in Coconut source)
                    if _coconut_match_temp_2 is not None:  #84 (line in Coconut source)
                        if not _coconut_match_kwargs:  #84 (line in Coconut source)
                            _coconut_match_check_0 = True  #84 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_2 is None:  #84 (line in Coconut source)
                        _coconut_match_check_0 = None  #84 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_0, AGreater, 'AGreater', 0, ())  #84 (line in Coconut source)
            if _coconut_match_check_0:  #84 (line in Coconut source)
                minus = _coconut_match_set_name_minus  #84 (line in Coconut source)

                return (abs(minus), 1)  #84 (line in Coconut source)

        if not _coconut_match_check_0:  #85 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #85 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("plus" not in _coconut_match_kwargs):  #85 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0]  #85 (line in Coconut source)
                _coconut_match_set_name_plus = _coconut_match_args[1]  #85 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_3, BGreater if TYPE_CHECKING or _coconut_type(BGreater) is _coconut_type else _coconut_checkable(BGreater)):  #85 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_fields(_coconut_match_temp_3, BGreater, 'BGreater', 0)  # type: _coconut_matched_fields  #85 (line in Coconut source)
                    if _coconut_match_temp_4 is not None:  #85 (line in Coconut source)
                        if not _coconut_match_kwargs:  #85 (line in Coconut source)
                            _coconut_match_check_0 = True  #85 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_4 is None:  #85 (line in Coconut source)
                        _coconut_match_check_0 = None  #85 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_3, BGreater, 'BGreater', 0, ())  #85 (line in Coconut source)
            if _coconut_match_check_0:  #85 (line in Coconut source)
                plus = _coconut_match_set_name_plus  #85 (line in Coconut source)

                return (abs(plus), 1)  #85 (line in Coconut source)

        if not _coconut_match_check_0:  #86 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #86 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("plus" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("minus" in _coconut_match_kwargs)):  #86 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0]  #86 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("plus")  #86 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("minus")  #86 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_5, SamplesDiffer if TYPE_CHECKING or _coconut_type(SamplesDiffer) is _coconut_type else _coconut_checkable(SamplesDiffer)):  #86 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_fields(_coconut_match_temp_5, SamplesDiffer, 'SamplesDiffer', 0)  # type: _coconut_matched_fields  #86 (line in Coconut source)
                    _coconut_match_set_name_plus = _coconut_match_temp_6  #86 (line in Coconut source)
                    _coconut_match_set_name_minus = _coconut_match_temp_7  #86 (line in Coconut source)
                    if _coconut_match_temp_8 is not None:  #86 (line in Coconut source)
                        if not _coconut_match_kwargs:  #86 (line in Coconut source)
                            _coconut_match_check_0 = True  #86 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_8 is None:  #86 (line in Coconut source)
                        _coconut_match_check_0 = None  #86 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_5, SamplesDiffer, 'SamplesDiffer', 0, ())  #86 (line in Coconut source)
            if _coconut_match_check_0:  #86 (line in Coconut source)
                plus = _coconut_match_set_name_plus  #86 (line in Coconut source)
                minus = _coconut_match_set_name_minus  #86 (line in Coconut source)

                return (min(abs(plus), abs(minus)), 2)  #86 (line in Coconut source)



        if not _coconut_match_check_0:  #81 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _tails', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #81 (line in Coconut source)




def wilcoxonMatchedPairSignificant(  #89 (line in Coconut source)
    test: PositionTest,  #90 (line in Coconut source)
    p: PValue[float],  #91 (line in Coconut source)
    ranks: (_coconut.typing.Tuple[int, float, float])  #92 (line in Coconut source)
    ) -> Maybe[TestResult]:  #93 (line in Coconut source)
    """
    wilcoxonMatchedPairSignificant :: PositionTest -> PValue Double -> (Int, Double, Double) -> Maybe TestResult
    -- given wilcoxonMatchedPairSignedRank's result
    """  #97 (line in Coconut source)
    _coconut_where_n_0, _coconut_where_plus_0, _coconut_where_minus_0 = ranks  #102 (line in Coconut source)
    _coconut_where_t_0, _coconut_where_tails_0 = _tails(test, _coconut_where_plus_0, _coconut_where_minus_0)  #103 (line in Coconut source)


    return (  #98 (line in Coconut source)
        (fmap)(lambda critical: significant(_coconut_where_t_0 <= critical),  #100 (line in Coconut source)
        wilcoxonMatchedPairCriticalValue(_coconut_where_n_0, mkPValue(pValue(p) / _coconut_where_tails_0))))  #99 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(wilcoxonMatchedPairSignificant)  #89 (line in Coconut source)


@_coconut_tco  #106 (line in Coconut source)
def wilcoxonMatchedPairTest(test: PositionTest, xys: _coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, T.Any])]) -> Test[Unit]:  #106 (line in Coconut source)
    """
    wilcoxonMatchedPairTest :: (Ord a, Num a, Unbox a) => PositionTest -> Vector (a, a) -> Test ()
    """  #109 (line in Coconut source)
    _coconut_where_n_1, _coconut_where_plus_1, _coconut_where_minus_1 = wilcoxonMatchedPairSignedRank(xys)  #113 (line in Coconut source)
    _coconut_where_t_1, _coconut_where_tails_1 = _tails(test, _coconut_where_plus_1, _coconut_where_minus_1)  #114 (line in Coconut source)


    return _coconut_tail_call_of(Test)(  #110 (line in Coconut source)
        mkPValue(min(1.0, _coconut_where_tails_1 * pValue(wilcoxonMatchedPairSignificance(_coconut_where_n_1, _coconut_where_t_1)))), _coconut_where_t_1, ())  #111 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(wilcoxonMatchedPairTest)  #106 (line in Coconut source)


__all__ = [  #117 (line in Coconut source)
    "wilcoxonMatchedPairSignedRank",  #118 (line in Coconut source)
    "wilcoxonMatchedPairCriticalValue",  #119 (line in Coconut source)
    "wilcoxonMatchedPairSignificance",  #120 (line in Coconut source)
    "wilcoxonMatchedPairSignificant",  #121 (line in Coconut source)
    "wilcoxonMatchedPairTest",  #122 (line in Coconut source)
    "AGreater",  #123 (line in Coconut source)
    "BGreater",  #124 (line in Coconut source)
    "NotSignificant",  #125 (line in Coconut source)
    "PositionTest",  #126 (line in Coconut source)
    "SamplesDiffer",  #127 (line in Coconut source)
    "Significant",  #128 (line in Coconut source)
    "Test",  #129 (line in Coconut source)
    "TestResult",  #130 (line in Coconut source)
    "isSignificant",  #131 (line in Coconut source)
    "significant"]  #132 (line in Coconut source)
