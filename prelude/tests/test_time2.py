#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x353ff13c

# Compiled with Coconut version 3.4.0-post_dev37
# This file was compiled from ../../prelude-source/tests/test_time2.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev37', '39', True)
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

import pytest  #1 (line in Coconut source)

from prelude import Just  #3 (line in Coconut source)
from prelude import nothing  #3 (line in Coconut source)
from prelude import asTypeOf  #3 (line in Coconut source)
from prelude import mconcat  #3 (line in Coconut source)
from prelude import unIO  #3 (line in Coconut source)
from prelude import fromEnum  #3 (line in Coconut source)
from prelude import succ  #3 (line in Coconut source)
from prelude import minBound  #3 (line in Coconut source)
from prelude import Left  #3 (line in Coconut source)
from prelude import _coconut_op_U3c_U3e  #4 (line in Coconut source)
from prelude.Text.ParserCombinators.ReadP import readP_to_S  #5 (line in Coconut source)
from prelude.Text.Show import show  #6 (line in Coconut source)
from prelude.Data.Maybe import catMaybes  #7 (line in Coconut source)
from prelude.Data.Time import *  #8 (line in Coconut source)
from prelude.Data.Time.Calendar import Year  #9 (line in Coconut source)
from prelude.Data.Time.Calendar import February  #9 (line in Coconut source)
from prelude.Data.Time.Calendar import BeforeCommonEra  #9 (line in Coconut source)
from prelude.Data.Time.Calendar import toOrdinalDate  #9 (line in Coconut source)
from prelude.Data.Time.Calendar import Monday  #9 (line in Coconut source)
from prelude.Data.Time.Calendar import Sunday  #9 (line in Coconut source)
from prelude.Data.Time.Calendar import Friday  #9 (line in Coconut source)
from prelude.Data.Time.Calendar import Tuesday  #9 (line in Coconut source)
from prelude.Data.Time.Calendar.Easter import gregorianEaster  #19 (line in Coconut source)
from prelude.Data.Time.Calendar.Easter import orthodoxEaster  #19 (line in Coconut source)
from prelude.Data.Time.Calendar.Easter import sundayAfter  #19 (line in Coconut source)
from prelude.Data.Time.Calendar.Julian import toJulian  #20 (line in Coconut source)
from prelude.Data.Time.Calendar.Julian import fromJulian  #20 (line in Coconut source)
from prelude.Data.Time.Calendar.Julian import fromJulianValid  #20 (line in Coconut source)
from prelude.Data.Time.Calendar.Julian import showJulian  #20 (line in Coconut source)
from prelude.Data.Time.Calendar.Julian import addJulianMonthsClip  #20 (line in Coconut source)
from prelude.Data.Time.Calendar.Julian import addJulianMonthsRollOver  #20 (line in Coconut source)
from prelude.Data.Time.Calendar.Julian import diffJulianDurationClip  #20 (line in Coconut source)
from prelude.Data.Time.Calendar.Month import Month  #29 (line in Coconut source)
from prelude.Data.Time.Calendar.Month import YearMonth  #29 (line in Coconut source)
from prelude.Data.Time.Calendar.Month import toYearMonth  #29 (line in Coconut source)
from prelude.Data.Time.Calendar.Month import addMonths  #29 (line in Coconut source)
from prelude.Data.Time.Calendar.Month import diffMonths  #29 (line in Coconut source)
from prelude.Data.Time.Calendar.Month import fromMonthDay  #29 (line in Coconut source)
from prelude.Data.Time.Calendar.Month import toMonthDay  #29 (line in Coconut source)
from prelude.Data.Time.Calendar.MonthDay import dayOfYearToMonthAndDay  #38 (line in Coconut source)
from prelude.Data.Time.Calendar.MonthDay import monthAndDayToDayOfYearValid  #38 (line in Coconut source)
from prelude.Data.Time.Calendar.OrdinalDate import showOrdinalDate  #39 (line in Coconut source)
from prelude.Data.Time.Calendar.OrdinalDate import mondayStartWeek  #39 (line in Coconut source)
from prelude.Data.Time.Calendar.OrdinalDate import sundayStartWeek  #39 (line in Coconut source)
from prelude.Data.Time.Calendar.OrdinalDate import fromMondayStartWeek  #39 (line in Coconut source)
from prelude.Data.Time.Calendar.OrdinalDate import fromSundayStartWeek  #39 (line in Coconut source)
from prelude.Data.Time.Calendar.OrdinalDate import fromMondayStartWeekValid  #39 (line in Coconut source)
from prelude.Data.Time.Calendar.OrdinalDate import fromSundayStartWeekValid  #39 (line in Coconut source)
from prelude.Data.Time.Calendar.Quarter import Quarter  #48 (line in Coconut source)
from prelude.Data.Time.Calendar.Quarter import YearQuarter  #48 (line in Coconut source)
from prelude.Data.Time.Calendar.Quarter import QuarterOfYear  #48 (line in Coconut source)
from prelude.Data.Time.Calendar.Quarter import Q1  #48 (line in Coconut source)
from prelude.Data.Time.Calendar.Quarter import Q4  #48 (line in Coconut source)
from prelude.Data.Time.Calendar.Quarter import monthOfYearQuarter  #48 (line in Coconut source)
from prelude.Data.Time.Calendar.Quarter import dayQuarter  #48 (line in Coconut source)
from prelude.Data.Time.Calendar.WeekDate import FirstWholeWeek  #57 (line in Coconut source)
from prelude.Data.Time.Calendar.WeekDate import FirstMostWeek  #57 (line in Coconut source)
from prelude.Data.Time.Calendar.WeekDate import toWeekCalendar  #57 (line in Coconut source)
from prelude.Data.Time.Calendar.WeekDate import fromWeekCalendar  #57 (line in Coconut source)
from prelude.Data.Time.Calendar.WeekDate import fromWeekCalendarValid  #57 (line in Coconut source)
from prelude.Data.Time.Calendar.WeekDate import fromWeekDateValid  #57 (line in Coconut source)
from prelude.Data.Time.Calendar.WeekDate import showWeekDate  #57 (line in Coconut source)
from prelude.Data.Time.Calendar.WeekDate import toWeekDate  #57 (line in Coconut source)
from prelude.Data.Time.Calendar.WeekDate import dayOfWeek  #57 (line in Coconut source)
from prelude.Data.Time.Clock.System import MkSystemTime  #68 (line in Coconut source)
from prelude.Data.Time.Clock.System import getSystemTime  #68 (line in Coconut source)
from prelude.Data.Time.Clock.System import systemToUTCTime  #68 (line in Coconut source)
from prelude.Data.Time.Clock.System import utcToSystemTime  #68 (line in Coconut source)
from prelude.Data.Time.Clock.System import truncateSystemTimeLeapSecond  #68 (line in Coconut source)
from prelude.Data.Time.Clock.System import systemToTAITime  #68 (line in Coconut source)
from prelude.Data.Time.Clock.POSIX import systemToPOSIXTime  #76 (line in Coconut source)
from prelude.Data.Time.Clock.TAI import taiClock  #77 (line in Coconut source)
from prelude.Data.Time.Clock.TAI import taiToUTCTime  #77 (line in Coconut source)
from prelude.Data.Time.Clock.TAI import utcToTAITime  #77 (line in Coconut source)
from prelude.Data.Time.Clock.TAI import utcDayLength  #77 (line in Coconut source)
from prelude.Data.Time.Clock.TAI import diffAbsoluteTime  #77 (line in Coconut source)
from prelude.Data.Time.Format.ISO8601 import *  #78 (line in Coconut source)


