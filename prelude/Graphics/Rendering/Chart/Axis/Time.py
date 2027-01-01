#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xf1f27482

# Compiled with Coconut version 3.4.0-post_dev141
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
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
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
            # (pickling what the header defines needs the name that other processes can import it by)
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-4])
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



if TYPE_CHECKING:  #9 (line in Coconut source)
    import typing as T  #9 (line in Coconut source)
else:  #9 (line in Coconut source)
    try:  #9 (line in Coconut source)
        T = _coconut.typing  #9 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #9 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #9 (line in Coconut source)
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
from prelude.Data.Time.Format import defaultTimeLocale  #25 (line in Coconut source)
from prelude.Data.Time.Format import formatTime  #25 (line in Coconut source)
from prelude.Data.Time.LocalTime import LocalTime  #26 (line in Coconut source)
from prelude.Data.Time.LocalTime import timeOfDayToTime  #26 (line in Coconut source)
from prelude.Data.Time.LocalTime import timeToTimeOfDay  #26 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Axis.Types import AxisData  #27 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Axis.Types import invLinMap  #27 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Axis.Types import linMap  #27 (line in Coconut source)


_DAY = 86400 * 10**12  #30 (line in Coconut source)
_epoch = _datetime(1858, 11, 17)  #31 (line in Coconut source)


