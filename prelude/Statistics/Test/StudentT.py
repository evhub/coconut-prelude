#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xe2f770a3

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../prelude-source/Statistics/Test/StudentT.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Statistics.Test.StudentT (the statistics package): Student's t-test, of whether
two samples have the same mean.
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



import math as _math  #6 (line in Coconut source)

from prelude.base.types import Just  #8 (line in Coconut source)
from prelude.base.types import Maybe  #8 (line in Coconut source)
from prelude.base.types import nothing  #8 (line in Coconut source)
from prelude.Statistics.Distribution import cumulative  #9 (line in Coconut source)
from prelude.Statistics.Distribution.StudentT import StudentT  #10 (line in Coconut source)
from prelude.Statistics.Distribution.StudentT import studentT  #10 (line in Coconut source)
from prelude.Statistics.Sample import meanVarianceUnb  #11 (line in Coconut source)
from prelude.Statistics.Types import PValue  #12 (line in Coconut source)
from prelude.Statistics.Types import mkPValue  #12 (line in Coconut source)
from prelude.Statistics.Test.Types import AGreater  #13 (line in Coconut source)
from prelude.Statistics.Test.Types import BGreater  #13 (line in Coconut source)
from prelude.Statistics.Test.Types import NotSignificant  #13 (line in Coconut source)
from prelude.Statistics.Test.Types import PositionTest  #13 (line in Coconut source)
from prelude.Statistics.Test.Types import SamplesDiffer  #13 (line in Coconut source)
from prelude.Statistics.Test.Types import Significant  #13 (line in Coconut source)
from prelude.Statistics.Test.Types import Test  #13 (line in Coconut source)
from prelude.Statistics.Test.Types import TestResult  #13 (line in Coconut source)
from prelude.Statistics.Test.Types import isSignificant  #13 (line in Coconut source)
from prelude.Statistics.Test.Types import significant  #13 (line in Coconut source)


if TYPE_CHECKING:  #19 (line in Coconut source)
    @_coconut_tco  #19 (line in Coconut source)
    def _significance(test: PositionTest, d: StudentT, t: float) -> PValue[float]:  #19 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #19 (line in Coconut source)
            if _coconut.isinstance(test, _coconut.unhandled_data_type(SamplesDiffer, 0)[0] or SamplesDiffer) or _coconut.isinstance(test, _coconut.unhandled_data_type(AGreater, 0)[0] or AGreater) or _coconut.isinstance(test, _coconut.unhandled_data_type(BGreater, 0)[0] or BGreater):  #19 (line in Coconut source)
                pass  #19 (line in Coconut source)
            else:  #19 (line in Coconut source)
                _coconut.match_must_be_total(test)  #19 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, SamplesDiffer, 'SamplesDiffer', 0)  # type: _coconut_matched_fields  #21 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, AGreater, 'AGreater', 0)  # type: _coconut_matched_fields  #22 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, BGreater, 'BGreater', 0)  # type: _coconut_matched_fields  #23 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(SamplesDiffer, _coconut.typing.cast(SamplesDiffer, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #21 (line in Coconut source)
        if _coconut.is_instance(test, _coconut_case_instance_0):  #21 (line in Coconut source)
            return mkPValue(min(1.0, 2 * cumulative(d, -abs(t))))  #21 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(AGreater, _coconut.typing.cast(AGreater, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #22 (line in Coconut source)
        if _coconut.is_instance(test, _coconut_case_instance_1):  #22 (line in Coconut source)
            return mkPValue(cumulative(d, -t))  #22 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(BGreater, _coconut.typing.cast(BGreater, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #23 (line in Coconut source)
        if _coconut.is_instance(test, _coconut_case_instance_2):  #23 (line in Coconut source)
            return mkPValue(cumulative(d, t))  #23 (line in Coconut source)


        raise _coconut.NotImplementedError  #19 (line in Coconut source)