@_coconut_tco  #81 (line in Coconut source)
def ymd(y, m, d):  #81 (line in Coconut source)
    return _coconut_tail_call_of(fromGregorian)(y, m, d)  #81 (line in Coconut source)


#: every day of some years that start and end on different days of the week

days = [addDays(n, ymd(2019, 12, 1)) for n in range(0, 1900)]  #85 (line in Coconut source)


def test_periods():  #88 (line in Coconut source)
    feb = YearMonth(2024, February)  #89 (line in Coconut source)
    assert show(feb) == "2024-02" and periodLength(feb) == 29 and periodLastDay(feb) == ymd(2024, 2, 29)  #90 (line in Coconut source)
    assert periodAllDays(feb)[::28] == [ymd(2024, 2, 1), ymd(2024, 2, 29)]  #91 (line in Coconut source)
    assert periodFromDay(Month, ymd(2024, 3, 5)) == (YearMonth(2024, 3), 5) == toMonthDay(ymd(2024, 3, 5))  #92 (line in Coconut source)
    assert periodFromDay(Year, ymd(2024, 3, 5)) == (2024, 65) and dayPeriod(Quarter, ymd(2024, 5, 1)) == YearQuarter(  #93 (line in Coconut source)
        2024, succ(Q1()))  #94 (line in Coconut source)
    assert (  #96 (line in Coconut source)
        periodToDayClip(feb, 31) == ymd(2024, 2, 29) == fromMonthDay(feb, 40) and periodToDayValid(feb, 30) == nothing)  #97 (line in Coconut source)
    assert periodIn(2024, ymd(2024, 12, 31)) and not periodIn(feb, ymd(2024, 3, 1)) and periodLength(2023) == 365  #99 (line in Coconut source)
    assert addMonths(11, feb) == YearMonth(2025, 1) and diffMonths(YearMonth(2025, 1), feb) == 11  #100 (line in Coconut source)
    assert toYearMonth(YearMonth(BeforeCommonEra(1), 12)) == (0, 12) and succ(feb) == YearMonth(2024, 3)  #101 (line in Coconut source)
    q4 = YearQuarter(2024, Q4())  #102 (line in Coconut source)
    assert show(q4) == "2024-Q4" and show(dayQuarter(ymd(2024, 1, 9))) == "2024-Q1" and fromEnum(q4) == 8099  #103 (line in Coconut source)
    assert (periodFirstDay(q4), periodLastDay(q4)) == (ymd(2024, 10, 1), ymd(2024, 12, 31))  #104 (line in Coconut source)
    assert monthOfYearQuarter(12) == Q4() and minBound(QuarterOfYear) == Q1()  #105 (line in Coconut source)
    assert dayOfYearToMonthAndDay(True, 60) == (2, 29) and monthAndDayToDayOfYearValid(False, 2, 29) == nothing  #106 (line in Coconut source)



