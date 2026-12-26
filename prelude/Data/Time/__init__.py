#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xc54b0a8e

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../prelude-source/Data/Time/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Time: dates, times, and time zones (the time package): re-exports
Data.Time.Calendar, Data.Time.Clock, Data.Time.LocalTime, and
Data.Time.Format.

    from prelude.Data.Time import getZonedTime, formatTime, defaultTimeLocale
    formatTime(defaultTimeLocale, "%Y-%m-%d %H:%M", getZonedTime |> unIO)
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



from prelude.Data.Time.Calendar import Day  # NOQA (re-exported)  #10 (line in Coconut source)
from prelude.Data.Time.Calendar import ModifiedJulianDay  # NOQA (re-exported)  #10 (line in Coconut source)
from prelude.Data.Time.Calendar import toModifiedJulianDay  # NOQA (re-exported)  #10 (line in Coconut source)
from prelude.Data.Time.Calendar import isLeapYear  # NOQA (re-exported)  #10 (line in Coconut source)
from prelude.Data.Time.Calendar import toOrdinalDate  # NOQA (re-exported)  #10 (line in Coconut source)
from prelude.Data.Time.Calendar import fromOrdinalDate  # NOQA (re-exported)  #10 (line in Coconut source)
from prelude.Data.Time.Calendar import fromOrdinalDateValid  # NOQA (re-exported)  #10 (line in Coconut source)
from prelude.Data.Time.Calendar import gregorianMonthLength  # NOQA (re-exported)  #10 (line in Coconut source)
from prelude.Data.Time.Calendar import fromGregorian  # NOQA (re-exported)  #10 (line in Coconut source)
from prelude.Data.Time.Calendar import fromGregorianValid  # NOQA (re-exported)  #10 (line in Coconut source)
from prelude.Data.Time.Calendar import toGregorian  # NOQA (re-exported)  #10 (line in Coconut source)
from prelude.Data.Time.Calendar import showGregorian  # NOQA (re-exported)  #10 (line in Coconut source)
from prelude.Data.Time.Calendar import addDays  # NOQA (re-exported)  #10 (line in Coconut source)
from prelude.Data.Time.Calendar import diffDays  # NOQA (re-exported)  #10 (line in Coconut source)
from prelude.Data.Time.Calendar import addGregorianMonthsClip  # NOQA (re-exported)  #10 (line in Coconut source)
from prelude.Data.Time.Calendar import addGregorianMonthsRollOver  # NOQA (re-exported)  #10 (line in Coconut source)
from prelude.Data.Time.Calendar import addGregorianYearsClip  # NOQA (re-exported)  #10 (line in Coconut source)
from prelude.Data.Time.Calendar import addGregorianYearsRollOver  # NOQA (re-exported)  #10 (line in Coconut source)
from prelude.Data.Time.Calendar import toWeekDate  # NOQA (re-exported)  #10 (line in Coconut source)
from prelude.Data.Time.Calendar import fromWeekDate  # NOQA (re-exported)  #10 (line in Coconut source)
from prelude.Data.Time.Calendar import sundayStartWeek  # NOQA (re-exported)  #10 (line in Coconut source)
from prelude.Data.Time.Calendar import mondayStartWeek  # NOQA (re-exported)  #10 (line in Coconut source)
from prelude.Data.Time.Calendar import DayOfWeek  # NOQA (re-exported)  #10 (line in Coconut source)
from prelude.Data.Time.Calendar import Monday  # NOQA (re-exported)  #10 (line in Coconut source)
from prelude.Data.Time.Calendar import Tuesday  # NOQA (re-exported)  #10 (line in Coconut source)
from prelude.Data.Time.Calendar import Wednesday  # NOQA (re-exported)  #10 (line in Coconut source)
from prelude.Data.Time.Calendar import Thursday  # NOQA (re-exported)  #10 (line in Coconut source)
from prelude.Data.Time.Calendar import Friday  # NOQA (re-exported)  #10 (line in Coconut source)
from prelude.Data.Time.Calendar import Saturday  # NOQA (re-exported)  #10 (line in Coconut source)
from prelude.Data.Time.Calendar import Sunday  # NOQA (re-exported)  #10 (line in Coconut source)
from prelude.Data.Time.Calendar import dayOfWeek  # NOQA (re-exported)  #10 (line in Coconut source)
from prelude.Data.Time.Calendar import dayOfWeekDiff  # NOQA (re-exported)  #10 (line in Coconut source)
from prelude.Data.Time.Calendar import firstDayOfWeekOnAfter  # NOQA (re-exported)  #10 (line in Coconut source)
from prelude.Data.Time.Calendar import Year  # NOQA (re-exported)  #10 (line in Coconut source)
from prelude.Data.Time.Calendar import MonthOfYear  # NOQA (re-exported)  #10 (line in Coconut source)
from prelude.Data.Time.Calendar import DayOfMonth  # NOQA (re-exported)  #10 (line in Coconut source)
from prelude.Data.Time.Calendar import YearMonthDay  # NOQA (re-exported)  #10 (line in Coconut source)
from prelude.Data.Time.Calendar import CalendarDiffDays  # NOQA (re-exported)  #10 (line in Coconut source)
from prelude.Data.Time.Calendar import calendarDay  # NOQA (re-exported)  #10 (line in Coconut source)
from prelude.Data.Time.Calendar import calendarWeek  # NOQA (re-exported)  #10 (line in Coconut source)
from prelude.Data.Time.Calendar import calendarMonth  # NOQA (re-exported)  #10 (line in Coconut source)
from prelude.Data.Time.Calendar import calendarYear  # NOQA (re-exported)  #10 (line in Coconut source)
from prelude.Data.Time.Calendar import scaleCalendarDiffDays  # NOQA (re-exported)  #10 (line in Coconut source)
from prelude.Data.Time.Calendar import addGregorianDurationClip  # NOQA (re-exported)  #10 (line in Coconut source)
from prelude.Data.Time.Calendar import addGregorianDurationRollOver  # NOQA (re-exported)  #10 (line in Coconut source)
from prelude.Data.Time.Calendar import diffGregorianDurationClip  # NOQA (re-exported)  #10 (line in Coconut source)
from prelude.Data.Time.Calendar import diffGregorianDurationRollOver  # NOQA (re-exported)  #10 (line in Coconut source)
from prelude.Data.Time.Calendar import weekFirstDay  # NOQA (re-exported)  #10 (line in Coconut source)
from prelude.Data.Time.Calendar import weekLastDay  # NOQA (re-exported)  #10 (line in Coconut source)
from prelude.Data.Time.Calendar import weekAllDays  # NOQA (re-exported)  #10 (line in Coconut source)
from prelude.Data.Time.Calendar import DayPeriod  # NOQA (re-exported)  #10 (line in Coconut source)
from prelude.Data.Time.Calendar import periodFirstDay  # NOQA (re-exported)  #10 (line in Coconut source)
from prelude.Data.Time.Calendar import periodLastDay  # NOQA (re-exported)  #10 (line in Coconut source)
from prelude.Data.Time.Calendar import dayPeriod  # NOQA (re-exported)  #10 (line in Coconut source)
from prelude.Data.Time.Calendar import periodAllDays  # NOQA (re-exported)  #10 (line in Coconut source)
from prelude.Data.Time.Calendar import periodLength  # NOQA (re-exported)  #10 (line in Coconut source)
from prelude.Data.Time.Calendar import periodIn  # NOQA (re-exported)  #10 (line in Coconut source)
from prelude.Data.Time.Calendar import periodFromDay  # NOQA (re-exported)  #10 (line in Coconut source)
from prelude.Data.Time.Calendar import periodToDay  # NOQA (re-exported)  #10 (line in Coconut source)
from prelude.Data.Time.Calendar import periodToDayClip  # NOQA (re-exported)  #10 (line in Coconut source)
from prelude.Data.Time.Calendar import periodToDayValid  # NOQA (re-exported)  #10 (line in Coconut source)
from prelude.Data.Time.Clock import DiffTime  # NOQA (re-exported)  #73 (line in Coconut source)
from prelude.Data.Time.Clock import NominalDiffTime  # NOQA (re-exported)  #73 (line in Coconut source)
from prelude.Data.Time.Clock import secondsToDiffTime  # NOQA (re-exported)  #73 (line in Coconut source)
from prelude.Data.Time.Clock import picosecondsToDiffTime  # NOQA (re-exported)  #73 (line in Coconut source)
from prelude.Data.Time.Clock import diffTimeToPicoseconds  # NOQA (re-exported)  #73 (line in Coconut source)
from prelude.Data.Time.Clock import secondsToNominalDiffTime  # NOQA (re-exported)  #73 (line in Coconut source)
from prelude.Data.Time.Clock import nominalDiffTimeToSeconds  # NOQA (re-exported)  #73 (line in Coconut source)
from prelude.Data.Time.Clock import nominalDay  # NOQA (re-exported)  #73 (line in Coconut source)
from prelude.Data.Time.Clock import UTCTime  # NOQA (re-exported)  #73 (line in Coconut source)
from prelude.Data.Time.Clock import POSIXTime  # NOQA (re-exported)  #73 (line in Coconut source)
from prelude.Data.Time.Clock import posixDayLength  # NOQA (re-exported)  #73 (line in Coconut source)
from prelude.Data.Time.Clock import posixSecondsToUTCTime  # NOQA (re-exported)  #73 (line in Coconut source)
from prelude.Data.Time.Clock import utcTimeToPOSIXSeconds  # NOQA (re-exported)  #73 (line in Coconut source)
from prelude.Data.Time.Clock import getPOSIXTime  # NOQA (re-exported)  #73 (line in Coconut source)
from prelude.Data.Time.Clock import getCurrentTime  # NOQA (re-exported)  #73 (line in Coconut source)
from prelude.Data.Time.Clock import getTime_resolution  # NOQA (re-exported)  #73 (line in Coconut source)
from prelude.Data.Time.Clock import UniversalTime  # NOQA (re-exported)  #73 (line in Coconut source)
from prelude.Data.Time.Clock import addUTCTime  # NOQA (re-exported)  #73 (line in Coconut source)
from prelude.Data.Time.Clock import diffUTCTime  # NOQA (re-exported)  #73 (line in Coconut source)
from prelude.Data.Time.LocalTime import TimeOfDay  # NOQA (re-exported)  #94 (line in Coconut source)
from prelude.Data.Time.LocalTime import midnight  # NOQA (re-exported)  #94 (line in Coconut source)
from prelude.Data.Time.LocalTime import midday  # NOQA (re-exported)  #94 (line in Coconut source)
from prelude.Data.Time.LocalTime import makeTimeOfDayValid  # NOQA (re-exported)  #94 (line in Coconut source)
from prelude.Data.Time.LocalTime import pastMidnight  # NOQA (re-exported)  #94 (line in Coconut source)
from prelude.Data.Time.LocalTime import sinceMidnight  # NOQA (re-exported)  #94 (line in Coconut source)
from prelude.Data.Time.LocalTime import timeToDaysAndTimeOfDay  # NOQA (re-exported)  #94 (line in Coconut source)
from prelude.Data.Time.LocalTime import daysAndTimeOfDayToTime  # NOQA (re-exported)  #94 (line in Coconut source)
from prelude.Data.Time.LocalTime import utcToLocalTimeOfDay  # NOQA (re-exported)  #94 (line in Coconut source)
from prelude.Data.Time.LocalTime import localToUTCTimeOfDay  # NOQA (re-exported)  #94 (line in Coconut source)
from prelude.Data.Time.LocalTime import diffTimeOfDay  # NOQA (re-exported)  #94 (line in Coconut source)
from prelude.Data.Time.LocalTime import ut1ToLocalTime  # NOQA (re-exported)  #94 (line in Coconut source)
from prelude.Data.Time.LocalTime import localTimeToUT1  # NOQA (re-exported)  #94 (line in Coconut source)
from prelude.Data.Time.LocalTime import CalendarDiffTime  # NOQA (re-exported)  #94 (line in Coconut source)
from prelude.Data.Time.LocalTime import calendarTimeDays  # NOQA (re-exported)  #94 (line in Coconut source)
from prelude.Data.Time.LocalTime import calendarTimeTime  # NOQA (re-exported)  #94 (line in Coconut source)
from prelude.Data.Time.LocalTime import scaleCalendarDiffTime  # NOQA (re-exported)  #94 (line in Coconut source)
from prelude.Data.Time.LocalTime import addUTCDurationClip  # NOQA (re-exported)  #94 (line in Coconut source)
from prelude.Data.Time.LocalTime import addUTCDurationRollOver  # NOQA (re-exported)  #94 (line in Coconut source)
from prelude.Data.Time.LocalTime import diffUTCDurationClip  # NOQA (re-exported)  #94 (line in Coconut source)
from prelude.Data.Time.LocalTime import diffUTCDurationRollOver  # NOQA (re-exported)  #94 (line in Coconut source)
from prelude.Data.Time.LocalTime import addLocalDurationClip  # NOQA (re-exported)  #94 (line in Coconut source)
from prelude.Data.Time.LocalTime import addLocalDurationRollOver  # NOQA (re-exported)  #94 (line in Coconut source)
from prelude.Data.Time.LocalTime import diffLocalDurationClip  # NOQA (re-exported)  #94 (line in Coconut source)
from prelude.Data.Time.LocalTime import diffLocalDurationRollOver  # NOQA (re-exported)  #94 (line in Coconut source)
from prelude.Data.Time.LocalTime import timeToTimeOfDay  # NOQA (re-exported)  #94 (line in Coconut source)
from prelude.Data.Time.LocalTime import timeOfDayToTime  # NOQA (re-exported)  #94 (line in Coconut source)
from prelude.Data.Time.LocalTime import dayFractionToTimeOfDay  # NOQA (re-exported)  #94 (line in Coconut source)
from prelude.Data.Time.LocalTime import timeOfDayToDayFraction  # NOQA (re-exported)  #94 (line in Coconut source)
from prelude.Data.Time.LocalTime import TimeZone  # NOQA (re-exported)  #94 (line in Coconut source)
from prelude.Data.Time.LocalTime import utc  # NOQA (re-exported)  #94 (line in Coconut source)
from prelude.Data.Time.LocalTime import minutesToTimeZone  # NOQA (re-exported)  #94 (line in Coconut source)
from prelude.Data.Time.LocalTime import hoursToTimeZone  # NOQA (re-exported)  #94 (line in Coconut source)
from prelude.Data.Time.LocalTime import timeZoneOffsetString  # NOQA (re-exported)  #94 (line in Coconut source)
from prelude.Data.Time.LocalTime import timeZoneOffsetString_  # NOQA (re-exported)  #94 (line in Coconut source)
from prelude.Data.Time.LocalTime import getTimeZone  # NOQA (re-exported)  #94 (line in Coconut source)
from prelude.Data.Time.LocalTime import getCurrentTimeZone  # NOQA (re-exported)  #94 (line in Coconut source)
from prelude.Data.Time.LocalTime import LocalTime  # NOQA (re-exported)  #94 (line in Coconut source)
from prelude.Data.Time.LocalTime import utcToLocalTime  # NOQA (re-exported)  #94 (line in Coconut source)
from prelude.Data.Time.LocalTime import localTimeToUTC  # NOQA (re-exported)  #94 (line in Coconut source)
from prelude.Data.Time.LocalTime import addLocalTime  # NOQA (re-exported)  #94 (line in Coconut source)
from prelude.Data.Time.LocalTime import diffLocalTime  # NOQA (re-exported)  #94 (line in Coconut source)
from prelude.Data.Time.LocalTime import ZonedTime  # NOQA (re-exported)  #94 (line in Coconut source)
from prelude.Data.Time.LocalTime import utcToZonedTime  # NOQA (re-exported)  #94 (line in Coconut source)
from prelude.Data.Time.LocalTime import zonedTimeToUTC  # NOQA (re-exported)  #94 (line in Coconut source)
from prelude.Data.Time.LocalTime import utcToLocalZonedTime  # NOQA (re-exported)  #94 (line in Coconut source)
from prelude.Data.Time.LocalTime import getZonedTime  # NOQA (re-exported)  #94 (line in Coconut source)
from prelude.Data.Time.Format import TimeLocale  # NOQA (re-exported)  #143 (line in Coconut source)
from prelude.Data.Time.Format import defaultTimeLocale  # NOQA (re-exported)  #143 (line in Coconut source)
from prelude.Data.Time.Format import formatTime  # NOQA (re-exported)  #143 (line in Coconut source)
from prelude.Data.Time.Format import parseTimeM  # NOQA (re-exported)  #143 (line in Coconut source)
from prelude.Data.Time.Format import parseTimeOrError  # NOQA (re-exported)  #143 (line in Coconut source)
from prelude.Data.Time.Format import parseTimeMultipleM  # NOQA (re-exported)  #143 (line in Coconut source)
from prelude.Data.Time.Format import readSTime  # NOQA (re-exported)  #143 (line in Coconut source)
from prelude.Data.Time.Format import readPTime  # NOQA (re-exported)  #143 (line in Coconut source)
from prelude.Data.Time.Format import rfc822DateFormat  # NOQA (re-exported)  #143 (line in Coconut source)
from prelude.Data.Time.Format.ISO8601 import iso8601Show  # NOQA (re-exported)  #154 (line in Coconut source)
from prelude.Data.Time.Format.ISO8601 import iso8601ParseM  # NOQA (re-exported)  #154 (line in Coconut source)