else:  #19 (line in Coconut source)
    @_coconut_tco  #19 (line in Coconut source)
    @_coconut_match_params('1 test, d, t', {"test": 'PositionTest', "d": 'StudentT', "t": 'float', "return": 'PValue[float]'})  #19 (line in Coconut source)
    def _significance(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #19 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #19 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #19 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #19 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #19 (line in Coconut source)
        if not _coconut_match_check_0:  #21 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #21 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("d" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("t" in _coconut_match_kwargs)):  #21 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #21 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("d")  #21 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("t")  #21 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, SamplesDiffer if TYPE_CHECKING or _coconut_type(SamplesDiffer) is _coconut_type else _coconut_checkable(SamplesDiffer)):  #21 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_0, SamplesDiffer, 'SamplesDiffer', 0)  # type: _coconut_matched_fields  #21 (line in Coconut source)
                    _coconut_match_set_name_d = _coconut_match_temp_1  #21 (line in Coconut source)
                    _coconut_match_set_name_t = _coconut_match_temp_2  #21 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #21 (line in Coconut source)
                        if not _coconut_match_kwargs:  #21 (line in Coconut source)
                            _coconut_match_check_0 = True  #21 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_3 is None:  #21 (line in Coconut source)
                        _coconut_match_check_0 = None  #21 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_0, SamplesDiffer, 'SamplesDiffer', 0, ())  #21 (line in Coconut source)
            if _coconut_match_check_0:  #21 (line in Coconut source)
                d = _coconut_match_set_name_d  #21 (line in Coconut source)
                t = _coconut_match_set_name_t  #21 (line in Coconut source)

                return _coconut_tail_call_of(mkPValue)(min(1.0, 2 * cumulative(d, -abs(t))))  #21 (line in Coconut source)

        if not _coconut_match_check_0:  #22 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #22 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("d" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("t" in _coconut_match_kwargs)):  #22 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0]  #22 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("d")  #22 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("t")  #22 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, AGreater if TYPE_CHECKING or _coconut_type(AGreater) is _coconut_type else _coconut_checkable(AGreater)):  #22 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_4, AGreater, 'AGreater', 0)  # type: _coconut_matched_fields  #22 (line in Coconut source)
                    _coconut_match_set_name_d = _coconut_match_temp_5  #22 (line in Coconut source)
                    _coconut_match_set_name_t = _coconut_match_temp_6  #22 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #22 (line in Coconut source)
                        if not _coconut_match_kwargs:  #22 (line in Coconut source)
                            _coconut_match_check_0 = True  #22 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_7 is None:  #22 (line in Coconut source)
                        _coconut_match_check_0 = None  #22 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_4, AGreater, 'AGreater', 0, ())  #22 (line in Coconut source)
            if _coconut_match_check_0:  #22 (line in Coconut source)
                d = _coconut_match_set_name_d  #22 (line in Coconut source)
                t = _coconut_match_set_name_t  #22 (line in Coconut source)

                return _coconut_tail_call_of(mkPValue)(cumulative(d, -t))  #22 (line in Coconut source)

        if not _coconut_match_check_0:  #23 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #23 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("d" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("t" in _coconut_match_kwargs)):  #23 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0]  #23 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("d")  #23 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("t")  #23 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, BGreater if TYPE_CHECKING or _coconut_type(BGreater) is _coconut_type else _coconut_checkable(BGreater)):  #23 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_fields(_coconut_match_temp_8, BGreater, 'BGreater', 0)  # type: _coconut_matched_fields  #23 (line in Coconut source)
                    _coconut_match_set_name_d = _coconut_match_temp_9  #23 (line in Coconut source)
                    _coconut_match_set_name_t = _coconut_match_temp_10  #23 (line in Coconut source)
                    if _coconut_match_temp_11 is not None:  #23 (line in Coconut source)
                        if not _coconut_match_kwargs:  #23 (line in Coconut source)
                            _coconut_match_check_0 = True  #23 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_11 is None:  #23 (line in Coconut source)
                        _coconut_match_check_0 = None  #23 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_8, BGreater, 'BGreater', 0, ())  #23 (line in Coconut source)
            if _coconut_match_check_0:  #23 (line in Coconut source)
                d = _coconut_match_set_name_d  #23 (line in Coconut source)
                t = _coconut_match_set_name_t  #23 (line in Coconut source)

                return _coconut_tail_call_of(mkPValue)(cumulative(d, t))  #23 (line in Coconut source)



        if not _coconut_match_check_0:  #19 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _significance', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #19 (line in Coconut source)




@_coconut_tco  #26 (line in Coconut source)
def _tested(  #26 (line in Coconut source)
    test: PositionTest,  #27 (line in Coconut source)
    difference: float,  #28 (line in Coconut source)
    variance: float,  #29 (line in Coconut source)
    ndf: float  #30 (line in Coconut source)
    ) -> Maybe[Test[StudentT]]:  #31 (line in Coconut source)
    _coconut_where_d_0 = studentT(ndf)  #33 (line in Coconut source)
    _coconut_where_t_0 = difference / _math.sqrt(variance)  #34 (line in Coconut source)


    return _coconut_tail_call_of(Just)(Test(_significance(test, _coconut_where_d_0, _coconut_where_t_0), _coconut_where_t_0, _coconut_where_d_0))  #32 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_tested)  #26 (line in Coconut source)


@_coconut_tco  #37 (line in Coconut source)
def studentTTest(test: PositionTest, xs: _coconut.typing.Sequence[float], ys: _coconut.typing.Sequence[float]) -> Maybe[Test[StudentT]]:  #37 (line in Coconut source)
    """
    studentTTest :: Vector v Double => PositionTest -> v Double -> v Double -> Maybe (Test StudentT)
    -- of samples from distributions with the same variance. Nothing if either
    --  has fewer than two numbers.
    """  #42 (line in Coconut source)
    n, m = len(xs), len(ys)  #43 (line in Coconut source)
    if min(n, m) < 2:  #44 (line in Coconut source)
        return nothing  #45 (line in Coconut source)
    mx, vx = meanVarianceUnb(xs)  #46 (line in Coconut source)
    my, vy = meanVarianceUnb(ys)  #47 (line in Coconut source)
    pooled = ((n - 1) * vx + (m - 1) * vy) / (n + m - 2)  #48 (line in Coconut source)
    return _coconut_tail_call_of(_tested)(test, mx - my, pooled * (1 / n + 1 / m), n + m - 2)  #49 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(studentTTest)  #37 (line in Coconut source)


@_coconut_tco  #52 (line in Coconut source)
def welchTTest(test: PositionTest, xs: _coconut.typing.Sequence[float], ys: _coconut.typing.Sequence[float]) -> Maybe[Test[StudentT]]:  #52 (line in Coconut source)
    """
    welchTTest :: Vector v Double => PositionTest -> v Double -> v Double -> Maybe (Test StudentT)
    -- which doesn't need the variances to be the same
    """  #56 (line in Coconut source)
    if min(len(xs), len(ys)) < 2:  #57 (line in Coconut source)
        return nothing  #58 (line in Coconut source)
    mx, vx = meanVarianceUnb(xs)  #59 (line in Coconut source)
    my, vy = meanVarianceUnb(ys)  #60 (line in Coconut source)
    ex, ey = vx / len(xs), vy / len(ys)  #61 (line in Coconut source)
    ndf = (ex + ey)**2 / (ex**2 / (len(xs) - 1) + ey**2 / (len(ys) - 1))  #62 (line in Coconut source)
    return _coconut_tail_call_of(_tested)(test, mx - my, ex + ey, ndf)  #63 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(welchTTest)  #52 (line in Coconut source)


@_coconut_tco  #66 (line in Coconut source)
def pairedTTest(test: PositionTest, xys: _coconut.typing.Sequence[(_coconut.typing.Tuple[float, float])]) -> Maybe[Test[StudentT]]:  #66 (line in Coconut source)
    """
    pairedTTest :: (Vector v (Double, Double), Vector v Double) => PositionTest -> v (Double, Double) -> Maybe (Test StudentT)
    -- of two measurements of each thing
    """  #70 (line in Coconut source)
    if len(xys) < 2:  #71 (line in Coconut source)
        return nothing  #72 (line in Coconut source)
    m, v = meanVarianceUnb([x - y for x, y in xys])  #73 (line in Coconut source)
    return _coconut_tail_call_of(_tested)(test, m, v / len(xys), len(xys) - 1)  #74 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pairedTTest)  #66 (line in Coconut source)


__all__ = [  #77 (line in Coconut source)
    "studentTTest",  #78 (line in Coconut source)
    "welchTTest",  #79 (line in Coconut source)
    "pairedTTest",  #80 (line in Coconut source)
    "AGreater",  #81 (line in Coconut source)
    "BGreater",  #82 (line in Coconut source)
    "NotSignificant",  #83 (line in Coconut source)
    "PositionTest",  #84 (line in Coconut source)
    "SamplesDiffer",  #85 (line in Coconut source)
    "Significant",  #86 (line in Coconut source)
    "Test",  #87 (line in Coconut source)
    "TestResult",  #88 (line in Coconut source)
    "isSignificant",  #89 (line in Coconut source)
    "significant"]  #90 (line in Coconut source)