def test_week_calendars():  #109 (line in Coconut source)
    assert weekFirstDay(Sunday(), ymd(2022, 2, 21)) == ymd(2022, 2, 20)  #110 (line in Coconut source)
    assert weekAllDays(Tuesday(), ymd(2022, 2, 21)) == [ymd(2022, 2, d) for d in range(15, 22)]  #111 (line in Coconut source)
    assert weekLastDay(Monday(), ymd(2022, 2, 21)) == ymd(2022, 2, 27)  #112 (line in Coconut source)
    assert all((toWeekCalendar(FirstMostWeek(), Monday(), d)[:2] == toWeekDate(d)[:2] for d in days))  #113 (line in Coconut source)
    assert all(  #114 (line in Coconut source)
        (fromWeekCalendarValid(first, start, *toWeekCalendar(first, start, d)) == Just(d)  #115 (line in Coconut source)
        and fromWeekCalendar(first, start, *toWeekCalendar(first, start, d)) == d  #116 (line in Coconut source)
        for d in days for first in (FirstWholeWeek(), FirstMostWeek()) for start in (Sunday(), Friday())))  #117 (line in Coconut source)
    assert fromWeekCalendarValid(FirstMostWeek(), Monday(), 2024, 53, Monday()) == nothing  #119 (line in Coconut source)
    assert dayOfWeek(fromWeekCalendar(FirstMostWeek(), Monday(), 2024, 53, Monday())) == Monday()  #120 (line in Coconut source)
    assert fromWeekDateValid(2020, 53, 5) == Just(ymd(2021, 1, 1)) and fromWeekDateValid(2021, 53, 5) == nothing  #121 (line in Coconut source)
    assert showWeekDate(ymd(2024, 1, 5)) == "2024-W01-5" and showOrdinalDate(ymd(2024, 1, 5)) == "2024-005"  #122 (line in Coconut source)
    assert all((fromMondayStartWeek(toOrdinalDate(d)[0], *mondayStartWeek(d)) == d for d in days))  #123 (line in Coconut source)
    assert all((fromSundayStartWeek(toOrdinalDate(d)[0], *sundayStartWeek(d)) == d for d in days))  #124 (line in Coconut source)
    assert all((fromMondayStartWeekValid(toOrdinalDate(d)[0], *mondayStartWeek(d)) == Just(d) for d in days))  #125 (line in Coconut source)
    assert fromSundayStartWeekValid(2024, 0, 0) == nothing and fromSundayStartWeekValid(2024, 1, 7) == nothing  #126 (line in Coconut source)



