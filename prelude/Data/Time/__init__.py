#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xffa40334

# Compiled with Coconut version 3.4.0-post_dev138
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
    _coconut_header_info = ('3.4.0-post_dev138', '39', True)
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



from prelude.Data.Time.Calendar import Day  #10 (line in Coconut source)
from prelude.Data.Time.Calendar import ModifiedJulianDay  #10 (line in Coconut source)
from prelude.Data.Time.Calendar import toModifiedJulianDay  #10 (line in Coconut source)
from prelude.Data.Time.Calendar import isLeapYear  #10 (line in Coconut source)
from prelude.Data.Time.Calendar import toOrdinalDate  #10 (line in Coconut source)
from prelude.Data.Time.Calendar import fromOrdinalDate  #10 (line in Coconut source)
from prelude.Data.Time.Calendar import fromOrdinalDateValid  #10 (line in Coconut source)
from prelude.Data.Time.Calendar import gregorianMonthLength  #10 (line in Coconut source)
from prelude.Data.Time.Calendar import fromGregorian  #10 (line in Coconut source)
from prelude.Data.Time.Calendar import fromGregorianValid  #10 (line in Coconut source)
from prelude.Data.Time.Calendar import toGregorian  #10 (line in Coconut source)
from prelude.Data.Time.Calendar import showGregorian  #10 (line in Coconut source)
from prelude.Data.Time.Calendar import addDays  #10 (line in Coconut source)
from prelude.Data.Time.Calendar import diffDays  #10 (line in Coconut source)
from prelude.Data.Time.Calendar import addGregorianMonthsClip  #10 (line in Coconut source)
from prelude.Data.Time.Calendar import addGregorianMonthsRollOver  #10 (line in Coconut source)
from prelude.Data.Time.Calendar import addGregorianYearsClip  #10 (line in Coconut source)
from prelude.Data.Time.Calendar import addGregorianYearsRollOver  #10 (line in Coconut source)
from prelude.Data.Time.Calendar import toWeekDate  #10 (line in Coconut source)
from prelude.Data.Time.Calendar import fromWeekDate  #10 (line in Coconut source)
from prelude.Data.Time.Calendar import sundayStartWeek  #10 (line in Coconut source)
from prelude.Data.Time.Calendar import mondayStartWeek  #10 (line in Coconut source)
from prelude.Data.Time.Calendar import DayOfWeek  #10 (line in Coconut source)
from prelude.Data.Time.Calendar import Monday  #10 (line in Coconut source)
from prelude.Data.Time.Calendar import Tuesday  #10 (line in Coconut source)
from prelude.Data.Time.Calendar import Wednesday  #10 (line in Coconut source)
from prelude.Data.Time.Calendar import Thursday  #10 (line in Coconut source)
from prelude.Data.Time.Calendar import Friday  #10 (line in Coconut source)
from prelude.Data.Time.Calendar import Saturday  #10 (line in Coconut source)
from prelude.Data.Time.Calendar import Sunday  #10 (line in Coconut source)
from prelude.Data.Time.Calendar import dayOfWeek  #10 (line in Coconut source)
from prelude.Data.Time.Calendar import dayOfWeekDiff  #10 (line in Coconut source)
from prelude.Data.Time.Calendar import firstDayOfWeekOnAfter  #10 (line in Coconut source)
from prelude.Data.Time.Calendar import Year  #10 (line in Coconut source)
from prelude.Data.Time.Calendar import MonthOfYear  #10 (line in Coconut source)
from prelude.Data.Time.Calendar import DayOfMonth  #10 (line in Coconut source)
from prelude.Data.Time.Calendar import YearMonthDay  #10 (line in Coconut source)
from prelude.Data.Time.Calendar import CalendarDiffDays  #10 (line in Coconut source)
from prelude.Data.Time.Calendar import calendarDay  #10 (line in Coconut source)
from prelude.Data.Time.Calendar import calendarWeek  #10 (line in Coconut source)
from prelude.Data.Time.Calendar import calendarMonth  #10 (line in Coconut source)
from prelude.Data.Time.Calendar import calendarYear  #10 (line in Coconut source)
from prelude.Data.Time.Calendar import scaleCalendarDiffDays  #10 (line in Coconut source)
from prelude.Data.Time.Calendar import addGregorianDurationClip  #10 (line in Coconut source)
from prelude.Data.Time.Calendar import addGregorianDurationRollOver  #10 (line in Coconut source)
from prelude.Data.Time.Calendar import diffGregorianDurationClip  #10 (line in Coconut source)
from prelude.Data.Time.Calendar import diffGregorianDurationRollOver  #10 (line in Coconut source)
from prelude.Data.Time.Calendar import weekFirstDay  #10 (line in Coconut source)
from prelude.Data.Time.Calendar import weekLastDay  #10 (line in Coconut source)
from prelude.Data.Time.Calendar import weekAllDays  #10 (line in Coconut source)
from prelude.Data.Time.Calendar import DayPeriod  #10 (line in Coconut source)
from prelude.Data.Time.Calendar import periodFirstDay  #10 (line in Coconut source)
from prelude.Data.Time.Calendar import periodLastDay  #10 (line in Coconut source)
from prelude.Data.Time.Calendar import dayPeriod  #10 (line in Coconut source)
from prelude.Data.Time.Calendar import periodAllDays  #10 (line in Coconut source)
from prelude.Data.Time.Calendar import periodLength  #10 (line in Coconut source)
from prelude.Data.Time.Calendar import periodIn  #10 (line in Coconut source)
from prelude.Data.Time.Calendar import periodFromDay  #10 (line in Coconut source)
from prelude.Data.Time.Calendar import periodToDay  #10 (line in Coconut source)
from prelude.Data.Time.Calendar import periodToDayClip  #10 (line in Coconut source)
from prelude.Data.Time.Calendar import periodToDayValid  #10 (line in Coconut source)
from prelude.Data.Time.Clock import DiffTime  #73 (line in Coconut source)
from prelude.Data.Time.Clock import NominalDiffTime  #73 (line in Coconut source)
from prelude.Data.Time.Clock import secondsToDiffTime  #73 (line in Coconut source)
from prelude.Data.Time.Clock import picosecondsToDiffTime  #73 (line in Coconut source)
from prelude.Data.Time.Clock import diffTimeToPicoseconds  #73 (line in Coconut source)
from prelude.Data.Time.Clock import secondsToNominalDiffTime  #73 (line in Coconut source)
from prelude.Data.Time.Clock import nominalDiffTimeToSeconds  #73 (line in Coconut source)
from prelude.Data.Time.Clock import nominalDay  #73 (line in Coconut source)
from prelude.Data.Time.Clock import UTCTime  #73 (line in Coconut source)
from prelude.Data.Time.Clock import POSIXTime  #73 (line in Coconut source)
from prelude.Data.Time.Clock import posixDayLength  #73 (line in Coconut source)
from prelude.Data.Time.Clock import posixSecondsToUTCTime  #73 (line in Coconut source)
from prelude.Data.Time.Clock import utcTimeToPOSIXSeconds  #73 (line in Coconut source)
from prelude.Data.Time.Clock import getPOSIXTime  #73 (line in Coconut source)
from prelude.Data.Time.Clock import getCurrentTime  #73 (line in Coconut source)
from prelude.Data.Time.Clock import getTime_resolution  #73 (line in Coconut source)
from prelude.Data.Time.Clock import UniversalTime  #73 (line in Coconut source)
from prelude.Data.Time.Clock import addUTCTime  #73 (line in Coconut source)
from prelude.Data.Time.Clock import diffUTCTime  #73 (line in Coconut source)
from prelude.Data.Time.LocalTime import TimeOfDay  #94 (line in Coconut source)
from prelude.Data.Time.LocalTime import midnight  #94 (line in Coconut source)
from prelude.Data.Time.LocalTime import midday  #94 (line in Coconut source)
from prelude.Data.Time.LocalTime import makeTimeOfDayValid  #94 (line in Coconut source)
from prelude.Data.Time.LocalTime import pastMidnight  #94 (line in Coconut source)
from prelude.Data.Time.LocalTime import sinceMidnight  #94 (line in Coconut source)
from prelude.Data.Time.LocalTime import timeToDaysAndTimeOfDay  #94 (line in Coconut source)
from prelude.Data.Time.LocalTime import daysAndTimeOfDayToTime  #94 (line in Coconut source)
from prelude.Data.Time.LocalTime import utcToLocalTimeOfDay  #94 (line in Coconut source)
from prelude.Data.Time.LocalTime import localToUTCTimeOfDay  #94 (line in Coconut source)
from prelude.Data.Time.LocalTime import diffTimeOfDay  #94 (line in Coconut source)
from prelude.Data.Time.LocalTime import ut1ToLocalTime  #94 (line in Coconut source)
from prelude.Data.Time.LocalTime import localTimeToUT1  #94 (line in Coconut source)
from prelude.Data.Time.LocalTime import CalendarDiffTime  #94 (line in Coconut source)
from prelude.Data.Time.LocalTime import calendarTimeDays  #94 (line in Coconut source)
from prelude.Data.Time.LocalTime import calendarTimeTime  #94 (line in Coconut source)
from prelude.Data.Time.LocalTime import scaleCalendarDiffTime  #94 (line in Coconut source)
from prelude.Data.Time.LocalTime import addUTCDurationClip  #94 (line in Coconut source)
from prelude.Data.Time.LocalTime import addUTCDurationRollOver  #94 (line in Coconut source)
from prelude.Data.Time.LocalTime import diffUTCDurationClip  #94 (line in Coconut source)
from prelude.Data.Time.LocalTime import diffUTCDurationRollOver  #94 (line in Coconut source)
from prelude.Data.Time.LocalTime import addLocalDurationClip  #94 (line in Coconut source)
from prelude.Data.Time.LocalTime import addLocalDurationRollOver  #94 (line in Coconut source)
from prelude.Data.Time.LocalTime import diffLocalDurationClip  #94 (line in Coconut source)
from prelude.Data.Time.LocalTime import diffLocalDurationRollOver  #94 (line in Coconut source)
from prelude.Data.Time.LocalTime import timeToTimeOfDay  #94 (line in Coconut source)
from prelude.Data.Time.LocalTime import timeOfDayToTime  #94 (line in Coconut source)
from prelude.Data.Time.LocalTime import dayFractionToTimeOfDay  #94 (line in Coconut source)
from prelude.Data.Time.LocalTime import timeOfDayToDayFraction  #94 (line in Coconut source)
from prelude.Data.Time.LocalTime import TimeZone  #94 (line in Coconut source)
from prelude.Data.Time.LocalTime import utc  #94 (line in Coconut source)
from prelude.Data.Time.LocalTime import minutesToTimeZone  #94 (line in Coconut source)
from prelude.Data.Time.LocalTime import hoursToTimeZone  #94 (line in Coconut source)
from prelude.Data.Time.LocalTime import timeZoneOffsetString  #94 (line in Coconut source)
from prelude.Data.Time.LocalTime import timeZoneOffsetString_  #94 (line in Coconut source)
from prelude.Data.Time.LocalTime import getTimeZone  #94 (line in Coconut source)
from prelude.Data.Time.LocalTime import getCurrentTimeZone  #94 (line in Coconut source)
from prelude.Data.Time.LocalTime import LocalTime  #94 (line in Coconut source)
from prelude.Data.Time.LocalTime import utcToLocalTime  #94 (line in Coconut source)
from prelude.Data.Time.LocalTime import localTimeToUTC  #94 (line in Coconut source)
from prelude.Data.Time.LocalTime import addLocalTime  #94 (line in Coconut source)
from prelude.Data.Time.LocalTime import diffLocalTime  #94 (line in Coconut source)
from prelude.Data.Time.LocalTime import ZonedTime  #94 (line in Coconut source)
from prelude.Data.Time.LocalTime import utcToZonedTime  #94 (line in Coconut source)
from prelude.Data.Time.LocalTime import zonedTimeToUTC  #94 (line in Coconut source)
from prelude.Data.Time.LocalTime import utcToLocalZonedTime  #94 (line in Coconut source)
from prelude.Data.Time.LocalTime import getZonedTime  #94 (line in Coconut source)
from prelude.Data.Time.Format import TimeLocale  #143 (line in Coconut source)
from prelude.Data.Time.Format import defaultTimeLocale  #143 (line in Coconut source)
from prelude.Data.Time.Format import formatTime  #143 (line in Coconut source)
from prelude.Data.Time.Format import parseTimeM  #143 (line in Coconut source)
from prelude.Data.Time.Format import parseTimeOrError  #143 (line in Coconut source)
from prelude.Data.Time.Format import parseTimeMultipleM  #143 (line in Coconut source)
from prelude.Data.Time.Format import readSTime  #143 (line in Coconut source)
from prelude.Data.Time.Format import readPTime  #143 (line in Coconut source)
from prelude.Data.Time.Format import rfc822DateFormat  #143 (line in Coconut source)
from prelude.Data.Time.Format.ISO8601 import iso8601Show  #154 (line in Coconut source)
from prelude.Data.Time.Format.ISO8601 import iso8601ParseM  #154 (line in Coconut source)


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