if TYPE_CHECKING:  #34 (line in Coconut source)
    @_coconut_tco  #34 (line in Coconut source)
    def utctimeFromTV(t: T.Any) -> UTCTime:  #34 (line in Coconut source)
        """
    utctimeFromTV :: TimeValue t => t -> UTCTime
    """  #34 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, LocalTime, 'LocalTime', 2)  # type: _coconut_matched_fields  #40 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(UTCTime, _coconut.typing.cast(UTCTime, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #39 (line in Coconut source)
        if _coconut.is_instance(t, _coconut_case_instance_0):  #39 (line in Coconut source)
            _coconut_case_t_0 = t  #39 (line in Coconut source)
            return _coconut_case_t_0  #39 (line in Coconut source)
        if _coconut.isinstance(t, LocalTime):  #40 (line in Coconut source)
            day = _coconut.data_fields_tuple(_coconut.fields_of(LocalTime)(t))[0]  #40 (line in Coconut source)
            tod = _coconut.data_fields_tuple(_coconut.fields_of(LocalTime)(t))[1]  #40 (line in Coconut source)
            return UTCTime(day, timeOfDayToTime(tod))  #40 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(Day, _coconut.typing.cast(Day, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #41 (line in Coconut source)
        if _coconut.is_instance(t, _coconut_case_instance_1):  #41 (line in Coconut source)
            _coconut_case_t_1 = t  #41 (line in Coconut source)
            return UTCTime(_coconut_case_t_1, picosecondsToDiffTime(0))  #41 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(_datetime, _coconut.typing.cast(_datetime, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #42 (line in Coconut source)
        if _coconut.is_instance(t, _coconut_case_instance_2):  #42 (line in Coconut source)
            _coconut_case_t_2 = t  #42 (line in Coconut source)
            since = _coconut_case_t_2.replace(tzinfo=None) - _epoch  #43 (line in Coconut source)
            return UTCTime(  #44 (line in Coconut source)
                ModifiedJulianDay(since.days),  #45 (line in Coconut source)
                picosecondsToDiffTime((since.seconds * 10**6 + since.microseconds) * 10**6))  #46 (line in Coconut source)
        _coconut_case_instance_3 = _coconut.instance_of(_date, _coconut.typing.cast(_date, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #48 (line in Coconut source)
        if _coconut.is_instance(t, _coconut_case_instance_3):  #48 (line in Coconut source)
            _coconut_case_t_3 = t  #48 (line in Coconut source)
            return utctimeFromTV(_datetime(_coconut_case_t_3.year, _coconut_case_t_3.month, _coconut_case_t_3.day))  #48 (line in Coconut source)
        raise TypeError(f"can't be plotted: {t!r}")  #50 (line in Coconut source)


else:  #34 (line in Coconut source)
    @_coconut_tco  #34 (line in Coconut source)
    @_coconut_match_params('0 t', {"t": 'T.Any', "return": 'UTCTime'})  #34 (line in Coconut source)
    def utctimeFromTV(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #34 (line in Coconut source)
        """
    utctimeFromTV :: TimeValue t => t -> UTCTime
    """  #34 (line in Coconut source)
        while True:  #34 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #34 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #34 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #34 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #34 (line in Coconut source)
            if not _coconut_match_check_0:  #39 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #39 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("t" in _coconut_match_kwargs)):  #39 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("t")  #39 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_0, UTCTime):  #39 (line in Coconut source)
                        _coconut_match_set_name_t = _coconut_match_temp_0  #39 (line in Coconut source)
                        if not _coconut_match_kwargs:  #39 (line in Coconut source)
                            _coconut_match_check_0 = True  #39 (line in Coconut source)
                if _coconut_match_check_0:  #39 (line in Coconut source)
                    t = _coconut_match_set_name_t  #39 (line in Coconut source)

                    return t  #39 (line in Coconut source)

            if not _coconut_match_check_0:  #40 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #40 (line in Coconut source)
                if _coconut_match_args_len == 1:  #40 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[0]  #40 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_1, LocalTime if TYPE_CHECKING or _coconut_type(LocalTime) is _coconut_type else _coconut_checkable(LocalTime)):  #40 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut_match_fields(_coconut_match_temp_1, LocalTime, 'LocalTime', 2)  # type: _coconut_matched_fields  #40 (line in Coconut source)
                        if _coconut_match_temp_2 is not None:  #40 (line in Coconut source)
                            _coconut_match_set_name_day = _coconut_match_temp_2[0]  #40 (line in Coconut source)
                            _coconut_match_set_name_tod = _coconut_match_temp_2[1]  #40 (line in Coconut source)
                            if not _coconut_match_kwargs:  #40 (line in Coconut source)
                                _coconut_match_check_0 = True  #40 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_2 is None:  #40 (line in Coconut source)
                            _coconut_match_check_0 = None  #40 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_1, LocalTime, 'LocalTime', 2, ())  #40 (line in Coconut source)
                if _coconut_match_check_0:  #40 (line in Coconut source)
                    day = _coconut_match_set_name_day  #40 (line in Coconut source)
                    tod = _coconut_match_set_name_tod  #40 (line in Coconut source)

                    return _coconut_tail_call_of(UTCTime)(day, timeOfDayToTime(tod))  #40 (line in Coconut source)

            if not _coconut_match_check_0:  #41 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #41 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("t" in _coconut_match_kwargs)):  #41 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("t")  #41 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_3, Day):  #41 (line in Coconut source)
                        _coconut_match_set_name_t = _coconut_match_temp_3  #41 (line in Coconut source)
                        if not _coconut_match_kwargs:  #41 (line in Coconut source)
                            _coconut_match_check_0 = True  #41 (line in Coconut source)
                if _coconut_match_check_0:  #41 (line in Coconut source)
                    t = _coconut_match_set_name_t  #41 (line in Coconut source)

                    return _coconut_tail_call_of(UTCTime)(t, picosecondsToDiffTime(0))  #41 (line in Coconut source)

            if not _coconut_match_check_0:  #42 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #42 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("t" in _coconut_match_kwargs)):  #42 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("t")  #42 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_4, _datetime):  #42 (line in Coconut source)
                        _coconut_match_set_name_t = _coconut_match_temp_4  #42 (line in Coconut source)
                        if not _coconut_match_kwargs:  #42 (line in Coconut source)
                            _coconut_match_check_0 = True  #42 (line in Coconut source)
                if _coconut_match_check_0:  #42 (line in Coconut source)
                    t = _coconut_match_set_name_t  #42 (line in Coconut source)

                    since = t.replace(tzinfo=None) - _epoch  #43 (line in Coconut source)
                    return _coconut_tail_call_of(UTCTime)(  #44 (line in Coconut source)
                        ModifiedJulianDay(since.days),  #45 (line in Coconut source)
                        picosecondsToDiffTime((since.seconds * 10**6 + since.microseconds) * 10**6))  #46 (line in Coconut source)

            if not _coconut_match_check_0:  #48 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #48 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("t" in _coconut_match_kwargs)):  #48 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("t")  #48 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_5, _date):  #48 (line in Coconut source)
                        _coconut_match_set_name_t = _coconut_match_temp_5  #48 (line in Coconut source)
                        if not _coconut_match_kwargs:  #48 (line in Coconut source)
                            _coconut_match_check_0 = True  #48 (line in Coconut source)
                if _coconut_match_check_0:  #48 (line in Coconut source)
                    t = _coconut_match_set_name_t  #48 (line in Coconut source)

                    try:  #48 (line in Coconut source)
                        _coconut_tre_check_0 = utctimeFromTV is _coconut_recursive_func_0  #48 (line in Coconut source)
                    except _coconut.NameError:  #48 (line in Coconut source)
                        _coconut_tre_check_0 = False  #48 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #48 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = (_datetime(t.year, t.month, t.day),), {}  #48 (line in Coconut source)
                        continue  #48 (line in Coconut source)
                    else:  #48 (line in Coconut source)
                        return _coconut_tail_call_of(utctimeFromTV)(_datetime(t.year, t.month, t.day))  #48 (line in Coconut source)


            if not _coconut_match_check_0:  #49 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #49 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("t" in _coconut_match_kwargs)):  #49 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("t")  #49 (line in Coconut source)
                    _coconut_match_set_name_t = _coconut_match_temp_6  #49 (line in Coconut source)
                    if not _coconut_match_kwargs:  #49 (line in Coconut source)
                        _coconut_match_check_0 = True  #49 (line in Coconut source)
                if _coconut_match_check_0:  #49 (line in Coconut source)
                    t = _coconut_match_set_name_t  #49 (line in Coconut source)

                    raise TypeError(f"can't be plotted: {t!r}")  #50 (line in Coconut source)



            if not _coconut_match_check_0:  #34 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def utctimeFromTV', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #34 (line in Coconut source)
            return None  #34 (line in Coconut source)

    _coconut_recursive_func_0 = utctimeFromTV  #34 (line in Coconut source)



if TYPE_CHECKING:  #53 (line in Coconut source)
    @_coconut_tco  #53 (line in Coconut source)
    def tvFromUTCTime(like: T.Any, t: UTCTime) -> T.Any:  #53 (line in Coconut source)
        """
    tvFromUTCTime :: TimeValue t => UTCTime -> t
    -- of the same type as the first argument
    """  #53 (line in Coconut source)

        _coconut_case_fields_1 = _coconut_match_fields(None, UTCTime, 'UTCTime', 2)  # type: _coconut_matched_fields  #60 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, UTCTime, 'UTCTime', 2)  # type: _coconut_matched_fields  #64 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, UTCTime, 'UTCTime', 2)  # type: _coconut_matched_fields  #65 (line in Coconut source)
        _coconut_case_instance_4 = _coconut.instance_of(UTCTime, _coconut.typing.cast(UTCTime, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #59 (line in Coconut source)
        if _coconut.is_instance(like, _coconut_case_instance_4):  #59 (line in Coconut source)
            return t  #59 (line in Coconut source)
        _coconut_case_item_0 = like  #60 (line in Coconut source)
        _coconut_case_instance_5 = _coconut.instance_of(LocalTime, _coconut.typing.cast(LocalTime, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #60 (line in Coconut source)
        if _coconut.isinstance(t, UTCTime) and _coconut.bool():  #62 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_0, _coconut_case_instance_5)  #62 (line in Coconut source)
            _coconut_case_day_0 = _coconut.data_fields_tuple(_coconut.fields_of(UTCTime)(t))[0]  #62 (line in Coconut source)
            _coconut_case_time_0 = _coconut.data_fields_tuple(_coconut.fields_of(UTCTime)(t))[1]  #62 (line in Coconut source)
            return LocalTime(_coconut_case_day_0, timeToTimeOfDay(_coconut_case_time_0))  #63 (line in Coconut source)
        _coconut_case_item_1 = like  #64 (line in Coconut source)
        _coconut_case_instance_6 = _coconut.instance_of(Day, _coconut.typing.cast(Day, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #64 (line in Coconut source)
        if _coconut.isinstance(t, UTCTime) and _coconut.bool():  #64 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_1, _coconut_case_instance_6)  #64 (line in Coconut source)
            _coconut_case_day_1 = _coconut.data_fields_tuple(_coconut.fields_of(UTCTime)(t))[0]  #64 (line in Coconut source)
            return _coconut_case_day_1  #64 (line in Coconut source)
        _coconut_case_item_2 = like  #65 (line in Coconut source)
        _coconut_case_instance_7 = _coconut.instance_of(_datetime, _coconut.typing.cast(_datetime, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #65 (line in Coconut source)
        if _coconut.isinstance(t, UTCTime) and _coconut.bool():  #65 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_2, _coconut_case_instance_7)  #65 (line in Coconut source)
            _coconut_case_day_2 = _coconut.data_fields_tuple(_coconut.fields_of(UTCTime)(t))[0]  #65 (line in Coconut source)
            _coconut_case_time_1 = _coconut.data_fields_tuple(_coconut.fields_of(UTCTime)(t))[1]  #65 (line in Coconut source)
            return _epoch + _timedelta(  #65 (line in Coconut source)
                days=_coconut_case_day_2.toModifiedJulianDay, microseconds=_coconut_case_time_1.picoseconds // 10**6)  #66 (line in Coconut source)
        _coconut_case_instance_8 = _coconut.instance_of(_date, _coconut.typing.cast(_date, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #68 (line in Coconut source)
        if _coconut.is_instance(like, _coconut_case_instance_8):  #68 (line in Coconut source)
            _coconut_case_t_4 = _coconut_sentinel  #68 (line in Coconut source)
            return tvFromUTCTime(_epoch, _coconut_case_t_4).date()  #68 (line in Coconut source)
        _coconut_case_like_0 = _coconut_sentinel  #69 (line in Coconut source)
        raise TypeError(f"can't be plotted: {_coconut_case_like_0!r}")  #70 (line in Coconut source)


else:  #53 (line in Coconut source)
    @_coconut_tco  #53 (line in Coconut source)
    @_coconut_match_params('0 like, t', {"like": 'T.Any', "t": 'UTCTime', "return": 'T.Any'})  #53 (line in Coconut source)
    def tvFromUTCTime(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #53 (line in Coconut source)
        """
    tvFromUTCTime :: TimeValue t => UTCTime -> t
    -- of the same type as the first argument
    """  #53 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #53 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #53 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #53 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #53 (line in Coconut source)
        if not TYPE_CHECKING:  #53 (line in Coconut source)
            _coconut_match_temp_7 = _coconut_sentinel  #53 (line in Coconut source)
        if not _coconut_match_check_1:  #59 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #59 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("t" in _coconut_match_kwargs)):  #59 (line in Coconut source)
                if (isinstance)(_coconut_match_args[0], UTCTime):  #59 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("t")  #59 (line in Coconut source)
                    _coconut_match_set_name_t = _coconut_match_temp_8  #59 (line in Coconut source)
                    if not _coconut_match_kwargs:  #59 (line in Coconut source)
                        _coconut_match_check_1 = True  #59 (line in Coconut source)
            if _coconut_match_check_1:  #59 (line in Coconut source)
                t = _coconut_match_set_name_t  #59 (line in Coconut source)

                return t  #59 (line in Coconut source)

        if not _coconut_match_check_1:  #60 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #60 (line in Coconut source)
            if _coconut_match_args_len == 2:  #60 (line in Coconut source)
                if (isinstance)(_coconut_match_args[0], LocalTime):  #60 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_args[1]  #60 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_9,  #60 (line in Coconut source)
                        UTCTime if TYPE_CHECKING or _coconut_type(UTCTime) is _coconut_type else _coconut_checkable(UTCTime)):  #62 (line in Coconut source)
                        _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_9, UTCTime, 'UTCTime', 2)  # type: _coconut_matched_fields  #60 (line in Coconut source)
                        if _coconut_match_temp_7 is not None:  #60 (line in Coconut source)
                            _coconut_match_set_name_day = _coconut_match_temp_7[0]  #60 (line in Coconut source)
                            _coconut_match_set_name_time = _coconut_match_temp_7[1]  #60 (line in Coconut source)
                            if not _coconut_match_kwargs:  #60 (line in Coconut source)
                                _coconut_match_check_1 = True  #60 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_7 is None:  #60 (line in Coconut source)
                            _coconut_match_check_1 = None  #60 (line in Coconut source)
                            _coconut_match_left_out_1 = (_coconut_match_temp_9, UTCTime, 'UTCTime', 2, ())  #60 (line in Coconut source)
            if _coconut_match_check_1:  #60 (line in Coconut source)
                day = _coconut_match_set_name_day  #60 (line in Coconut source)
                time = _coconut_match_set_name_time  #60 (line in Coconut source)

                return _coconut_tail_call_of(LocalTime)(day, timeToTimeOfDay(time))  #63 (line in Coconut source)

        if not _coconut_match_check_1:  #64 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #64 (line in Coconut source)
            if _coconut_match_args_len == 2:  #64 (line in Coconut source)
                if (isinstance)(_coconut_match_args[0], Day):  #64 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[1]  #64 (line in Coconut source)
                    if (not TYPE_CHECKING and _coconut_match_temp_7 is _coconut_match_temp_10 or _coconut.isinstance(_coconut_match_temp_10, UTCTime if TYPE_CHECKING or _coconut_type(UTCTime) is _coconut_type else _coconut_checkable(UTCTime))):  #64 (line in Coconut source)
                        _coconut_match_temp_11 = _coconut_match_fields(_coconut_match_temp_10, UTCTime, 'UTCTime', 2) if TYPE_CHECKING or _coconut_match_temp_7 is not _coconut_match_temp_10 else _coconut_match_temp_10  # type: _coconut_matched_fields  #64 (line in Coconut source)
                        if _coconut_match_temp_11 is not None:  #64 (line in Coconut source)
                            _coconut_match_set_name_day = _coconut_match_temp_11[0]  #64 (line in Coconut source)
                            if not _coconut_match_kwargs:  #64 (line in Coconut source)
                                _coconut_match_check_1 = True  #64 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_11 is None:  #64 (line in Coconut source)
                            _coconut_match_check_1 = None  #64 (line in Coconut source)
                            _coconut_match_left_out_1 = (_coconut_match_temp_10, UTCTime, 'UTCTime', 2, ())  #64 (line in Coconut source)
            if _coconut_match_check_1:  #64 (line in Coconut source)
                day = _coconut_match_set_name_day  #64 (line in Coconut source)

                return day  #64 (line in Coconut source)

        if not _coconut_match_check_1:  #65 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #65 (line in Coconut source)
            if _coconut_match_args_len == 2:  #65 (line in Coconut source)
                if (isinstance)(_coconut_match_args[0], _datetime):  #65 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_args[1]  #65 (line in Coconut source)
                    if (not TYPE_CHECKING and _coconut_match_temp_7 is _coconut_match_temp_12 or _coconut.isinstance(_coconut_match_temp_12, UTCTime if TYPE_CHECKING or _coconut_type(UTCTime) is _coconut_type else _coconut_checkable(UTCTime))):  #65 (line in Coconut source)
                        _coconut_match_temp_13 = _coconut_match_fields(_coconut_match_temp_12, UTCTime, 'UTCTime', 2) if TYPE_CHECKING or _coconut_match_temp_7 is not _coconut_match_temp_12 else _coconut_match_temp_12  # type: _coconut_matched_fields  #65 (line in Coconut source)
                        if _coconut_match_temp_13 is not None:  #65 (line in Coconut source)
                            _coconut_match_set_name_day = _coconut_match_temp_13[0]  #65 (line in Coconut source)
                            _coconut_match_set_name_time = _coconut_match_temp_13[1]  #65 (line in Coconut source)
                            if not _coconut_match_kwargs:  #65 (line in Coconut source)
                                _coconut_match_check_1 = True  #65 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_13 is None:  #65 (line in Coconut source)
                            _coconut_match_check_1 = None  #65 (line in Coconut source)
                            _coconut_match_left_out_1 = (_coconut_match_temp_12, UTCTime, 'UTCTime', 2, ())  #65 (line in Coconut source)
            if _coconut_match_check_1:  #65 (line in Coconut source)
                day = _coconut_match_set_name_day  #65 (line in Coconut source)
                time = _coconut_match_set_name_time  #65 (line in Coconut source)

                return _epoch + _timedelta(  #65 (line in Coconut source)
                    days=day.toModifiedJulianDay, microseconds=time.picoseconds // 10**6)  #66 (line in Coconut source)

        if not _coconut_match_check_1:  #68 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #68 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("t" in _coconut_match_kwargs)):  #68 (line in Coconut source)
                if (isinstance)(_coconut_match_args[0], _date):  #68 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("t")  #68 (line in Coconut source)
                    _coconut_match_set_name_t = _coconut_match_temp_14  #68 (line in Coconut source)
                    if not _coconut_match_kwargs:  #68 (line in Coconut source)
                        _coconut_match_check_1 = True  #68 (line in Coconut source)
            if _coconut_match_check_1:  #68 (line in Coconut source)
                t = _coconut_match_set_name_t  #68 (line in Coconut source)

                return _coconut_tail_call_of(tvFromUTCTime(_epoch, t).date)()  #68 (line in Coconut source)

        if not _coconut_match_check_1:  #69 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #69 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("like" not in _coconut_match_kwargs):  #69 (line in Coconut source)
                _coconut_match_set_name_like = _coconut_match_args[0]  #69 (line in Coconut source)
                if not _coconut_match_kwargs:  #69 (line in Coconut source)
                    _coconut_match_check_1 = True  #69 (line in Coconut source)
            if _coconut_match_check_1:  #69 (line in Coconut source)
                like = _coconut_match_set_name_like  #69 (line in Coconut source)

                raise TypeError(f"can't be plotted: {like!r}")  #70 (line in Coconut source)



        if not _coconut_match_check_1:  #53 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def tvFromUTCTime', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_1)  #53 (line in Coconut source)




def doubleFromTimeValue(t: T.Any) -> float:  #73 (line in Coconut source)
    """
    doubleFromTimeValue :: TimeValue t => t -> Double
    -- in days
    """  #77 (line in Coconut source)
    utc = utctimeFromTV(t)  #78 (line in Coconut source)
    return utc.utctDay.toModifiedJulianDay + utc.utctDayTime.picoseconds / _DAY  #79 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(doubleFromTimeValue)  #73 (line in Coconut source)


@_coconut_tco  #82 (line in Coconut source)
def timeValueFromDouble(like: T.Any, d: float) -> T.Any:  #82 (line in Coconut source)
    """
    timeValueFromDouble :: TimeValue t => Double -> t
    -- of the same type as the first argument
    """  #86 (line in Coconut source)
    return _coconut_tail_call_of(tvFromUTCTime)(  #87 (line in Coconut source)
        like,  #88 (line in Coconut source)
        UTCTime(  #89 (line in Coconut source)
            ModifiedJulianDay(int(d // 1)), picosecondsToDiffTime(round(d % 1 * _DAY))))  #90 (line in Coconut source)


# Sequences of times:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(timeValueFromDouble)  #82 (line in Coconut source)


if TYPE_CHECKING:  #98 (line in Coconut source)
    TimeSeq = _coconut.TypeAliasType("TimeSeq", '_coconut.typing.Callable[[UTCTime], (_coconut.typing.Tuple[_coconut.typing.Iterable[UTCTime], _coconut.typing.Iterable[UTCTime]])]')  # type: _coconut.typing.TypeAlias  #98 (line in Coconut source)
else:  #98 (line in Coconut source)
    TimeSeq = _coconut_type_alias('TimeSeq', '_coconut.typing.Callable[[UTCTime], (_coconut.typing.Tuple[_coconut.typing.Iterable[UTCTime], _coconut.typing.Iterable[UTCTime]])]', _coconut.globals())  #98 (line in Coconut source)

if TYPE_CHECKING:  #99 (line in Coconut source)
    TimeLabelFn = _coconut.TypeAliasType("TimeLabelFn", '_coconut.typing.Callable[[UTCTime], str]')  # type: _coconut.typing.TypeAlias  #99 (line in Coconut source)
else:  #99 (line in Coconut source)
    TimeLabelFn = _coconut_type_alias('TimeLabelFn', '_coconut.typing.Callable[[UTCTime], str]', _coconut.globals())  #99 (line in Coconut source)



class _coconut_union_TimeLabelAlignment(_coconut.union_base):  #102 (line in Coconut source)
    """
    data TimeLabelAlignment = UnderTicks | BetweenTicks
    """  #105 (line in Coconut source)
    __slots__ = ()  #102 (line in Coconut source)
    if TYPE_CHECKING:  #102 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[UnderTicks], _coconut.typing.Type[BetweenTicks]], ...]]'  #102 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_TimeLabelAlignment]]'  #102 (line in Coconut source)
    else:  #102 (line in Coconut source)
        _coconut_union_variants = ('UnderTicks', 'BetweenTicks')  #102 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_TimeLabelAlignment = _coconut.class_named(_coconut_py_str('TimeLabelAlignment'))(_coconut_union_TimeLabelAlignment)  #102 (line in Coconut source)
class UnderTicks(_coconut_union_TimeLabelAlignment, _coconut.collections.namedtuple("UnderTicks", ()), _coconut.union_variant):  #106 (line in Coconut source)
    __slots__ = ()  #106 (line in Coconut source)
    _coconut_is_data = True  #106 (line in Coconut source)
    __match_args__ = ()  #106 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #106 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #106 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #106 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #106 (line in Coconut source)
    def __eq__(self, other):  #106 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #106 (line in Coconut source)
    def __hash__(self):  #106 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #106 (line in Coconut source)
    if not TYPE_CHECKING:  #106 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #106 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #106 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #106 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #106 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #106 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #106 (line in Coconut source)

class BetweenTicks(_coconut_union_TimeLabelAlignment, _coconut.collections.namedtuple("BetweenTicks", ()), _coconut.union_variant):  #107 (line in Coconut source)
    __slots__ = ()  #107 (line in Coconut source)
    _coconut_is_data = True  #107 (line in Coconut source)
    __match_args__ = ()  #107 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #107 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #107 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #107 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #107 (line in Coconut source)
    def __eq__(self, other):  #107 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #107 (line in Coconut source)
    def __hash__(self):  #107 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #107 (line in Coconut source)
    if not TYPE_CHECKING:  #107 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #107 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #107 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #107 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #107 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #107 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #107 (line in Coconut source)



if TYPE_CHECKING:  #102 (line in Coconut source)
    TimeLabelAlignment: _coconut.typing.TypeAlias = UnderTicks | BetweenTicks  #102 (line in Coconut source)
else:  #102 (line in Coconut source)
    _coconut_union_TimeLabelAlignment.__union_variants__ = (UnderTicks, BetweenTicks)  #102 (line in Coconut source)
    _coconut_union_TimeLabelAlignment.__union__ = _coconut_union_TimeLabelAlignment  #102 (line in Coconut source)
    TimeLabelAlignment = _coconut_union_TimeLabelAlignment  #102 (line in Coconut source)

def _sequence(start: _coconut.typing.Callable[[UTCTime], UTCTime], move: _coconut.typing.Callable[[int, UTCTime], UTCTime]) -> TimeSeq:  #110 (line in Coconut source)
    """
    The times before one (the latest first), and those from it on, given the
    one that's at it or before it and how to go to others.
    """  #114 (line in Coconut source)

    def times(t: UTCTime) -> (_coconut.typing.Tuple[_coconut.typing.Iterable[UTCTime], _coconut.typing.Iterable[UTCTime]]):  #116 (line in Coconut source)
        first = start(t)  #117 (line in Coconut source)
        before = first if first < t else move(-1, first)  #118 (line in Coconut source)
        return (iterate(_coconut_partial(move, -1), before), iterate(_coconut_partial(move, 1), move(1, before)))  #119 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(times, None, lambda: {"UTCTime": lambda: UTCTime, "_coconut": lambda: _coconut})  #116 (line in Coconut source)


    return times  #121 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sequence)  #110 (line in Coconut source)


@_coconut_tco  #124 (line in Coconut source)
def secondSeq(seconds_: float) -> TimeSeq:  #124 (line in Coconut source)
    """
    secondSeq :: NominalDiffTime -> TimeSeq
    -- every so many seconds, since midnight
    """  #128 (line in Coconut source)
    step = round(seconds_ * 1000) * 10**9  #129 (line in Coconut source)

    @_coconut_tco  #131 (line in Coconut source)
    def move(n: int, t: UTCTime) -> UTCTime:  #131 (line in Coconut source)
        day, pico = divmod(t.utctDayTime.picoseconds + n * step, _DAY)  #132 (line in Coconut source)
        return _coconut_tail_call_of(UTCTime)(  #133 (line in Coconut source)
            ModifiedJulianDay(t.utctDay.toModifiedJulianDay + day),  #134 (line in Coconut source)
            picosecondsToDiffTime(pico))  #135 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(move, None, lambda: {"int": lambda: int, "UTCTime": lambda: UTCTime})  #131 (line in Coconut source)


    return _coconut_tail_call_of(_sequence)(  #138 (line in Coconut source)
        lambda t: UTCTime(  #139 (line in Coconut source)
            t.utctDay, picosecondsToDiffTime(t.utctDayTime.picoseconds // step * step)),  #140 (line in Coconut source)
        move)  #142 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(secondSeq)  #124 (line in Coconut source)


@_coconut_tco  #146 (line in Coconut source)
def _midnight(day: Day) -> UTCTime:  #146 (line in Coconut source)
    return _coconut_tail_call_of(UTCTime)(day, picosecondsToDiffTime(0))  #146 (line in Coconut source)


#: seconds :: TimeSeq
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_midnight)  #146 (line in Coconut source)


seconds: TimeSeq = secondSeq(1)  #150 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #150 (line in Coconut source)
#: minutes :: TimeSeq
minutes: TimeSeq = secondSeq(60)  #152 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #152 (line in Coconut source)
#: hours :: TimeSeq
hours: TimeSeq = secondSeq(3600)  #154 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #154 (line in Coconut source)
#: days :: TimeSeq
days: TimeSeq = secondSeq(86400)  #156 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #156 (line in Coconut source)


@_coconut_tco  #159 (line in Coconut source)
def _first_of_month(t: UTCTime) -> UTCTime:  #159 (line in Coconut source)
    year, month, _ = toGregorian(t.utctDay)  #160 (line in Coconut source)
    return _coconut_tail_call_of(_midnight)(fromGregorian(year, month, 1))  #161 (line in Coconut source)


#: months :: TimeSeq
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_first_of_month)  #159 (line in Coconut source)


months: TimeSeq = _sequence(  #165 (line in Coconut source)
    _first_of_month, lambda n, t: _midnight(addGregorianMonthsClip(n, t.utctDay)))  #166 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #165 (line in Coconut source)

#: years :: TimeSeq
years: TimeSeq = _sequence(  #170 (line in Coconut source)
    lambda t: _midnight(fromGregorian(toGregorian(t.utctDay)[0], 1, 1)),  #171 (line in Coconut source)
    lambda n, t: _midnight(addGregorianMonthsClip(12 * n, t.utctDay)))  #172 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #170 (line in Coconut source)

#: noTime :: TimeSeq
noTime: TimeSeq = const(((), ()))  #176 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #176 (line in Coconut source)


def _covering(times: TimeSeq, lo: UTCTime, hi: UTCTime) -> _coconut.typing.Sequence[UTCTime]:  #179 (line in Coconut source)
    """
    coverTS :: TimeSeq -> UTCTime -> UTCTime -> [UTCTime]
    -- the times between two, and also one before and one after unless those
    --  are times of the sequence
    """  #184 (line in Coconut source)
    before, after = times(lo)  #185 (line in Coconut source)
    inside = list(takewhile((_coconut_complex_partial(_coconut.operator.le, {1: hi}, 2, ())), after))  #186 (line in Coconut source)
    return [  #187 (line in Coconut source)
        *(_coconut_iter_getitem(before, _coconut.slice(None, 1)) if not inside or inside[0] != lo else ()),  #188 (line in Coconut source)
        *inside,  #189 (line in Coconut source)
        *(t for t in _coconut_iter_getitem(times(hi)[1], _coconut.slice(None, 1)) if t != hi)]  #190 (line in Coconut source)


# Axes:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_covering)  #179 (line in Coconut source)


def _with_length(sequence: TimeSeq, times: _coconut.typing.Sequence[UTCTime]) -> _coconut.typing.Sequence[UTCTime]:  #197 (line in Coconut source)
    """With another time, if there's only one."""  #198 (line in Coconut source)
    return times if len(times) > 1 else [*times, *_coconut_iter_getitem(sequence(times[0])[1], _coconut.slice(1, 2))]  #199 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_length)  #197 (line in Coconut source)


@_coconut_tco  #202 (line in Coconut source)
def timeValueAxis(  #202 (line in Coconut source)
    ticks: TimeSeq,  #203 (line in Coconut source)
    labels: TimeSeq,  #204 (line in Coconut source)
    show_label: TimeLabelFn,  #205 (line in Coconut source)
    align: TimeLabelAlignment,  #206 (line in Coconut source)
    contexts: TimeSeq,  #207 (line in Coconut source)
    show_context: TimeLabelFn,  #208 (line in Coconut source)
    context_align: TimeLabelAlignment,  #209 (line in Coconut source)
    xs: _coconut.typing.Sequence[T.Any]  #210 (line in Coconut source)
    ) -> AxisData[T.Any]:  #211 (line in Coconut source)
    """
    timeValueAxis :: TimeValue t => TimeSeq -> TimeSeq -> TimeLabelFn -> TimeLabelAlignment -> TimeSeq -> TimeLabelFn -> TimeLabelAlignment -> AxisFn t
    -- when to have small ticks; when to have big ones, with labels; and when
    --  the labels in the second row change
    """  #216 (line in Coconut source)
    times = [utctimeFromTV(x) for x in xs] or [_midnight(ModifiedJulianDay(0)),]  #217 (line in Coconut source)
    like = xs[0] if xs else times[0]  #218 (line in Coconut source)
    small = _with_length(ticks, _covering(ticks, min(times), max(times)))  #219 (line in Coconut source)
    first, last = small[0], small[-1]  #220 (line in Coconut source)
    big = [t for t in _covering(labels, first, last) if first <= t <= last]  #221 (line in Coconut source)
    convert = _coconut_partial(tvFromUTCTime, like)  #222 (line in Coconut source)

    def row(  #224 (line in Coconut source)
        show: TimeLabelFn,  #225 (line in Coconut source)
        sequence: TimeSeq,  #226 (line in Coconut source)
        alignment: TimeLabelAlignment) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[UTCTime, str])]:  #227 (line in Coconut source)
        starts = _covering(sequence, first, last)  #229 (line in Coconut source)
        return [  #230 (line in Coconut source)
            (at, show(start)) for start, end in zip(starts, starts[1:])  #231 (line in Coconut source)
            for at in [  #232 (line in Coconut source)
                _aligned(alignment, max(start, first), min(end, last)),  #233 (line in Coconut source)
            ] if first <= at <= last]  #234 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(row, None,  #224 (line in Coconut source)
        lambda: {"TimeLabelFn": lambda: TimeLabelFn,  #225 (line in Coconut source)
        "TimeSeq": lambda: TimeSeq,  #226 (line in Coconut source)
        "TimeLabelAlignment": lambda: TimeLabelAlignment,  #227 (line in Coconut source)
        "_coconut": lambda: _coconut, "UTCTime": lambda: UTCTime, "str": lambda: str})  #228 (line in Coconut source)


    ends = (first, last)  #237 (line in Coconut source)
    return _coconut_tail_call_of(AxisData)(  #238 (line in Coconut source)
        # (dates are at the start of the day, and labels can be in the middle of it)
        viewport=lambda range_, t: linMap(doubleFromTimeValue, ends, range_, t),  #240 (line in Coconut source)
        tropweiv=_coconut_partial(invLinMap, _coconut_partial(timeValueFromDouble, like), doubleFromTimeValue, ends),  #241 (line in Coconut source)
        ticks=[(convert(t), 2.0) for t in small] + [(convert(t), 5.0) for t in big],  #242 (line in Coconut source)
        labels=[  #243 (line in Coconut source)
            row(show_label, labels, align), row(show_context, contexts, context_align)],  #244 (line in Coconut source)
        grid=[convert(t) for t in big])  #246 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(timeValueAxis)  #202 (line in Coconut source)


if TYPE_CHECKING:  #250 (line in Coconut source)
    @_coconut_tco  #250 (line in Coconut source)
    def _aligned(align: TimeLabelAlignment, start: UTCTime, end: UTCTime) -> UTCTime:  #250 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #250 (line in Coconut source)
            if _coconut.isinstance(align, UnderTicks) or _coconut.isinstance(align, BetweenTicks):  #250 (line in Coconut source)
                pass  #250 (line in Coconut source)
            else:  #250 (line in Coconut source)
                _coconut.match_must_be_total(align)  #250 (line in Coconut source)
        if _coconut.isinstance(align, UnderTicks):  #252 (line in Coconut source)
            return start  #252 (line in Coconut source)
        if _coconut.isinstance(align, BetweenTicks):  #253 (line in Coconut source)
            return timeValueFromDouble(  #253 (line in Coconut source)
                start, (doubleFromTimeValue(start) + doubleFromTimeValue(end)) / 2)  #254 (line in Coconut source)


        raise _coconut.NotImplementedError  #250 (line in Coconut source)
else:  #250 (line in Coconut source)
    @_coconut_tco  #250 (line in Coconut source)
    @_coconut_match_params('1 align, start, end', {"align": 'TimeLabelAlignment', "start": 'UTCTime', "end": 'UTCTime', "return": 'UTCTime'})  #250 (line in Coconut source)
    def _aligned(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #250 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #250 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #250 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #250 (line in Coconut source)
        if not _coconut_match_check_2:  #252 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("start" not in _coconut_match_kwargs):  #252 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[0]  #252 (line in Coconut source)
                _coconut_match_set_name_start = _coconut_match_args[1]  #252 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_15, UnderTicks):  #252 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_temp_15 if _coconut_type(_coconut_match_temp_15) is UnderTicks and _coconut.len(_coconut_match_temp_15) == 0 else _coconut_match_data_fields(_coconut_match_temp_15, UnderTicks, 'UnderTicks', 0)  #252 (line in Coconut source)
                    if _coconut_match_temp_16 is not None:  #252 (line in Coconut source)
                        if not _coconut_match_kwargs:  #252 (line in Coconut source)
                            _coconut_match_check_2 = True  #252 (line in Coconut source)
            if _coconut_match_check_2:  #252 (line in Coconut source)
                start = _coconut_match_set_name_start  #252 (line in Coconut source)

                return start  #252 (line in Coconut source)

        if not _coconut_match_check_2:  #253 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("start" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("end" in _coconut_match_kwargs)):  #253 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[0]  #253 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("start")  #253 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("end")  #253 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_17, BetweenTicks):  #253 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_temp_17 if _coconut_type(_coconut_match_temp_17) is BetweenTicks and _coconut.len(_coconut_match_temp_17) == 0 else _coconut_match_data_fields(_coconut_match_temp_17, BetweenTicks, 'BetweenTicks', 0)  #253 (line in Coconut source)
                    _coconut_match_set_name_start = _coconut_match_temp_18  #253 (line in Coconut source)
                    _coconut_match_set_name_end = _coconut_match_temp_19  #253 (line in Coconut source)
                    if _coconut_match_temp_20 is not None:  #253 (line in Coconut source)
                        if not _coconut_match_kwargs:  #253 (line in Coconut source)
                            _coconut_match_check_2 = True  #253 (line in Coconut source)
            if _coconut_match_check_2:  #253 (line in Coconut source)
                start = _coconut_match_set_name_start  #253 (line in Coconut source)
                end = _coconut_match_set_name_end  #253 (line in Coconut source)

                return _coconut_tail_call_of(timeValueFromDouble)(  #253 (line in Coconut source)
                    start, (doubleFromTimeValue(start) + doubleFromTimeValue(end)) / 2)  #254 (line in Coconut source)



        if _coconut_match_check_2 is False:  #250 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _aligned', _coconut_match_args, _coconut_match_kwargs)  #250 (line in Coconut source)




_under = UnderTicks()  #258 (line in Coconut source)
_between = BetweenTicks()  #259 (line in Coconut source)
_none = (noTime, "", _between)  #260 (line in Coconut source)
_seconds = (seconds, "%M:%S", _between)  #261 (line in Coconut source)
_minutes = (minutes, "%d-%b-%y %H:%M", _between)  #262 (line in Coconut source)
_hours = (hours, "%d-%b-%y %H:00", _between)  #263 (line in Coconut source)
_days = (days, "%d-%b-%y", _between)  #264 (line in Coconut source)
_months = (months, "%b-%y", _between)  #265 (line in Coconut source)
_years = (years, "%Y", _between)  #266 (line in Coconut source)

if TYPE_CHECKING:  #268 (line in Coconut source)
    _Row = _coconut.TypeAliasType("_Row", '(_coconut.typing.Tuple[TimeSeq, str, TimeLabelAlignment])')  # type: _coconut.typing.TypeAlias  #268 (line in Coconut source)
else:  #268 (line in Coconut source)
    _Row = _coconut_type_alias('_Row', '(_coconut.typing.Tuple[TimeSeq, str, TimeLabelAlignment])', _coconut.globals())  #268 (line in Coconut source)


# For up to how many seconds, the ticks, the labels, and the second row's labels
_scales: _coconut.typing.Sequence[(_coconut.typing.Tuple[float, TimeSeq, _Row, _Row])] = [  #271 (line in Coconut source)
    (0.01, secondSeq(0.001), (secondSeq(0.001), "%S%Q", _under), _none),  #272 (line in Coconut source)
    (0.1, secondSeq(0.01), (secondSeq(0.01), "%S%Q", _under), _none),  #273 (line in Coconut source)
    (1, secondSeq(0.01), (secondSeq(0.1), "%S%Q", _under), _seconds),  #274 (line in Coconut source)
    (5, secondSeq(0.1), (seconds, "%M:%S%Q", _under), _seconds),  #275 (line in Coconut source)
    (32, seconds, (seconds, "%Ss", _under), _minutes),  #276 (line in Coconut source)
    (120, seconds, (secondSeq(5), "%Ss", _under), _minutes),  #277 (line in Coconut source)
    (7 * 60, secondSeq(5), (minutes, "%Mm", _under), _hours),  #278 (line in Coconut source)
    (32 * 60, minutes, (minutes, "%Mm", _under), _hours),  #279 (line in Coconut source)
    (90 * 60, minutes, (secondSeq(300), "%Mm", _under), _hours),  #280 (line in Coconut source)
    (4 * 3600, secondSeq(300), (hours, "%H:%M", _under), _days),  #281 (line in Coconut source)
    (32 * 3600, hours, (hours, "%H:%M", _under), _days),  #282 (line in Coconut source)
    (4 * 86400, hours, _days, _none),  #283 (line in Coconut source)
    (12 * 86400, days, (days, "%d-%b", _between), _years),  #284 (line in Coconut source)
    (45 * 86400, days, (days, "%d", _between), _months),  #285 (line in Coconut source)
    (95 * 86400, days, _months, _none),  #286 (line in Coconut source)
    (450 * 86400, months, _months, _none),  #287 (line in Coconut source)
    (735 * 86400, months, (months, "%b", _between), _years),  #288 (line in Coconut source)
    (1800 * 86400, months, _years, _none)]  #289 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #271 (line in Coconut source)


@_coconut_tco  #293 (line in Coconut source)
def autoTimeValueAxis(xs: _coconut.typing.Sequence[T.Any]) -> AxisData[T.Any]:  #293 (line in Coconut source)
    """
    autoTimeValueAxis :: TimeValue t => AxisFn t
    -- from thousandths of seconds to years, whichever fits
    """  #297 (line in Coconut source)
    times = [utctimeFromTV(x) for x in xs]  #298 (line in Coconut source)
    length = (  #299 (line in Coconut source)
        nominalDiffTimeToSeconds(diffUTCTime(max(times), min(times)))  #300 (line in Coconut source)
        if len(set(times)) > 1  #301 (line in Coconut source)
        else 86400)  #302 (line in Coconut source)
    if TYPE_CHECKING:  #304 (line in Coconut source)
        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(length < most) for [most, _coconut_wildcard, _coconut_wildcard, _coconut_wildcard] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #305 (line in Coconut source)
    else:  #304 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #304 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #304 (line in Coconut source)
            if TYPE_CHECKING:  #304 (line in Coconut source)
                _coconut_match_set_name_most = _coconut.unmatched  #304 (line in Coconut source)
                most = _coconut.unmatched  #305 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #305 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #304 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #304 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((most, _, _, _))', _coconut_match_args, _coconut_match_kwargs)  #304 (line in Coconut source)
            _coconut_match_temp_21 = _coconut_match_args[0]  #304 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_21, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_21, _coconut.list) or _coconut.isinstance(_coconut_match_temp_21, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_21, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_21) == 4)):  #304 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((most, _, _, _))', _coconut_match_args, _coconut_match_kwargs)  #304 (line in Coconut source)
            _coconut_match_set_name_most = _coconut_match_temp_21[0]  #304 (line in Coconut source)
            if _coconut_match_kwargs:  #304 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((most, _, _, _))', _coconut_match_args, _coconut_match_kwargs)  #304 (line in Coconut source)
            most = _coconut_match_set_name_most  #304 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_21, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_21, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_21, _coconut.str_like_types)):  #304 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((most, _, _, _))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #304 (line in Coconut source)
            return length < most  #305 (line in Coconut source)

    _, ticks, (labels, shown, align), (contexts, shown_context, context_align) = next(  #304 (line in Coconut source)
        filter((((lambda _coconut_lambda_arg_0: ([(length < most) for [most, _coconut_wildcard, _coconut_wildcard, _coconut_wildcard] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)), _scales),  #305 (line in Coconut source)
        (0, years, _years, _none))  #306 (line in Coconut source)
    def _coconut_lambda_1(style: str):  #308 (line in Coconut source)
        return _coconut_partial(formatTime, defaultTimeLocale, style)  #308 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_1, None, lambda: {"str": lambda: str})  #308 (line in Coconut source)



    show = _coconut_lambda_1  #308 (line in Coconut source)
    return _coconut_tail_call_of(timeValueAxis)(  #309 (line in Coconut source)
        ticks,  #310 (line in Coconut source)
        labels,  #311 (line in Coconut source)
        show(shown),  #312 (line in Coconut source)
        align,  #313 (line in Coconut source)
        contexts,  #314 (line in Coconut source)
        show(shown_context),  #315 (line in Coconut source)
        context_align,  #316 (line in Coconut source)
        xs)  #317 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(autoTimeValueAxis)  #293 (line in Coconut source)


__all__ = [  #321 (line in Coconut source)
    "utctimeFromTV",  #322 (line in Coconut source)
    "tvFromUTCTime",  #323 (line in Coconut source)
    "doubleFromTimeValue",  #324 (line in Coconut source)
    "timeValueFromDouble",  #325 (line in Coconut source)
    "TimeSeq",  #326 (line in Coconut source)
    "TimeLabelFn",  #327 (line in Coconut source)
    "TimeLabelAlignment",  #328 (line in Coconut source)
    "UnderTicks",  #329 (line in Coconut source)
    "BetweenTicks",  #330 (line in Coconut source)
    "secondSeq",  #331 (line in Coconut source)
    "seconds",  #332 (line in Coconut source)
    "minutes",  #333 (line in Coconut source)
    "hours",  #334 (line in Coconut source)
    "days",  #335 (line in Coconut source)
    "months",  #336 (line in Coconut source)
    "years",  #337 (line in Coconut source)
    "noTime",  #338 (line in Coconut source)
    "timeValueAxis",  #339 (line in Coconut source)
    "autoTimeValueAxis"]  #340 (line in Coconut source)