def test_calendar_durations():  #129 (line in Coconut source)
    assert diffGregorianDurationClip(ymd(2027, 3, 1), ymd(2027, 1, 31)) == CalendarDiffDays(1, 1)  #130 (line in Coconut source)
    assert diffGregorianDurationRollOver(ymd(2027, 3, 1), ymd(2027, 1, 31)) == CalendarDiffDays(0, 29)  #131 (line in Coconut source)
    assert show((_coconut_op_U3c_U3e)(calendarYear, calendarWeek)) == "P12M7D" and mconcat([calendarDay,] * 3) == CalendarDiffDays(0, 3)  #132 (line in Coconut source)
    some = days[::97]  #133 (line in Coconut source)
    assert all((addGregorianDurationClip(diffGregorianDurationClip(a, b), b) == a for a in some for b in some))  #134 (line in Coconut source)
    assert all((addGregorianDurationRollOver(diffGregorianDurationRollOver(a, b), b) == a for a in some for b in some))  #135 (line in Coconut source)
    assert all((diffGregorianDurationClip(a, b).cdDays >= 0 for a in some for b in some if a >= b))  #136 (line in Coconut source)
    t0, t1 = UTCTime(ymd(2024, 1, 31), secondsToDiffTime(7200)), UTCTime(ymd(2024, 3, 1), secondsToDiffTime(3600))  #137 (line in Coconut source)
    diff = diffUTCDurationClip(t1, t0)  #138 (line in Coconut source)
    assert diff == CalendarDiffTime(1, secondsToNominalDiffTime(82800)) and addUTCDurationClip(diff, t0) == t1  #139 (line in Coconut source)
    assert addUTCDurationClip(diffUTCDurationClip(t0, t1), t1) == t0 and show(diff) == "P1MT82800S"  #140 (line in Coconut source)
    assert scaleCalendarDiffTime(2, calendarTimeDays(calendarDay)) == calendarTimeTime(  #141 (line in Coconut source)
        secondsToNominalDiffTime(172800))  #142 (line in Coconut source)



