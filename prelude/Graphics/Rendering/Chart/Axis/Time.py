#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x736167a1

# Compiled with Coconut version 3.4.0-post_dev36
# This file was compiled from ../../../../../prelude-source/Graphics/Rendering/Chart/Axis/Time.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Graphics.Rendering.Chart.Axis.Time (the Chart package): axes for dates and
times: Data.Time's Day, LocalTime, and UTCTime, and Python's date and datetime
(whose time zones aren't looked at).

Time axes have two rows of labels, such as for days and for months.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev36', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__))))))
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



if TYPE_CHECKING:  #9 (line in Coconut source)
    import typing as T  #9 (line in Coconut source)
else:  #9 (line in Coconut source)
    try:  #9 (line in Coconut source)
        T = _coconut.typing  #9 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #9 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #9 (line in Coconut source)
from datetime import date as _date  #10 (line in Coconut source)
from datetime import datetime as _datetime  #10 (line in Coconut source)
from datetime import timedelta as _timedelta  #10 (line in Coconut source)

from prelude.Data.Time.Calendar import Day  #12 (line in Coconut source)
from prelude.Data.Time.Calendar import ModifiedJulianDay  #12 (line in Coconut source)
from prelude.Data.Time.Calendar import addGregorianMonthsClip  #12 (line in Coconut source)
from prelude.Data.Time.Calendar import fromGregorian  #12 (line in Coconut source)
from prelude.Data.Time.Calendar import toGregorian  #12 (line in Coconut source)
from prelude.Data.Time.Clock import UTCTime  #19 (line in Coconut source)
from prelude.Data.Time.Clock import diffUTCTime  #19 (line in Coconut source)
from prelude.Data.Time.Clock import nominalDiffTimeToSeconds  #19 (line in Coconut source)
from prelude.Data.Time.Clock import picosecondsToDiffTime  #19 (line in Coconut source)
from prelude.Data.Time.Format import defaultTimeLocale  #20 (line in Coconut source)
from prelude.Data.Time.Format import formatTime  #20 (line in Coconut source)
from prelude.Data.Time.LocalTime import LocalTime  #21 (line in Coconut source)
from prelude.Data.Time.LocalTime import timeOfDayToTime  #21 (line in Coconut source)
from prelude.Data.Time.LocalTime import timeToTimeOfDay  #21 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Axis.Types import AxisData  #22 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Axis.Types import invLinMap  #22 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Axis.Types import linMap  #22 (line in Coconut source)


_DAY = 86400 * 10**12  #25 (line in Coconut source)
_epoch = _datetime(1858, 11, 17)  #26 (line in Coconut source)


if TYPE_CHECKING:  #29 (line in Coconut source)
    @_coconut_tco  #29 (line in Coconut source)
    def utctimeFromTV(t: T.Any) -> UTCTime:  #29 (line in Coconut source)
        """
    utctimeFromTV :: TimeValue t => t -> UTCTime
    """  #29 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, LocalTime, 'LocalTime', 2)  # type: _coconut_matched_fields  #35 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(UTCTime, _coconut.typing.cast(UTCTime, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #34 (line in Coconut source)
        if _coconut.is_instance(t, _coconut_case_instance_0):  #34 (line in Coconut source)
            _coconut_case_t_0 = t  #34 (line in Coconut source)
            return _coconut_case_t_0  #34 (line in Coconut source)
        if _coconut.isinstance(t, LocalTime):  #35 (line in Coconut source)
            day = _coconut.fields_of(LocalTime)(t)[0]  #35 (line in Coconut source)
            tod = _coconut.fields_of(LocalTime)(t)[1]  #35 (line in Coconut source)
            return UTCTime(day, timeOfDayToTime(tod))  #35 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(Day, _coconut.typing.cast(Day, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #36 (line in Coconut source)
        if _coconut.is_instance(t, _coconut_case_instance_1):  #36 (line in Coconut source)
            _coconut_case_t_1 = t  #36 (line in Coconut source)
            return UTCTime(_coconut_case_t_1, picosecondsToDiffTime(0))  #36 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(_datetime, _coconut.typing.cast(_datetime, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #37 (line in Coconut source)
        if _coconut.is_instance(t, _coconut_case_instance_2):  #37 (line in Coconut source)
            _coconut_case_t_2 = t  #37 (line in Coconut source)
            since = _coconut_case_t_2.replace(tzinfo=None) - _epoch  #38 (line in Coconut source)
            return UTCTime(  #39 (line in Coconut source)
                ModifiedJulianDay(since.days), picosecondsToDiffTime((since.seconds * 10**6 + since.microseconds) * 10**6))  #40 (line in Coconut source)
        _coconut_case_instance_3 = _coconut.instance_of(_date, _coconut.typing.cast(_date, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #42 (line in Coconut source)
        if _coconut.is_instance(t, _coconut_case_instance_3):  #42 (line in Coconut source)
            _coconut_case_t_3 = t  #42 (line in Coconut source)
            return utctimeFromTV(_datetime(_coconut_case_t_3.year, _coconut_case_t_3.month, _coconut_case_t_3.day))  #42 (line in Coconut source)
        raise TypeError(f"can't be plotted: {t!r}")  #44 (line in Coconut source)


else:  #29 (line in Coconut source)
    @_coconut_tco  #29 (line in Coconut source)
    @_coconut_match_params('0 t', {"t": 'T.Any', "return": 'UTCTime'})  #32 (line in Coconut source)
    def utctimeFromTV(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #29 (line in Coconut source)
        """
    utctimeFromTV :: TimeValue t => t -> UTCTime
    """  #29 (line in Coconut source)
        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #29 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #29 (line in Coconut source)
        while True:  #29 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #29 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #29 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #29 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #29 (line in Coconut source)
            if not _coconut_match_check_0:  #34 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #34 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("t" in _coconut_match_kwargs)):  #34 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("t")  #34 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_0, UTCTime):  #34 (line in Coconut source)
                        _coconut_match_set_name_t = _coconut_match_temp_0  #34 (line in Coconut source)
                        if not _coconut_match_kwargs:  #34 (line in Coconut source)
                            _coconut_match_check_0 = True  #34 (line in Coconut source)
                if _coconut_match_check_0:  #34 (line in Coconut source)
                    t = _coconut_match_set_name_t  #34 (line in Coconut source)

                    return t  #34 (line in Coconut source)

            if not _coconut_match_check_0:  #35 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #35 (line in Coconut source)
                if _coconut_match_args_len == 1:  #35 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[0]  #35 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_1, LocalTime):  #35 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut_match_fields(_coconut_match_temp_1, LocalTime, 'LocalTime', 2)  # type: _coconut_matched_fields  #35 (line in Coconut source)
                        if _coconut_match_temp_2 is not None:  #35 (line in Coconut source)
                            _coconut_match_set_name_day = _coconut_match_temp_2[0]  #35 (line in Coconut source)
                            _coconut_match_set_name_tod = _coconut_match_temp_2[1]  #35 (line in Coconut source)
                            if not _coconut_match_kwargs:  #35 (line in Coconut source)
                                _coconut_match_check_0 = True  #35 (line in Coconut source)
                if _coconut_match_check_0:  #35 (line in Coconut source)
                    day = _coconut_match_set_name_day  #35 (line in Coconut source)
                    tod = _coconut_match_set_name_tod  #35 (line in Coconut source)

                    return _coconut_tail_call_of(UTCTime)(day, timeOfDayToTime(tod))  #35 (line in Coconut source)

            if not _coconut_match_check_0:  #36 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #36 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("t" in _coconut_match_kwargs)):  #36 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("t")  #36 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_3, Day):  #36 (line in Coconut source)
                        _coconut_match_set_name_t = _coconut_match_temp_3  #36 (line in Coconut source)
                        if not _coconut_match_kwargs:  #36 (line in Coconut source)
                            _coconut_match_check_0 = True  #36 (line in Coconut source)
                if _coconut_match_check_0:  #36 (line in Coconut source)
                    t = _coconut_match_set_name_t  #36 (line in Coconut source)

                    return _coconut_tail_call_of(UTCTime)(t, picosecondsToDiffTime(0))  #36 (line in Coconut source)

            if not _coconut_match_check_0:  #37 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #37 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("t" in _coconut_match_kwargs)):  #37 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("t")  #37 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_4, _datetime):  #37 (line in Coconut source)
                        _coconut_match_set_name_t = _coconut_match_temp_4  #37 (line in Coconut source)
                        if not _coconut_match_kwargs:  #37 (line in Coconut source)
                            _coconut_match_check_0 = True  #37 (line in Coconut source)
                if _coconut_match_check_0:  #37 (line in Coconut source)
                    t = _coconut_match_set_name_t  #37 (line in Coconut source)

                    since = t.replace(tzinfo=None) - _epoch  #38 (line in Coconut source)
                    return _coconut_tail_call_of(UTCTime)(  #39 (line in Coconut source)
                        ModifiedJulianDay(since.days), picosecondsToDiffTime((since.seconds * 10**6 + since.microseconds) * 10**6))  #40 (line in Coconut source)

            if not _coconut_match_check_0:  #42 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #42 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("t" in _coconut_match_kwargs)):  #42 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("t")  #42 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_5, _date):  #42 (line in Coconut source)
                        _coconut_match_set_name_t = _coconut_match_temp_5  #42 (line in Coconut source)
                        if not _coconut_match_kwargs:  #42 (line in Coconut source)
                            _coconut_match_check_0 = True  #42 (line in Coconut source)
                if _coconut_match_check_0:  #42 (line in Coconut source)
                    t = _coconut_match_set_name_t  #42 (line in Coconut source)

                    try:  #42 (line in Coconut source)
                        _coconut_tre_check_0 = utctimeFromTV is _coconut_recursive_func_0  #42 (line in Coconut source)
                    except _coconut.NameError:  #42 (line in Coconut source)
                        _coconut_tre_check_0 = False  #42 (line in Coconut source)
                    if _coconut_tre_check_0:  #42 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(_datetime(t.year, t.month, t.day))  #42 (line in Coconut source)
                        continue  #42 (line in Coconut source)
                    else:  #42 (line in Coconut source)
                        return _coconut_tail_call_of(utctimeFromTV)(_datetime(t.year, t.month, t.day))  #42 (line in Coconut source)


            if not _coconut_match_check_0:  #43 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #43 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("t" in _coconut_match_kwargs)):  #43 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("t")  #43 (line in Coconut source)
                    _coconut_match_set_name_t = _coconut_match_temp_6  #43 (line in Coconut source)
                    if not _coconut_match_kwargs:  #43 (line in Coconut source)
                        _coconut_match_check_0 = True  #43 (line in Coconut source)
                if _coconut_match_check_0:  #43 (line in Coconut source)
                    t = _coconut_match_set_name_t  #43 (line in Coconut source)

                    raise TypeError(f"can't be plotted: {t!r}")  #44 (line in Coconut source)



            if _coconut_match_check_0 is False:  #29 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def utctimeFromTV:', _coconut_match_args, _coconut_match_kwargs)  #29 (line in Coconut source)
            return None  #29 (line in Coconut source)

    _coconut_recursive_func_0 = utctimeFromTV  #29 (line in Coconut source)



if TYPE_CHECKING:  #47 (line in Coconut source)
    @_coconut_tco  #47 (line in Coconut source)
    def tvFromUTCTime(like: T.Any, t: UTCTime) -> T.Any:  #47 (line in Coconut source)
        """
    tvFromUTCTime :: TimeValue t => UTCTime -> t
    -- of the same type as the first argument
    """  #47 (line in Coconut source)

        _coconut_case_fields_1 = _coconut_match_fields(None, UTCTime, 'UTCTime', 2)  # type: _coconut_matched_fields  #54 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, UTCTime, 'UTCTime', 2)  # type: _coconut_matched_fields  #55 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, UTCTime, 'UTCTime', 2)  # type: _coconut_matched_fields  #56 (line in Coconut source)
        _coconut_case_instance_4 = _coconut.instance_of(UTCTime, _coconut.typing.cast(UTCTime, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #53 (line in Coconut source)
        if _coconut.is_instance(like, _coconut_case_instance_4):  #53 (line in Coconut source)
            return t  #53 (line in Coconut source)
        _coconut_case_item_0 = like  #54 (line in Coconut source)
        _coconut_case_instance_5 = _coconut.instance_of(LocalTime, _coconut.typing.cast(LocalTime, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #54 (line in Coconut source)
        if _coconut.isinstance(t, UTCTime) and _coconut.bool():  #54 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_0, _coconut_case_instance_5)  #54 (line in Coconut source)
            _coconut_case_day_0 = _coconut.fields_of(UTCTime)(t)[0]  #54 (line in Coconut source)
            _coconut_case_time_0 = _coconut.fields_of(UTCTime)(t)[1]  #54 (line in Coconut source)
            return LocalTime(_coconut_case_day_0, timeToTimeOfDay(_coconut_case_time_0))  #54 (line in Coconut source)
        _coconut_case_item_1 = like  #55 (line in Coconut source)
        _coconut_case_instance_6 = _coconut.instance_of(Day, _coconut.typing.cast(Day, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #55 (line in Coconut source)
        if _coconut.isinstance(t, UTCTime) and _coconut.bool():  #55 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_1, _coconut_case_instance_6)  #55 (line in Coconut source)
            _coconut_case_day_1 = _coconut.fields_of(UTCTime)(t)[0]  #55 (line in Coconut source)
            return _coconut_case_day_1  #55 (line in Coconut source)
        _coconut_case_item_2 = like  #56 (line in Coconut source)
        _coconut_case_instance_7 = _coconut.instance_of(_datetime, _coconut.typing.cast(_datetime, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #56 (line in Coconut source)
        if _coconut.isinstance(t, UTCTime) and _coconut.bool():  #56 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_2, _coconut_case_instance_7)  #56 (line in Coconut source)
            _coconut_case_day_2 = _coconut.fields_of(UTCTime)(t)[0]  #56 (line in Coconut source)
            _coconut_case_time_1 = _coconut.fields_of(UTCTime)(t)[1]  #56 (line in Coconut source)
            return _epoch + _timedelta(  #56 (line in Coconut source)
                days=_coconut_case_day_2.toModifiedJulianDay, microseconds=_coconut_case_time_1.picoseconds // 10**6)  #57 (line in Coconut source)
        _coconut_case_instance_8 = _coconut.instance_of(_date, _coconut.typing.cast(_date, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #59 (line in Coconut source)
        if _coconut.is_instance(like, _coconut_case_instance_8):  #59 (line in Coconut source)
            _coconut_case_t_4 = _coconut_sentinel  #59 (line in Coconut source)
            return tvFromUTCTime(_epoch, _coconut_case_t_4).date()  #59 (line in Coconut source)
        raise TypeError(f"can't be plotted: {like!r}")  #61 (line in Coconut source)


else:  #47 (line in Coconut source)
    @_coconut_tco  #47 (line in Coconut source)
    @_coconut_match_params('0 like, t', {"like": 'T.Any', "t": 'UTCTime', "return": 'T.Any'})  #51 (line in Coconut source)
    def tvFromUTCTime(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #47 (line in Coconut source)
        """
    tvFromUTCTime :: TimeValue t => UTCTime -> t
    -- of the same type as the first argument
    """  #47 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #47 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #47 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #47 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #47 (line in Coconut source)
        if not _coconut_match_check_1:  #53 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #53 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("t" in _coconut_match_kwargs)):  #53 (line in Coconut source)
                if (isinstance)(_coconut_match_args[0], UTCTime):  #53 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("t")  #53 (line in Coconut source)
                    _coconut_match_set_name_t = _coconut_match_temp_7  #53 (line in Coconut source)
                    if not _coconut_match_kwargs:  #53 (line in Coconut source)
                        _coconut_match_check_1 = True  #53 (line in Coconut source)
            if _coconut_match_check_1:  #53 (line in Coconut source)
                t = _coconut_match_set_name_t  #53 (line in Coconut source)

                return t  #53 (line in Coconut source)

        if not _coconut_match_check_1:  #54 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #54 (line in Coconut source)
            if _coconut_match_args_len == 2:  #54 (line in Coconut source)
                if (isinstance)(_coconut_match_args[0], LocalTime):  #54 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[1]  #54 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_8, UTCTime):  #54 (line in Coconut source)
                        _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_8, UTCTime, 'UTCTime', 2)  # type: _coconut_matched_fields  #54 (line in Coconut source)
                        if _coconut_match_temp_9 is not None:  #54 (line in Coconut source)
                            _coconut_match_set_name_day = _coconut_match_temp_9[0]  #54 (line in Coconut source)
                            _coconut_match_set_name_time = _coconut_match_temp_9[1]  #54 (line in Coconut source)
                            if not _coconut_match_kwargs:  #54 (line in Coconut source)
                                _coconut_match_check_1 = True  #54 (line in Coconut source)
            if _coconut_match_check_1:  #54 (line in Coconut source)
                day = _coconut_match_set_name_day  #54 (line in Coconut source)
                time = _coconut_match_set_name_time  #54 (line in Coconut source)

                return _coconut_tail_call_of(LocalTime)(day, timeToTimeOfDay(time))  #54 (line in Coconut source)

        if not _coconut_match_check_1:  #55 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #55 (line in Coconut source)
            if _coconut_match_args_len == 2:  #55 (line in Coconut source)
                if (isinstance)(_coconut_match_args[0], Day):  #55 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[1]  #55 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_10, UTCTime):  #55 (line in Coconut source)
                        _coconut_match_temp_11 = _coconut_match_fields(_coconut_match_temp_10, UTCTime, 'UTCTime', 2)  # type: _coconut_matched_fields  #55 (line in Coconut source)
                        if _coconut_match_temp_11 is not None:  #55 (line in Coconut source)
                            _coconut_match_set_name_day = _coconut_match_temp_11[0]  #55 (line in Coconut source)
                            if not _coconut_match_kwargs:  #55 (line in Coconut source)
                                _coconut_match_check_1 = True  #55 (line in Coconut source)
            if _coconut_match_check_1:  #55 (line in Coconut source)
                day = _coconut_match_set_name_day  #55 (line in Coconut source)

                return day  #55 (line in Coconut source)

        if not _coconut_match_check_1:  #56 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #56 (line in Coconut source)
            if _coconut_match_args_len == 2:  #56 (line in Coconut source)
                if (isinstance)(_coconut_match_args[0], _datetime):  #56 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_args[1]  #56 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_12, UTCTime):  #56 (line in Coconut source)
                        _coconut_match_temp_13 = _coconut_match_fields(_coconut_match_temp_12, UTCTime, 'UTCTime', 2)  # type: _coconut_matched_fields  #56 (line in Coconut source)
                        if _coconut_match_temp_13 is not None:  #56 (line in Coconut source)
                            _coconut_match_set_name_day = _coconut_match_temp_13[0]  #56 (line in Coconut source)
                            _coconut_match_set_name_time = _coconut_match_temp_13[1]  #56 (line in Coconut source)
                            if not _coconut_match_kwargs:  #56 (line in Coconut source)
                                _coconut_match_check_1 = True  #56 (line in Coconut source)
            if _coconut_match_check_1:  #56 (line in Coconut source)
                day = _coconut_match_set_name_day  #56 (line in Coconut source)
                time = _coconut_match_set_name_time  #56 (line in Coconut source)

                return _epoch + _timedelta(  #56 (line in Coconut source)
                    days=day.toModifiedJulianDay, microseconds=time.picoseconds // 10**6)  #57 (line in Coconut source)

        if not _coconut_match_check_1:  #59 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #59 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("t" in _coconut_match_kwargs)):  #59 (line in Coconut source)
                if (isinstance)(_coconut_match_args[0], _date):  #59 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("t")  #59 (line in Coconut source)
                    _coconut_match_set_name_t = _coconut_match_temp_14  #59 (line in Coconut source)
                    if not _coconut_match_kwargs:  #59 (line in Coconut source)
                        _coconut_match_check_1 = True  #59 (line in Coconut source)
            if _coconut_match_check_1:  #59 (line in Coconut source)
                t = _coconut_match_set_name_t  #59 (line in Coconut source)

                return _coconut_tail_call_of(tvFromUTCTime(_epoch, t).date)()  #59 (line in Coconut source)

        if not _coconut_match_check_1:  #60 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #60 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("like" not in _coconut_match_kwargs):  #60 (line in Coconut source)
                _coconut_match_set_name_like = _coconut_match_args[0]  #60 (line in Coconut source)
                if not _coconut_match_kwargs:  #60 (line in Coconut source)
                    _coconut_match_check_1 = True  #60 (line in Coconut source)
            if _coconut_match_check_1:  #60 (line in Coconut source)
                like = _coconut_match_set_name_like  #60 (line in Coconut source)

                raise TypeError(f"can't be plotted: {like!r}")  #61 (line in Coconut source)



        if _coconut_match_check_1 is False:  #47 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def tvFromUTCTime:', _coconut_match_args, _coconut_match_kwargs)  #47 (line in Coconut source)




def doubleFromTimeValue(t: T.Any) -> float:  #64 (line in Coconut source)
    """
    doubleFromTimeValue :: TimeValue t => t -> Double
    -- in days
    """  #68 (line in Coconut source)
    utc = utctimeFromTV(t)  #69 (line in Coconut source)
    return utc.utctDay.toModifiedJulianDay + utc.utctDayTime.picoseconds / _DAY  #70 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(doubleFromTimeValue)  #64 (line in Coconut source)


@_coconut_tco  #73 (line in Coconut source)
def timeValueFromDouble(like: T.Any, d: float) -> T.Any:  #73 (line in Coconut source)
    """
    timeValueFromDouble :: TimeValue t => Double -> t
    -- of the same type as the first argument
    """  #77 (line in Coconut source)
    return _coconut_tail_call_of(tvFromUTCTime)(like, UTCTime(ModifiedJulianDay(int(d // 1)), picosecondsToDiffTime(round(d % 1 * _DAY))))  #78 (line in Coconut source)


# Sequences of times:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(timeValueFromDouble)  #73 (line in Coconut source)


if TYPE_CHECKING:  #84 (line in Coconut source)
    TimeSeq = _coconut.TypeAliasType("TimeSeq", '_coconut.typing.Callable[[UTCTime], (_coconut.typing.Tuple[_coconut.typing.Iterable[UTCTime], _coconut.typing.Iterable[UTCTime]])]')  # type: _coconut.typing.TypeAlias  #84 (line in Coconut source)
else:  #84 (line in Coconut source)
    TimeSeq = _coconut_type_alias('TimeSeq', '_coconut.typing.Callable[[UTCTime], (_coconut.typing.Tuple[_coconut.typing.Iterable[UTCTime], _coconut.typing.Iterable[UTCTime]])]', _coconut.globals())  #84 (line in Coconut source)

if TYPE_CHECKING:  #85 (line in Coconut source)
    TimeLabelFn = _coconut.TypeAliasType("TimeLabelFn", '_coconut.typing.Callable[[UTCTime], str]')  # type: _coconut.typing.TypeAlias  #85 (line in Coconut source)
else:  #85 (line in Coconut source)
    TimeLabelFn = _coconut_type_alias('TimeLabelFn', '_coconut.typing.Callable[[UTCTime], str]', _coconut.globals())  #85 (line in Coconut source)



class _coconut_union_TimeLabelAlignment(_coconut.union_base):  #88 (line in Coconut source)
    """
    data TimeLabelAlignment = UnderTicks | BetweenTicks
    """  #91 (line in Coconut source)
    __slots__ = ()  #88 (line in Coconut source)
    if TYPE_CHECKING:  #88 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[UnderTicks], _coconut.typing.Type[BetweenTicks]], ...]]'  #88 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_TimeLabelAlignment]]'  #88 (line in Coconut source)
    else:  #88 (line in Coconut source)
        _coconut_union_variants = ('UnderTicks', 'BetweenTicks')  #88 (line in Coconut source)
_coconut.class_named(_coconut_py_str('TimeLabelAlignment'))(_coconut_union_TimeLabelAlignment)  #88 (line in Coconut source)
class UnderTicks(_coconut_union_TimeLabelAlignment, _coconut.collections.namedtuple("UnderTicks", ()), _coconut.union_variant):  #92 (line in Coconut source)
    __slots__ = ()  #92 (line in Coconut source)
    _coconut_is_data = True  #92 (line in Coconut source)
    __match_args__ = ()  #92 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #92 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #92 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #92 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #92 (line in Coconut source)
    def __eq__(self, other):  #92 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #92 (line in Coconut source)
    def __hash__(self):  #92 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #92 (line in Coconut source)
    if not TYPE_CHECKING:  #92 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #92 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #92 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #92 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #92 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #92 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #92 (line in Coconut source)

class BetweenTicks(_coconut_union_TimeLabelAlignment, _coconut.collections.namedtuple("BetweenTicks", ()), _coconut.union_variant):  #93 (line in Coconut source)
    __slots__ = ()  #93 (line in Coconut source)
    _coconut_is_data = True  #93 (line in Coconut source)
    __match_args__ = ()  #93 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #93 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #93 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #93 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #93 (line in Coconut source)
    def __eq__(self, other):  #93 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #93 (line in Coconut source)
    def __hash__(self):  #93 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #93 (line in Coconut source)
    if not TYPE_CHECKING:  #93 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #93 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #93 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #93 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #93 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #93 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #93 (line in Coconut source)



if TYPE_CHECKING:  #88 (line in Coconut source)
    TimeLabelAlignment = UnderTicks | BetweenTicks  #88 (line in Coconut source)
else:  #88 (line in Coconut source)
    _coconut_union_TimeLabelAlignment.__union_variants__ = (UnderTicks, BetweenTicks)  #88 (line in Coconut source)
    _coconut_union_TimeLabelAlignment.__union__ = _coconut_union_TimeLabelAlignment  #88 (line in Coconut source)
    TimeLabelAlignment = _coconut_union_TimeLabelAlignment  #88 (line in Coconut source)

def _sequence(start: _coconut.typing.Callable[[UTCTime], UTCTime], move: _coconut.typing.Callable[[int, UTCTime], UTCTime]) -> TimeSeq:  #96 (line in Coconut source)
    """
    The times before one (the latest first), and those from it on, given the
    one that's at it or before it and how to go to others.
    """  #100 (line in Coconut source)

    def times(t: UTCTime) -> (_coconut.typing.Tuple[_coconut.typing.Iterable[UTCTime], _coconut.typing.Iterable[UTCTime]]):  #102 (line in Coconut source)
        first = start(t)  #103 (line in Coconut source)
        before = first if first < t else move(-1, first)  #104 (line in Coconut source)
        return (iterate(_coconut_partial(move, -1), before), iterate(_coconut_partial(move, 1), move(1, before)))  #105 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(times, None, lambda: {"UTCTime": lambda: UTCTime, "_coconut": lambda: _coconut})  #102 (line in Coconut source)


    return times  #107 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sequence)  #96 (line in Coconut source)


@_coconut_tco  #110 (line in Coconut source)
def secondSeq(seconds_: float) -> TimeSeq:  #110 (line in Coconut source)
    """
    secondSeq :: NominalDiffTime -> TimeSeq
    -- every so many seconds, since midnight
    """  #114 (line in Coconut source)
    step = round(seconds_ * 1000) * 10**9  #115 (line in Coconut source)

    @_coconut_tco  #117 (line in Coconut source)
    def move(n: int, t: UTCTime) -> UTCTime:  #117 (line in Coconut source)
        day, pico = divmod(t.utctDayTime.picoseconds + n * step, _DAY)  #118 (line in Coconut source)
        return _coconut_tail_call_of(UTCTime)(ModifiedJulianDay(t.utctDay.toModifiedJulianDay + day), picosecondsToDiffTime(pico))  #119 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(move, None, lambda: {"int": lambda: int, "UTCTime": lambda: UTCTime})  #117 (line in Coconut source)


    return _coconut_tail_call_of(_sequence)(  #121 (line in Coconut source)
        lambda t: UTCTime(t.utctDay, picosecondsToDiffTime(t.utctDayTime.picoseconds // step * step)), move)  #122 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(secondSeq)  #110 (line in Coconut source)


@_coconut_tco  #126 (line in Coconut source)
def _midnight(day: Day) -> UTCTime:  #126 (line in Coconut source)
    return _coconut_tail_call_of(UTCTime)(day, picosecondsToDiffTime(0))  #126 (line in Coconut source)


#: seconds :: TimeSeq
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_midnight)  #126 (line in Coconut source)


seconds: TimeSeq = secondSeq(1)  #130 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #130 (line in Coconut source)
#: minutes :: TimeSeq
minutes: TimeSeq = secondSeq(60)  #132 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #132 (line in Coconut source)
#: hours :: TimeSeq
hours: TimeSeq = secondSeq(3600)  #134 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #134 (line in Coconut source)
#: days :: TimeSeq
days: TimeSeq = secondSeq(86400)  #136 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #136 (line in Coconut source)


@_coconut_tco  #139 (line in Coconut source)
def _first_of_month(t: UTCTime) -> UTCTime:  #139 (line in Coconut source)
    year, month, _ = toGregorian(t.utctDay)  #140 (line in Coconut source)
    return _coconut_tail_call_of(_midnight)(fromGregorian(year, month, 1))  #141 (line in Coconut source)


#: months :: TimeSeq
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_first_of_month)  #139 (line in Coconut source)


months: TimeSeq = _sequence(_first_of_month, lambda n, t: _midnight(addGregorianMonthsClip(n, t.utctDay)))  #145 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #145 (line in Coconut source)

#: years :: TimeSeq
years: TimeSeq = _sequence(  #148 (line in Coconut source)
    lambda t: _midnight(fromGregorian(toGregorian(t.utctDay)[0], 1, 1)),  #149 (line in Coconut source)
    lambda n, t: _midnight(addGregorianMonthsClip(12 * n, t.utctDay)))  #150 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #148 (line in Coconut source)

#: noTime :: TimeSeq
noTime: TimeSeq = const(((), ()))  #154 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #154 (line in Coconut source)


def _covering(times: TimeSeq, lo: UTCTime, hi: UTCTime) -> _coconut.typing.Sequence[UTCTime]:  #157 (line in Coconut source)
    """
    coverTS :: TimeSeq -> UTCTime -> UTCTime -> [UTCTime]
    -- the times between two, and also one before and one after unless those
    --  are times of the sequence
    """  #162 (line in Coconut source)
    before, after = times(lo)  #163 (line in Coconut source)
    inside = list(takewhile(lambda t: t <= hi, after))  #164 (line in Coconut source)
    return [  #165 (line in Coconut source)
        *(_coconut_iter_getitem(before, _coconut.slice(None, 1)) if not inside or inside[0] != lo else ()),  #166 (line in Coconut source)
        *inside,  #167 (line in Coconut source)
        *(t for t in _coconut_iter_getitem(times(hi)[1], _coconut.slice(None, 1)) if t != hi)]  #168 (line in Coconut source)


# Axes:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_covering)  #157 (line in Coconut source)


def _with_length(sequence: TimeSeq, times: _coconut.typing.Sequence[UTCTime]) -> _coconut.typing.Sequence[UTCTime]:  #175 (line in Coconut source)
    """With another time, if there's only one."""  #176 (line in Coconut source)
    return times if len(times) > 1 else [*times, *_coconut_iter_getitem(sequence(times[0])[1], _coconut.slice(1, 2))]  #177 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_length)  #175 (line in Coconut source)


@_coconut_tco  #180 (line in Coconut source)
def timeValueAxis(  #180 (line in Coconut source)
    ticks: TimeSeq,  #181 (line in Coconut source)
    labels: TimeSeq,  #182 (line in Coconut source)
    show_label: TimeLabelFn,  #183 (line in Coconut source)
    align: TimeLabelAlignment,  #184 (line in Coconut source)
    contexts: TimeSeq,  #185 (line in Coconut source)
    show_context: TimeLabelFn,  #186 (line in Coconut source)
    context_align: TimeLabelAlignment,  #187 (line in Coconut source)
    xs: _coconut.typing.Sequence[T.Any],  #188 (line in Coconut source)
    ) -> AxisData[T.Any]:  #189 (line in Coconut source)
    """
    timeValueAxis :: TimeValue t => TimeSeq -> TimeSeq -> TimeLabelFn -> TimeLabelAlignment -> TimeSeq -> TimeLabelFn -> TimeLabelAlignment -> AxisFn t
    -- when to have small ticks; when to have big ones, with labels; and when
    --  the labels in the second row change
    """  #194 (line in Coconut source)
    times = [utctimeFromTV(x) for x in xs] or [_midnight(ModifiedJulianDay(0)),]  #195 (line in Coconut source)
    like = xs[0] if xs else times[0]  #196 (line in Coconut source)
    small = _with_length(ticks, _covering(ticks, min(times), max(times)))  #197 (line in Coconut source)
    first, last = small[0], small[-1]  #198 (line in Coconut source)
    big = [t for t in _covering(labels, first, last) if first <= t <= last]  #199 (line in Coconut source)
    convert = _coconut_partial(tvFromUTCTime, like)  #200 (line in Coconut source)

    def row(show: TimeLabelFn, sequence: TimeSeq, alignment: TimeLabelAlignment) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[UTCTime, str])]:  #202 (line in Coconut source)
        starts = _covering(sequence, first, last)  #203 (line in Coconut source)
        return [  #204 (line in Coconut source)
            (at, show(start)) for start, end in zip(starts, starts[1:])  #205 (line in Coconut source)
            for at in [_aligned(alignment, max(start, first), min(end, last)),] if first <= at <= last]  #206 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(row, None, lambda: {"TimeLabelFn": lambda: TimeLabelFn, "TimeSeq": lambda: TimeSeq, "TimeLabelAlignment": lambda: TimeLabelAlignment, "_coconut": lambda: _coconut, "UTCTime": lambda: UTCTime, "str": lambda: str})  #202 (line in Coconut source)


    ends = (first, last)  #209 (line in Coconut source)
    return _coconut_tail_call_of(AxisData)(  #210 (line in Coconut source)
        viewport=lambda range_, t: linMap(doubleFromTimeValue, ends, range_, t),  #212 (line in Coconut source)
        tropweiv=_coconut_partial(invLinMap, _coconut_partial(timeValueFromDouble, like), doubleFromTimeValue, ends),  #213 (line in Coconut source)
        ticks=[(convert(t), 2.0) for t in small] + [(convert(t), 5.0) for t in big],  #214 (line in Coconut source)
        labels=[row(show_label, labels, align), row(show_context, contexts, context_align)],  #215 (line in Coconut source)
        grid=[convert(t) for t in big])  #216 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(timeValueAxis)  #180 (line in Coconut source)


if TYPE_CHECKING:  #220 (line in Coconut source)
    @_coconut_tco  #220 (line in Coconut source)
    def _aligned(align: TimeLabelAlignment, start: UTCTime, end: UTCTime) -> UTCTime:  #220 (line in Coconut source)

        if _coconut.isinstance(align, UnderTicks):  #222 (line in Coconut source)
            return start  #222 (line in Coconut source)
        if _coconut.isinstance(align, BetweenTicks):  #223 (line in Coconut source)
            return timeValueFromDouble(  #223 (line in Coconut source)
                start, (doubleFromTimeValue(start) + doubleFromTimeValue(end)) / 2)  #224 (line in Coconut source)


        raise _coconut.NotImplementedError  #220 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_0(align: TimeLabelAlignment, start: UTCTime, end: UTCTime) -> None:  #220 (line in Coconut source)
        if _coconut.isinstance(align, UnderTicks) or _coconut.isinstance(align, BetweenTicks):  #220 (line in Coconut source)
            pass  #220 (line in Coconut source)
        else:  #220 (line in Coconut source)
            _coconut.match_must_be_total(align)  #220 (line in Coconut source)

else:  #220 (line in Coconut source)
    @_coconut_tco  #220 (line in Coconut source)
    @_coconut_match_params('1 align, start, end', {"align": 'TimeLabelAlignment', "start": 'UTCTime', "end": 'UTCTime', "return": 'UTCTime'})  #221 (line in Coconut source)
    def _aligned(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #220 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #220 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #220 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #220 (line in Coconut source)
        if not _coconut_match_check_2:  #222 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("start" not in _coconut_match_kwargs):  #222 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[0]  #222 (line in Coconut source)
                _coconut_match_set_name_start = _coconut_match_args[1]  #222 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_15, UnderTicks):  #222 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_temp_15 if _coconut_type(_coconut_match_temp_15) is UnderTicks and _coconut.len(_coconut_match_temp_15) == 0 else _coconut_match_data_fields(_coconut_match_temp_15, UnderTicks, 'UnderTicks', 0)  #222 (line in Coconut source)
                    if _coconut_match_temp_16 is not None:  #222 (line in Coconut source)
                        if not _coconut_match_kwargs:  #222 (line in Coconut source)
                            _coconut_match_check_2 = True  #222 (line in Coconut source)
            if _coconut_match_check_2:  #222 (line in Coconut source)
                start = _coconut_match_set_name_start  #222 (line in Coconut source)

                return start  #222 (line in Coconut source)

        if not _coconut_match_check_2:  #223 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("start" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("end" in _coconut_match_kwargs)):  #223 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[0]  #223 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("start")  #223 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("end")  #223 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_17, BetweenTicks):  #223 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_temp_17 if _coconut_type(_coconut_match_temp_17) is BetweenTicks and _coconut.len(_coconut_match_temp_17) == 0 else _coconut_match_data_fields(_coconut_match_temp_17, BetweenTicks, 'BetweenTicks', 0)  #223 (line in Coconut source)
                    _coconut_match_set_name_start = _coconut_match_temp_18  #223 (line in Coconut source)
                    _coconut_match_set_name_end = _coconut_match_temp_19  #223 (line in Coconut source)
                    if _coconut_match_temp_20 is not None:  #223 (line in Coconut source)
                        if not _coconut_match_kwargs:  #223 (line in Coconut source)
                            _coconut_match_check_2 = True  #223 (line in Coconut source)
            if _coconut_match_check_2:  #223 (line in Coconut source)
                start = _coconut_match_set_name_start  #223 (line in Coconut source)
                end = _coconut_match_set_name_end  #223 (line in Coconut source)

                return _coconut_tail_call_of(timeValueFromDouble)(  #223 (line in Coconut source)
                    start, (doubleFromTimeValue(start) + doubleFromTimeValue(end)) / 2)  #224 (line in Coconut source)



        if _coconut_match_check_2 is False:  #220 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _aligned:', _coconut_match_args, _coconut_match_kwargs)  #220 (line in Coconut source)




_under = UnderTicks()  #228 (line in Coconut source)
_between = BetweenTicks()  #229 (line in Coconut source)
_none = (noTime, "", _between)  #230 (line in Coconut source)
_seconds = (seconds, "%M:%S", _between)  #231 (line in Coconut source)
_minutes = (minutes, "%d-%b-%y %H:%M", _between)  #232 (line in Coconut source)
_hours = (hours, "%d-%b-%y %H:00", _between)  #233 (line in Coconut source)
_days = (days, "%d-%b-%y", _between)  #234 (line in Coconut source)
_months = (months, "%b-%y", _between)  #235 (line in Coconut source)
_years = (years, "%Y", _between)  #236 (line in Coconut source)

if TYPE_CHECKING:  #238 (line in Coconut source)
    _Row = _coconut.TypeAliasType("_Row", '(_coconut.typing.Tuple[TimeSeq, str, TimeLabelAlignment])')  # type: _coconut.typing.TypeAlias  #238 (line in Coconut source)
else:  #238 (line in Coconut source)
    _Row = _coconut_type_alias('_Row', '(_coconut.typing.Tuple[TimeSeq, str, TimeLabelAlignment])', _coconut.globals())  #238 (line in Coconut source)


# For up to how many seconds, the ticks, the labels, and the second row's labels
_scales: _coconut.typing.Sequence[(_coconut.typing.Tuple[float, TimeSeq, _Row, _Row])] = [  #241 (line in Coconut source)
    (0.01, secondSeq(0.001), (secondSeq(0.001), "%S%Q", _under), _none),  #242 (line in Coconut source)
    (0.1, secondSeq(0.01), (secondSeq(0.01), "%S%Q", _under), _none),  #243 (line in Coconut source)
    (1, secondSeq(0.01), (secondSeq(0.1), "%S%Q", _under), _seconds),  #244 (line in Coconut source)
    (5, secondSeq(0.1), (seconds, "%M:%S%Q", _under), _seconds),  #245 (line in Coconut source)
    (32, seconds, (seconds, "%Ss", _under), _minutes),  #246 (line in Coconut source)
    (120, seconds, (secondSeq(5), "%Ss", _under), _minutes),  #247 (line in Coconut source)
    (7 * 60, secondSeq(5), (minutes, "%Mm", _under), _hours),  #248 (line in Coconut source)
    (32 * 60, minutes, (minutes, "%Mm", _under), _hours),  #249 (line in Coconut source)
    (90 * 60, minutes, (secondSeq(300), "%Mm", _under), _hours),  #250 (line in Coconut source)
    (4 * 3600, secondSeq(300), (hours, "%H:%M", _under), _days),  #251 (line in Coconut source)
    (32 * 3600, hours, (hours, "%H:%M", _under), _days),  #252 (line in Coconut source)
    (4 * 86400, hours, _days, _none),  #253 (line in Coconut source)
    (12 * 86400, days, (days, "%d-%b", _between), _years),  #254 (line in Coconut source)
    (45 * 86400, days, (days, "%d", _between), _months),  #255 (line in Coconut source)
    (95 * 86400, days, _months, _none),  #256 (line in Coconut source)
    (450 * 86400, months, _months, _none),  #257 (line in Coconut source)
    (735 * 86400, months, (months, "%b", _between), _years),  #258 (line in Coconut source)
    (1800 * 86400, months, _years, _none)]  #259 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #241 (line in Coconut source)


@_coconut_tco  #263 (line in Coconut source)
def autoTimeValueAxis(xs: _coconut.typing.Sequence[T.Any]) -> AxisData[T.Any]:  #263 (line in Coconut source)
    """
    autoTimeValueAxis :: TimeValue t => AxisFn t
    -- from thousandths of seconds to years, whichever fits
    """  #267 (line in Coconut source)
    times = [utctimeFromTV(x) for x in xs]  #268 (line in Coconut source)
    length = nominalDiffTimeToSeconds(diffUTCTime(max(times), min(times))) if len(set(times)) > 1 else 86400  #269 (line in Coconut source)
    if TYPE_CHECKING:  #270 (line in Coconut source)
        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(length < most) for [most, _coconut_wildcard, _coconut_wildcard, _coconut_wildcard] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #271 (line in Coconut source)
    else:  #270 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #270 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #270 (line in Coconut source)
            _coconut_match_check_3 = False  #270 (line in Coconut source)
            if TYPE_CHECKING:  #270 (line in Coconut source)
                _coconut_match_set_name_most = _coconut_sentinel  #270 (line in Coconut source)
                most = _coconut_sentinel  #270 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #271 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #270 (line in Coconut source)
            if _coconut_match_args_len == 1:  #270 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[0]  #270 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_21, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_21, _coconut.list) or _coconut.isinstance(_coconut_match_temp_21, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_21) == 4):  #270 (line in Coconut source)
                    _coconut_match_set_name_most = _coconut_match_temp_21[0]  #270 (line in Coconut source)
                    if not _coconut_match_kwargs:  #270 (line in Coconut source)
                        _coconut_match_check_3 = True  #270 (line in Coconut source)
            if _coconut_match_check_3:  #270 (line in Coconut source)
                most = _coconut_match_set_name_most  #270 (line in Coconut source)
            if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_21, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_21, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_21, _coconut.str_like_types)):  #270 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'filter((def ((most, _, _, _)) => length < most), _scales), (0, years, _years, _none)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #270 (line in Coconut source)
            if _coconut_match_check_3 is False:  #270 (line in Coconut source)
                raise _coconut_FunctionMatchError('filter((def ((most, _, _, _)) => length < most), _scales), (0, years, _years, _none)', _coconut_match_args, _coconut_match_kwargs)  #270 (line in Coconut source)
            return length < most  #271 (line in Coconut source)

    _, ticks, (labels, shown, align), (contexts, shown_context, context_align) = next(  #270 (line in Coconut source)
        filter((((lambda _coconut_lambda_arg_0: ([(length < most) for [most, _coconut_wildcard, _coconut_wildcard, _coconut_wildcard] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)), _scales), (0, years, _years, _none))  #271 (line in Coconut source)
    def _coconut_lambda_1(style: str):  #273 (line in Coconut source)
        return _coconut_partial(formatTime, defaultTimeLocale, style)  #273 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_1, None, lambda: {"str": lambda: str})  #273 (line in Coconut source)



    show = _coconut_lambda_1  #273 (line in Coconut source)
    return _coconut_tail_call_of(timeValueAxis)(ticks, labels, show(shown), align, contexts, show(shown_context), context_align, xs)  #274 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(autoTimeValueAxis)  #263 (line in Coconut source)


__all__ = [  #277 (line in Coconut source)
    "utctimeFromTV",  #278 (line in Coconut source)
    "tvFromUTCTime",  #279 (line in Coconut source)
    "doubleFromTimeValue",  #280 (line in Coconut source)
    "timeValueFromDouble",  #281 (line in Coconut source)
    "TimeSeq",  #282 (line in Coconut source)
    "TimeLabelFn",  #283 (line in Coconut source)
    "TimeLabelAlignment",  #284 (line in Coconut source)
    "UnderTicks",  #285 (line in Coconut source)
    "BetweenTicks",  #286 (line in Coconut source)
    "secondSeq",  #287 (line in Coconut source)
    "seconds",  #288 (line in Coconut source)
    "minutes",  #289 (line in Coconut source)
    "hours",  #290 (line in Coconut source)
    "days",  #291 (line in Coconut source)
    "months",  #292 (line in Coconut source)
    "years",  #293 (line in Coconut source)
    "noTime",  #294 (line in Coconut source)
    "timeValueAxis",  #295 (line in Coconut source)
    "autoTimeValueAxis"]  #296 (line in Coconut source)