__all__ = [  #157 (line in Coconut source)
    "Day",  #158 (line in Coconut source)
    "ModifiedJulianDay",  #159 (line in Coconut source)
    "toModifiedJulianDay",  #160 (line in Coconut source)
    "isLeapYear",  #161 (line in Coconut source)
    "toOrdinalDate",  #162 (line in Coconut source)
    "fromOrdinalDate",  #163 (line in Coconut source)
    "fromOrdinalDateValid",  #164 (line in Coconut source)
    "gregorianMonthLength",  #165 (line in Coconut source)
    "fromGregorian",  #166 (line in Coconut source)
    "fromGregorianValid",  #167 (line in Coconut source)
    "toGregorian",  #168 (line in Coconut source)
    "showGregorian",  #169 (line in Coconut source)
    "addDays",  #170 (line in Coconut source)
    "diffDays",  #171 (line in Coconut source)
    "addGregorianMonthsClip",  #172 (line in Coconut source)
    "addGregorianMonthsRollOver",  #173 (line in Coconut source)
    "addGregorianYearsClip",  #174 (line in Coconut source)
    "addGregorianYearsRollOver",  #175 (line in Coconut source)
    "toWeekDate",  #176 (line in Coconut source)
    "fromWeekDate",  #177 (line in Coconut source)
    "sundayStartWeek",  #178 (line in Coconut source)
    "mondayStartWeek",  #179 (line in Coconut source)
    "DayOfWeek",  #180 (line in Coconut source)
    "Monday",  #181 (line in Coconut source)
    "Tuesday",  #182 (line in Coconut source)
    "Wednesday",  #183 (line in Coconut source)
    "Thursday",  #184 (line in Coconut source)
    "Friday",  #185 (line in Coconut source)
    "Saturday",  #186 (line in Coconut source)
    "Sunday",  #187 (line in Coconut source)
    "dayOfWeek",  #188 (line in Coconut source)
    "dayOfWeekDiff",  #189 (line in Coconut source)
    "firstDayOfWeekOnAfter",  #190 (line in Coconut source)
    "DiffTime",  #191 (line in Coconut source)
    "NominalDiffTime",  #192 (line in Coconut source)
    "secondsToDiffTime",  #193 (line in Coconut source)
    "picosecondsToDiffTime",  #194 (line in Coconut source)
    "diffTimeToPicoseconds",  #195 (line in Coconut source)
    "secondsToNominalDiffTime",  #196 (line in Coconut source)
    "nominalDiffTimeToSeconds",  #197 (line in Coconut source)
    "nominalDay",  #198 (line in Coconut source)
    "UTCTime",  #199 (line in Coconut source)
    "POSIXTime",  #200 (line in Coconut source)
    "posixDayLength",  #201 (line in Coconut source)
    "posixSecondsToUTCTime",  #202 (line in Coconut source)
    "utcTimeToPOSIXSeconds",  #203 (line in Coconut source)
    "getPOSIXTime",  #204 (line in Coconut source)
    "getCurrentTime",  #205 (line in Coconut source)
    "addUTCTime",  #206 (line in Coconut source)
    "diffUTCTime",  #207 (line in Coconut source)
    "TimeOfDay",  #208 (line in Coconut source)
    "midnight",  #209 (line in Coconut source)
    "midday",  #210 (line in Coconut source)
    "makeTimeOfDayValid",  #211 (line in Coconut source)
    "timeToTimeOfDay",  #212 (line in Coconut source)
    "timeOfDayToTime",  #213 (line in Coconut source)
    "dayFractionToTimeOfDay",  #214 (line in Coconut source)
    "timeOfDayToDayFraction",  #215 (line in Coconut source)
    "TimeZone",  #216 (line in Coconut source)
    "utc",  #217 (line in Coconut source)
    "minutesToTimeZone",  #218 (line in Coconut source)
    "hoursToTimeZone",  #219 (line in Coconut source)
    "timeZoneOffsetString",  #220 (line in Coconut source)
    "timeZoneOffsetString_",  #221 (line in Coconut source)
    "getTimeZone",  #222 (line in Coconut source)
    "getCurrentTimeZone",  #223 (line in Coconut source)
    "LocalTime",  #224 (line in Coconut source)
    "utcToLocalTime",  #225 (line in Coconut source)
    "localTimeToUTC",  #226 (line in Coconut source)
    "addLocalTime",  #227 (line in Coconut source)
    "diffLocalTime",  #228 (line in Coconut source)
    "ZonedTime",  #229 (line in Coconut source)
    "utcToZonedTime",  #230 (line in Coconut source)
    "zonedTimeToUTC",  #231 (line in Coconut source)
    "utcToLocalZonedTime",  #232 (line in Coconut source)
    "getZonedTime",  #233 (line in Coconut source)
    "TimeLocale",  #234 (line in Coconut source)
    "defaultTimeLocale",  #235 (line in Coconut source)
    "formatTime",  #236 (line in Coconut source)
    "parseTimeM",  #237 (line in Coconut source)
    "parseTimeOrError",  #238 (line in Coconut source)
    "iso8601Show",  #239 (line in Coconut source)
    "iso8601ParseM",  #240 (line in Coconut source)
    "Year",  #241 (line in Coconut source)
    "MonthOfYear",  #242 (line in Coconut source)
    "DayOfMonth",  #243 (line in Coconut source)
    "YearMonthDay",  #244 (line in Coconut source)
    "CalendarDiffDays",  #245 (line in Coconut source)
    "calendarDay",  #246 (line in Coconut source)
    "calendarWeek",  #247 (line in Coconut source)
    "calendarMonth",  #248 (line in Coconut source)
    "calendarYear",  #249 (line in Coconut source)
    "scaleCalendarDiffDays",  #250 (line in Coconut source)
    "addGregorianDurationClip",  #251 (line in Coconut source)
    "addGregorianDurationRollOver",  #252 (line in Coconut source)
    "diffGregorianDurationClip",  #253 (line in Coconut source)
    "diffGregorianDurationRollOver",  #254 (line in Coconut source)
    "weekFirstDay",  #255 (line in Coconut source)
    "weekLastDay",  #256 (line in Coconut source)
    "weekAllDays",  #257 (line in Coconut source)
    "DayPeriod",  #258 (line in Coconut source)
    "periodFirstDay",  #259 (line in Coconut source)
    "periodLastDay",  #260 (line in Coconut source)
    "dayPeriod",  #261 (line in Coconut source)
    "periodAllDays",  #262 (line in Coconut source)
    "periodLength",  #263 (line in Coconut source)
    "periodIn",  #264 (line in Coconut source)
    "periodFromDay",  #265 (line in Coconut source)
    "periodToDay",  #266 (line in Coconut source)
    "periodToDayClip",  #267 (line in Coconut source)
    "periodToDayValid",  #268 (line in Coconut source)
    "pastMidnight",  #269 (line in Coconut source)
    "sinceMidnight",  #270 (line in Coconut source)
    "timeToDaysAndTimeOfDay",  #271 (line in Coconut source)
    "daysAndTimeOfDayToTime",  #272 (line in Coconut source)
    "utcToLocalTimeOfDay",  #273 (line in Coconut source)
    "localToUTCTimeOfDay",  #274 (line in Coconut source)
    "diffTimeOfDay",  #275 (line in Coconut source)
    "ut1ToLocalTime",  #276 (line in Coconut source)
    "localTimeToUT1",  #277 (line in Coconut source)
    "CalendarDiffTime",  #278 (line in Coconut source)
    "calendarTimeDays",  #279 (line in Coconut source)
    "calendarTimeTime",  #280 (line in Coconut source)
    "scaleCalendarDiffTime",  #281 (line in Coconut source)
    "addUTCDurationClip",  #282 (line in Coconut source)
    "addUTCDurationRollOver",  #283 (line in Coconut source)
    "diffUTCDurationClip",  #284 (line in Coconut source)
    "diffUTCDurationRollOver",  #285 (line in Coconut source)
    "addLocalDurationClip",  #286 (line in Coconut source)
    "addLocalDurationRollOver",  #287 (line in Coconut source)
    "diffLocalDurationClip",  #288 (line in Coconut source)
    "diffLocalDurationRollOver",  #289 (line in Coconut source)
    "getTime_resolution",  #290 (line in Coconut source)
    "UniversalTime",  #291 (line in Coconut source)
    "parseTimeMultipleM",  #292 (line in Coconut source)
    "readSTime",  #293 (line in Coconut source)
    "readPTime",  #294 (line in Coconut source)
    "rfc822DateFormat"]  #295 (line in Coconut source)