def test_parts_of_days():  #146 (line in Coconut source)
    tz = hoursToTimeZone(-5)  #147 (line in Coconut source)
    assert utcToLocalTimeOfDay(tz, TimeOfDay(3, 30, 1)) == (-1, TimeOfDay(22, 30, 1))  #148 (line in Coconut source)
    assert localToUTCTimeOfDay(tz, TimeOfDay(22, 30, 1)) == (1, TimeOfDay(3, 30, 1))  #149 (line in Coconut source)
    assert timeToDaysAndTimeOfDay(secondsToNominalDiffTime(-1)) == (-1, TimeOfDay(23, 59, 59))  #150 (line in Coconut source)
    assert daysAndTimeOfDayToTime(1, TimeOfDay(0, 0, 1)) == 86401 and diffTimeOfDay(midday, midnight) == 43200  #151 (line in Coconut source)
    noon = LocalTime(ymd(2024, 1, 5), midday)  #152 (line in Coconut source)
    assert ut1ToLocalTime(90, localTimeToUT1(0, noon)) == LocalTime(ymd(2024, 1, 5), TimeOfDay(18, 0, 0))  #153 (line in Coconut source)
    assert 0 < getTime_resolution <= 1  #154 (line in Coconut source)



def test_julian_and_easter():  #157 (line in Coconut source)
    assert toJulian(ymd(1582, 10, 15)) == (1582, 10, 5) and showJulian(ymd(2024, 1, 14)) == "2024-01-01"  #158 (line in Coconut source)
    assert all((fromJulian(*toJulian(d)) == d for d in days[::7])) and fromJulianValid(1900, 2, 29) == Just(  #159 (line in Coconut source)
        ymd(1900, 3, 13))  #160 (line in Coconut source)
    leap = fromJulian(1900, 1, 31)  #162 (line in Coconut source)
    assert addJulianMonthsClip(1, leap) == fromJulian(1900, 2, 29) and addJulianMonthsRollOver(1, leap) == fromJulian(  #163 (line in Coconut source)
        1900, 3, 2)  #164 (line in Coconut source)
    assert diffJulianDurationClip(fromJulian(1900, 3, 1), leap) == CalendarDiffDays(1, 1)  #166 (line in Coconut source)
    assert [gregorianEaster(y) for y in (2000, 2008, 2023, 2024, 2025, 2038)] == [  #167 (line in Coconut source)
        ymd(2000, 4, 23), ymd(2008, 3, 23), ymd(2023, 4, 9), ymd(2024, 3, 31), ymd(2025, 4, 20), ymd(2038, 4, 25)]  #168 (line in Coconut source)
    assert [orthodoxEaster(y) for y in (2023, 2024, 2025)] == [ymd(2023, 4, 16), ymd(2024, 5, 5), ymd(2025, 4, 20)]  #170 (line in Coconut source)
    assert sundayAfter(ymd(2024, 3, 31)) == ymd(2024, 4, 7)  #171 (line in Coconut source)



def test_system_and_tai():  #174 (line in Coconut source)
    @_coconut_tco  #175 (line in Coconut source)
    def leap(day):  #175 (line in Coconut source)
        if day >= ymd(2015, 7, 1):  #175 (line in Coconut source)
            return _coconut_tail_call_of(Just)(37 if day >= ymd(2017, 1, 1) else 36)  #175 (line in Coconut source)
        return nothing  #175 (line in Coconut source)

    second = UTCTime(ymd(2016, 12, 31), secondsToDiffTime(86400))  #176 (line in Coconut source)
    after = UTCTime(ymd(2017, 1, 1), secondsToDiffTime(0))  #177 (line in Coconut source)
    assert utcDayLength(leap, ymd(2016, 12, 31)) == Just(86401) and utcDayLength(leap, ymd(2000, 1, 1)) == nothing  #178 (line in Coconut source)
    tais = list(catMaybes([utcToTAITime(leap, t) for t in (second, after)]))  #179 (line in Coconut source)
    assert diffAbsoluteTime(tais[1], tais[0]) == 1 and [taiToUTCTime(leap, t) for t in tais] == [  #180 (line in Coconut source)
        Just(second), Just(after)]  #181 (line in Coconut source)
    assert show(tais[1]) == "2017-01-01 00:00:37 TAI"  #183 (line in Coconut source)
    assert systemToUTCTime(MkSystemTime(0, 5)) == UTCTime(ymd(1970, 1, 1), picosecondsToDiffTime(5000))  #184 (line in Coconut source)
    assert (  #185 (line in Coconut source)
        utcToSystemTime(second) == MkSystemTime(1483228799, 10**9)  #186 (line in Coconut source)
        and systemToUTCTime(utcToSystemTime(second)) == second)  #187 (line in Coconut source)
    assert (  #189 (line in Coconut source)
        truncateSystemTimeLeapSecond(utcToSystemTime(second)) == utcToSystemTime(after) == MkSystemTime(1483228800, 0))  #190 (line in Coconut source)
    assert systemToPOSIXTime(MkSystemTime(1, 5 * 10**8)) == 1.5  #192 (line in Coconut source)
    assert show(systemToTAITime(MkSystemTime(1, 0))) == "1970-01-01 00:00:01 TAI"  #193 (line in Coconut source)
    assert abs(diffUTCTime((unIO)(getCurrentTime), systemToUTCTime((unIO)(getSystemTime)))) < 5  #194 (line in Coconut source)
    assert [show((unIO)(io)).endswith(" TAI") for _, io in taiClock] == [True for _ in taiClock]  #195 (line in Coconut source)



def test_format_more():  #198 (line in Coconut source)
    loc = defaultTimeLocale  #199 (line in Coconut source)
    assert formatTime(loc, "%B %Y", YearMonth(2024, 2)) == "February 2024"  #200 (line in Coconut source)
    t = secondsToNominalDiffTime(-90061.5)  #201 (line in Coconut source)
    assert formatTime(loc, "%dd %H:%M:%S %h %m %s %Es %ES", t) == "-1d -01:-01:-01 -25 -1501 -90061 -90061.5 -1.5"  #202 (line in Coconut source)
    assert formatTime(loc, "%yy %Bm %Dd %ww", CalendarDiffDays(14, 10)) == "1y 02m 3d 1w"  #203 (line in Coconut source)
    with pytest.raises(ValueError):  #204 (line in Coconut source)
        formatTime(loc, "%H", YearMonth(2024, 2))  #205 (line in Coconut source)
    pairs = [("%Y-%m", "2024-02"), ("%d", "29")]  #206 (line in Coconut source)
    assert ((asTypeOf)(parseTimeMultipleM(Day, False, loc, pairs), nothing)) == Just(ymd(2024, 2, 29))  #207 (line in Coconut source)
    assert readSTime(Day, True, loc, "%Y-%m-%d", "  2024-02-03 rest") == [(ymd(2024, 2, 3), " rest"),]  #208 (line in Coconut source)
    assert (ymd(2024, 2, 3), "") in readP_to_S(readPTime(Day, False, loc, "%F"), "2024-02-03")  #209 (line in Coconut source)
    noon = UTCTime(ymd(2024, 2, 3), secondsToDiffTime(43200))  #210 (line in Coconut source)
    assert formatTime(loc, rfc822DateFormat, noon) == "Sat,  3 Feb 2024 12:00:00 UTC"  #211 (line in Coconut source)



def test_iso8601_formats():  #214 (line in Coconut source)
    ext, basic = ExtendedFormat(), BasicFormat()  #215 (line in Coconut source)
    day, tod = ymd(2024, 1, 5), TimeOfDay(13, 4, 30)  #216 (line in Coconut source)
    cases = [  #217 (line in Coconut source)
        (calendarFormat(ext), day, "2024-01-05"),  #218 (line in Coconut source)
        (calendarFormat(basic), day, "20240105"),  #219 (line in Coconut source)
        (calendarFormat(ext), ymd(-5, 1, 5), "-0005-01-05"),  #220 (line in Coconut source)
        (expandedCalendarFormat(6, basic), day, "+0020240105"),  #221 (line in Coconut source)
        (ordinalDateFormat(ext), day, "2024-005"),  #222 (line in Coconut source)
        (weekDateFormat(ext), day, "2024-W01-5"),  #223 (line in Coconut source)
        (weekDateFormat(basic), day, "2024W015"),  #224 (line in Coconut source)
        (weekFormat(ext), (2024, 1), "2024-W01"),  #225 (line in Coconut source)
        (yearMonthFormat, (2024, 1), "2024-01"),  #226 (line in Coconut source)
        (timeOfDayFormat(basic), tod, "130430"),  #227 (line in Coconut source)
        (hourMinuteFormat(ext), tod, "13:04.5"),  #228 (line in Coconut source)
        (hourFormat, TimeOfDay(13, 30, 0), "13.5"),  #229 (line in Coconut source)
        (withTimeDesignator(hourFormat), midnight, "T00"),  #230 (line in Coconut source)
        (timeOffsetFormat(ext), minutesToTimeZone(-90), "-01:30"),  #231 (line in Coconut source)
        (timeOfDayAndOffsetFormat(basic), (tod, hoursToTimeZone(1)), "130430+0100"),  #232 (line in Coconut source)
        (durationDaysFormat, CalendarDiffDays(14, 3), "P1Y2M3D"),  #233 (line in Coconut source)
        (durationDaysFormat, CalendarDiffDays(0, 0), "P0D"),  #234 (line in Coconut source)
        (durationTimeFormat, CalendarDiffTime(1, secondsToNominalDiffTime(90061.5)), "P1M1DT1H1M1.5S"),  #235 (line in Coconut source)
        (durationTimeFormat, CalendarDiffTime(0, secondsToNominalDiffTime(-60)), "PT-1M"),  #236 (line in Coconut source)
        (alternativeDurationDaysFormat(ext), CalendarDiffDays(14, 3), "P0001-02-03"), (  #237 (line in Coconut source)
            alternativeDurationTimeFormat(basic),  #239 (line in Coconut source)
            CalendarDiffTime(14, secondsToNominalDiffTime(90061)),  #240 (line in Coconut source)
            "P00010201T010101"),  #241 (line in Coconut source)
        (intervalFormat(calendarFormat(ext), durationDaysFormat), (day, CalendarDiffDays(1, 0)), "2024-01-05/P1M"),  #243 (line in Coconut source)
        (recurringIntervalFormat(yearFormat, yearFormat), (3, 1999, 2000), "R3/1999/2000")]  #244 (line in Coconut source)
    assert [formatShow(fmt, x) for fmt, x, _ in cases] == [s for *_, s in cases]  #246 (line in Coconut source)
    assert [(asTypeOf)(formatParseM(fmt, s), nothing) for fmt, _, s in cases] == [Just(x) for _, x, _ in cases]  #247 (line in Coconut source)
    assert ((asTypeOf)(formatParseM(durationDaysFormat, "P2W1D"), nothing)) == Just(CalendarDiffDays(0, 15))  #248 (line in Coconut source)
    assert ((asTypeOf)(iso8601ParseM(TimeOfDay, "24:00:00"), nothing)) == Just(TimeOfDay(24, 0, 0))  #249 (line in Coconut source)
    assert ((asTypeOf)(iso8601ParseM(Day, "2024-02-30"), Left(""))) == Left("no parse of '2024-02-30'")  #250 (line in Coconut source)
    assert all(  #251 (line in Coconut source)
        (((asTypeOf)(parseFormatExtension(calendarFormat, s), nothing)) == Just(day) for s in ("2024-01-05", "20240105")))  #252 (line in Coconut source)
    assert iso8601Show(CalendarDiffDays(0, 3)) == "P3D"  #254 (line in Coconut source)
    with pytest.raises(ValueError):  #255 (line in Coconut source)
        formatShow(yearMonthFormat, (2024, -1))  #256 (line in Coconut source)
