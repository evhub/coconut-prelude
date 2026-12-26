#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x53c7e878

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../prelude-source/tests/test_time2.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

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
from prelude import _coconut_op_U3c_U3e  #14 (line in Coconut source)
from prelude.Text.ParserCombinators.ReadP import readP_to_S  #15 (line in Coconut source)
from prelude.Text.Show import show  #16 (line in Coconut source)
from prelude.Data.Maybe import catMaybes  #17 (line in Coconut source)
_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude.Data.Time")  #18 (line in Coconut source)
from prelude.Data.Time import *  #18 (line in Coconut source)
_coconut_star_import_0.finish()  #18 (line in Coconut source)
from prelude.Data.Time.Calendar import Year  #19 (line in Coconut source)
from prelude.Data.Time.Calendar import February  #19 (line in Coconut source)
from prelude.Data.Time.Calendar import BeforeCommonEra  #19 (line in Coconut source)
from prelude.Data.Time.Calendar import toOrdinalDate  #19 (line in Coconut source)
from prelude.Data.Time.Calendar import Monday  #19 (line in Coconut source)
from prelude.Data.Time.Calendar import Sunday  #19 (line in Coconut source)
from prelude.Data.Time.Calendar import Friday  #19 (line in Coconut source)
from prelude.Data.Time.Calendar import Tuesday  #19 (line in Coconut source)
from prelude.Data.Time.Calendar.Easter import gregorianEaster  #29 (line in Coconut source)
from prelude.Data.Time.Calendar.Easter import orthodoxEaster  #29 (line in Coconut source)
from prelude.Data.Time.Calendar.Easter import sundayAfter  #29 (line in Coconut source)
from prelude.Data.Time.Calendar.Julian import toJulian  #34 (line in Coconut source)
from prelude.Data.Time.Calendar.Julian import fromJulian  #34 (line in Coconut source)
from prelude.Data.Time.Calendar.Julian import fromJulianValid  #34 (line in Coconut source)
from prelude.Data.Time.Calendar.Julian import showJulian  #34 (line in Coconut source)
from prelude.Data.Time.Calendar.Julian import addJulianMonthsClip  #34 (line in Coconut source)
from prelude.Data.Time.Calendar.Julian import addJulianMonthsRollOver  #34 (line in Coconut source)
from prelude.Data.Time.Calendar.Julian import diffJulianDurationClip  #34 (line in Coconut source)
from prelude.Data.Time.Calendar.Month import Month  #43 (line in Coconut source)
from prelude.Data.Time.Calendar.Month import YearMonth  #43 (line in Coconut source)
from prelude.Data.Time.Calendar.Month import toYearMonth  #43 (line in Coconut source)
from prelude.Data.Time.Calendar.Month import addMonths  #43 (line in Coconut source)
from prelude.Data.Time.Calendar.Month import diffMonths  #43 (line in Coconut source)
from prelude.Data.Time.Calendar.Month import fromMonthDay  #43 (line in Coconut source)
from prelude.Data.Time.Calendar.Month import toMonthDay  #43 (line in Coconut source)
from prelude.Data.Time.Calendar.MonthDay import dayOfYearToMonthAndDay  #52 (line in Coconut source)
from prelude.Data.Time.Calendar.MonthDay import monthAndDayToDayOfYearValid  #52 (line in Coconut source)
from prelude.Data.Time.Calendar.OrdinalDate import showOrdinalDate  #56 (line in Coconut source)
from prelude.Data.Time.Calendar.OrdinalDate import mondayStartWeek  #56 (line in Coconut source)
from prelude.Data.Time.Calendar.OrdinalDate import sundayStartWeek  #56 (line in Coconut source)
from prelude.Data.Time.Calendar.OrdinalDate import fromMondayStartWeek  #56 (line in Coconut source)
from prelude.Data.Time.Calendar.OrdinalDate import fromSundayStartWeek  #56 (line in Coconut source)
from prelude.Data.Time.Calendar.OrdinalDate import fromMondayStartWeekValid  #56 (line in Coconut source)
from prelude.Data.Time.Calendar.OrdinalDate import fromSundayStartWeekValid  #56 (line in Coconut source)
from prelude.Data.Time.Calendar.Quarter import Quarter  #65 (line in Coconut source)
from prelude.Data.Time.Calendar.Quarter import YearQuarter  #65 (line in Coconut source)
from prelude.Data.Time.Calendar.Quarter import QuarterOfYear  #65 (line in Coconut source)
from prelude.Data.Time.Calendar.Quarter import Q1  #65 (line in Coconut source)
from prelude.Data.Time.Calendar.Quarter import Q4  #65 (line in Coconut source)
from prelude.Data.Time.Calendar.Quarter import monthOfYearQuarter  #65 (line in Coconut source)
from prelude.Data.Time.Calendar.Quarter import dayQuarter  #65 (line in Coconut source)
from prelude.Data.Time.Calendar.WeekDate import FirstWholeWeek  #74 (line in Coconut source)
from prelude.Data.Time.Calendar.WeekDate import FirstMostWeek  #74 (line in Coconut source)
from prelude.Data.Time.Calendar.WeekDate import toWeekCalendar  #74 (line in Coconut source)
from prelude.Data.Time.Calendar.WeekDate import fromWeekCalendar  #74 (line in Coconut source)
from prelude.Data.Time.Calendar.WeekDate import fromWeekCalendarValid  #74 (line in Coconut source)
from prelude.Data.Time.Calendar.WeekDate import fromWeekDateValid  #74 (line in Coconut source)
from prelude.Data.Time.Calendar.WeekDate import showWeekDate  #74 (line in Coconut source)
from prelude.Data.Time.Calendar.WeekDate import toWeekDate  #74 (line in Coconut source)
from prelude.Data.Time.Calendar.WeekDate import dayOfWeek  #74 (line in Coconut source)
from prelude.Data.Time.Clock.System import MkSystemTime  #85 (line in Coconut source)
from prelude.Data.Time.Clock.System import getSystemTime  #85 (line in Coconut source)
from prelude.Data.Time.Clock.System import systemToUTCTime  #85 (line in Coconut source)
from prelude.Data.Time.Clock.System import utcToSystemTime  #85 (line in Coconut source)
from prelude.Data.Time.Clock.System import truncateSystemTimeLeapSecond  #85 (line in Coconut source)
from prelude.Data.Time.Clock.System import systemToTAITime  #85 (line in Coconut source)
from prelude.Data.Time.Clock.POSIX import systemToPOSIXTime  #93 (line in Coconut source)
from prelude.Data.Time.Clock.TAI import taiClock  #94 (line in Coconut source)
from prelude.Data.Time.Clock.TAI import taiToUTCTime  #94 (line in Coconut source)
from prelude.Data.Time.Clock.TAI import utcToTAITime  #94 (line in Coconut source)
from prelude.Data.Time.Clock.TAI import utcDayLength  #94 (line in Coconut source)
from prelude.Data.Time.Clock.TAI import diffAbsoluteTime  #94 (line in Coconut source)
_coconut_star_import_1 = _coconut_star_import(_coconut.globals(), "prelude.Data.Time.Format.ISO8601")  #101 (line in Coconut source)
from prelude.Data.Time.Format.ISO8601 import *  #101 (line in Coconut source)
_coconut_star_import_1.finish()  #101 (line in Coconut source)


@_coconut_tco  #104 (line in Coconut source)
def ymd(y, m, d):  #104 (line in Coconut source)
    return _coconut_tail_call_of(fromGregorian)(y, m, d)  #104 (line in Coconut source)


#: every day of some years that start and end on different days of the week

days = [addDays(n, ymd(2019, 12, 1)) for n in range(0, 1900)]  #108 (line in Coconut source)


def test_periods():  #111 (line in Coconut source)
    feb = YearMonth(2024, February)  #112 (line in Coconut source)
    assert (  #113 (line in Coconut source)
        show(feb) == "2024-02"  #114 (line in Coconut source)
        and periodLength(feb) == 29  #115 (line in Coconut source)
        and periodLastDay(feb) == ymd(2024, 2, 29))  #116 (line in Coconut source)
    assert periodAllDays(feb)[::28] == [ymd(2024, 2, 1), ymd(2024, 2, 29)]  #118 (line in Coconut source)
    assert (  #119 (line in Coconut source)
        periodFromDay(Month, ymd(2024, 3, 5))  #120 (line in Coconut source)
        == (YearMonth(2024, 3), 5)  #121 (line in Coconut source)
        == toMonthDay(ymd(2024, 3, 5)))  #122 (line in Coconut source)
    assert periodFromDay(Year, ymd(2024, 3, 5)) == (2024, 65) and dayPeriod(Quarter, ymd(2024, 5, 1)) == YearQuarter(  #124 (line in Coconut source)
        2024, succ(Q1()))  #125 (line in Coconut source)
    assert (  #127 (line in Coconut source)
        periodToDayClip(feb, 31) == ymd(2024, 2, 29) == fromMonthDay(feb, 40)  #128 (line in Coconut source)
        and periodToDayValid(feb, 30) == nothing)  #129 (line in Coconut source)
    assert (  #131 (line in Coconut source)
        periodIn(2024, ymd(2024, 12, 31))  #132 (line in Coconut source)
        and not periodIn(feb, ymd(2024, 3, 1))  #133 (line in Coconut source)
        and periodLength(2023) == 365)  #134 (line in Coconut source)
    assert (  #136 (line in Coconut source)
        addMonths(11, feb) == YearMonth(2025, 1)  #137 (line in Coconut source)
        and diffMonths(YearMonth(2025, 1), feb) == 11)  #138 (line in Coconut source)
    assert (  #140 (line in Coconut source)
        toYearMonth(YearMonth(BeforeCommonEra(1), 12)) == (0, 12)  #141 (line in Coconut source)
        and succ(feb) == YearMonth(2024, 3))  #142 (line in Coconut source)
    q4 = YearQuarter(2024, Q4())  #144 (line in Coconut source)
    assert (  #145 (line in Coconut source)
        show(q4) == "2024-Q4"  #146 (line in Coconut source)
        and show(dayQuarter(ymd(2024, 1, 9))) == "2024-Q1"  #147 (line in Coconut source)
        and fromEnum(q4) == 8099)  #148 (line in Coconut source)
    assert (periodFirstDay(q4), periodLastDay(q4)) == (  #150 (line in Coconut source)
        ymd(2024, 10, 1), ymd(2024, 12, 31))  #151 (line in Coconut source)
    assert monthOfYearQuarter(12) == Q4() and minBound(QuarterOfYear) == Q1()  #153 (line in Coconut source)
    assert (  #154 (line in Coconut source)
        dayOfYearToMonthAndDay(True, 60) == (2, 29)  #155 (line in Coconut source)
        and monthAndDayToDayOfYearValid(False, 2, 29) == nothing)  #156 (line in Coconut source)



def test_week_calendars():  #160 (line in Coconut source)
    assert weekFirstDay(Sunday(), ymd(2022, 2, 21)) == ymd(2022, 2, 20)  #161 (line in Coconut source)
    assert weekAllDays(Tuesday(), ymd(2022, 2, 21)) == [  #162 (line in Coconut source)
        ymd(2022, 2, d) for d in range(15, 22)]  #163 (line in Coconut source)
    assert weekLastDay(Monday(), ymd(2022, 2, 21)) == ymd(2022, 2, 27)  #165 (line in Coconut source)
    assert all(  #166 (line in Coconut source)
        (toWeekCalendar(FirstMostWeek(), Monday(), d)[:2] == toWeekDate(d)[:2]  #167 (line in Coconut source)
        for d in days))  #168 (line in Coconut source)
    assert all(  #170 (line in Coconut source)
        (fromWeekCalendarValid(first, start, *toWeekCalendar(first, start, d)) == Just(d)  #171 (line in Coconut source)
        and fromWeekCalendar(first, start, *toWeekCalendar(first, start, d)) == d  #172 (line in Coconut source)
        for d in days for first in (FirstWholeWeek(), FirstMostWeek()) for start in (  #173 (line in Coconut source)
            Sunday(), Friday())))  #174 (line in Coconut source)
    assert (  #177 (line in Coconut source)
        fromWeekCalendarValid(FirstMostWeek(), Monday(), 2024, 53, Monday()) == nothing)  #178 (line in Coconut source)
    assert (  #180 (line in Coconut source)
        dayOfWeek(fromWeekCalendar(FirstMostWeek(), Monday(), 2024, 53, Monday()))  #181 (line in Coconut source)
        == Monday())  #182 (line in Coconut source)
    assert (  #184 (line in Coconut source)
        fromWeekDateValid(2020, 53, 5) == Just(ymd(2021, 1, 1))  #185 (line in Coconut source)
        and fromWeekDateValid(2021, 53, 5) == nothing)  #186 (line in Coconut source)
    assert (  #188 (line in Coconut source)
        showWeekDate(ymd(2024, 1, 5)) == "2024-W01-5"  #189 (line in Coconut source)
        and showOrdinalDate(ymd(2024, 1, 5)) == "2024-005")  #190 (line in Coconut source)
    assert all(  #192 (line in Coconut source)
        (fromMondayStartWeek(toOrdinalDate(d)[0], *mondayStartWeek(d)) == d for d in days))  #193 (line in Coconut source)
    assert all(  #195 (line in Coconut source)
        (fromSundayStartWeek(toOrdinalDate(d)[0], *sundayStartWeek(d)) == d for d in days))  #196 (line in Coconut source)
    assert all(  #198 (line in Coconut source)
        (fromMondayStartWeekValid(toOrdinalDate(d)[0], *mondayStartWeek(d)) == Just(d)  #199 (line in Coconut source)
        for d in days))  #200 (line in Coconut source)
    assert (  #202 (line in Coconut source)
        fromSundayStartWeekValid(2024, 0, 0) == nothing  #203 (line in Coconut source)
        and fromSundayStartWeekValid(2024, 1, 7) == nothing)  #204 (line in Coconut source)



def test_calendar_durations():  #208 (line in Coconut source)
    assert (  #209 (line in Coconut source)
        diffGregorianDurationClip(ymd(2027, 3, 1), ymd(2027, 1, 31))  #210 (line in Coconut source)
        == CalendarDiffDays(1, 1))  #211 (line in Coconut source)
    assert (  #213 (line in Coconut source)
        diffGregorianDurationRollOver(ymd(2027, 3, 1), ymd(2027, 1, 31))  #214 (line in Coconut source)
        == CalendarDiffDays(0, 29))  #215 (line in Coconut source)
    assert (  #217 (line in Coconut source)
        show((_coconut_op_U3c_U3e)(calendarYear, calendarWeek)) == "P12M7D"  #218 (line in Coconut source)
        and mconcat([calendarDay,] * 3) == CalendarDiffDays(0, 3))  #219 (line in Coconut source)
    some = days[::97]  #221 (line in Coconut source)
    assert all(  #222 (line in Coconut source)
        (addGregorianDurationClip(diffGregorianDurationClip(a, b), b) == a  #223 (line in Coconut source)
        for a in some  #224 (line in Coconut source)
        for b in some))  #225 (line in Coconut source)
    assert all(  #227 (line in Coconut source)
        (addGregorianDurationRollOver(diffGregorianDurationRollOver(a, b), b) == a  #228 (line in Coconut source)
        for a in some  #229 (line in Coconut source)
        for b in some))  #230 (line in Coconut source)
    assert all(  #232 (line in Coconut source)
        (diffGregorianDurationClip(a, b).cdDays >= 0 for a in some for b in some if a >= b))  #233 (line in Coconut source)
    t0, t1 = (  #235 (line in Coconut source)
        UTCTime(ymd(2024, 1, 31), secondsToDiffTime(7200)),  #236 (line in Coconut source)
        UTCTime(ymd(2024, 3, 1), secondsToDiffTime(3600)))  #237 (line in Coconut source)
    diff = diffUTCDurationClip(t1, t0)  #239 (line in Coconut source)
    assert (  #240 (line in Coconut source)
        diff == CalendarDiffTime(1, secondsToNominalDiffTime(82800))  #241 (line in Coconut source)
        and addUTCDurationClip(diff, t0) == t1)  #242 (line in Coconut source)
    assert (  #244 (line in Coconut source)
        addUTCDurationClip(diffUTCDurationClip(t0, t1), t1) == t0  #245 (line in Coconut source)
        and show(diff) == "P1MT82800S")  #246 (line in Coconut source)
    assert scaleCalendarDiffTime(2, calendarTimeDays(calendarDay)) == calendarTimeTime(  #248 (line in Coconut source)
        secondsToNominalDiffTime(172800))  #249 (line in Coconut source)



def test_parts_of_days():  #253 (line in Coconut source)
    tz = hoursToTimeZone(-5)  #254 (line in Coconut source)
    assert utcToLocalTimeOfDay(tz, TimeOfDay(3, 30, 1)) == (-1, TimeOfDay(22, 30, 1))  #255 (line in Coconut source)
    assert localToUTCTimeOfDay(tz, TimeOfDay(22, 30, 1)) == (1, TimeOfDay(3, 30, 1))  #256 (line in Coconut source)
    assert timeToDaysAndTimeOfDay(secondsToNominalDiffTime(-1)) == (  #257 (line in Coconut source)
        -1, TimeOfDay(23, 59, 59))  #258 (line in Coconut source)
    assert (  #260 (line in Coconut source)
        daysAndTimeOfDayToTime(1, TimeOfDay(0, 0, 1)) == 86401  #261 (line in Coconut source)
        and diffTimeOfDay(midday, midnight) == 43200)  #262 (line in Coconut source)
    noon = LocalTime(ymd(2024, 1, 5), midday)  #264 (line in Coconut source)
    assert ut1ToLocalTime(90, localTimeToUT1(0, noon)) == LocalTime(  #265 (line in Coconut source)
        ymd(2024, 1, 5), TimeOfDay(18, 0, 0))  #266 (line in Coconut source)
    assert 0 < getTime_resolution <= 1  #268 (line in Coconut source)



def test_julian_and_easter():  #271 (line in Coconut source)
    assert (  #272 (line in Coconut source)
        toJulian(ymd(1582, 10, 15)) == (1582, 10, 5)  #273 (line in Coconut source)
        and showJulian(ymd(2024, 1, 14)) == "2024-01-01")  #274 (line in Coconut source)
    assert all((fromJulian(*toJulian(d)) == d for d in days[::7])) and fromJulianValid(1900, 2, 29) == Just(  #276 (line in Coconut source)
        ymd(1900, 3, 13))  #277 (line in Coconut source)
    leap = fromJulian(1900, 1, 31)  #279 (line in Coconut source)
    assert addJulianMonthsClip(1, leap) == fromJulian(1900, 2, 29) and addJulianMonthsRollOver(1, leap) == fromJulian(  #280 (line in Coconut source)
        1900, 3, 2)  #281 (line in Coconut source)
    assert diffJulianDurationClip(fromJulian(1900, 3, 1), leap) == CalendarDiffDays(1, 1)  #283 (line in Coconut source)
    assert [gregorianEaster(y) for y in (2000, 2008, 2023, 2024, 2025, 2038)] == [  #284 (line in Coconut source)
        ymd(2000, 4, 23),  #285 (line in Coconut source)
        ymd(2008, 3, 23),  #286 (line in Coconut source)
        ymd(2023, 4, 9),  #287 (line in Coconut source)
        ymd(2024, 3, 31),  #288 (line in Coconut source)
        ymd(2025, 4, 20),  #289 (line in Coconut source)
        ymd(2038, 4, 25)]  #290 (line in Coconut source)
    assert [orthodoxEaster(y) for y in (2023, 2024, 2025)] == [  #292 (line in Coconut source)
        ymd(2023, 4, 16), ymd(2024, 5, 5), ymd(2025, 4, 20)]  #293 (line in Coconut source)
    assert sundayAfter(ymd(2024, 3, 31)) == ymd(2024, 4, 7)  #295 (line in Coconut source)



def test_system_and_tai():  #298 (line in Coconut source)
    @_coconut_tco  #299 (line in Coconut source)
    def leap(day):  #299 (line in Coconut source)
        if day >= ymd(2015, 7, 1):  #300 (line in Coconut source)
            return _coconut_tail_call_of(Just)(37 if day >= ymd(2017, 1, 1) else 36)  #300 (line in Coconut source)
        return nothing  #300 (line in Coconut source)


    second = UTCTime(ymd(2016, 12, 31), secondsToDiffTime(86400))  #303 (line in Coconut source)
    after = UTCTime(ymd(2017, 1, 1), secondsToDiffTime(0))  #304 (line in Coconut source)
    assert (  #305 (line in Coconut source)
        utcDayLength(leap, ymd(2016, 12, 31)) == Just(86401)  #306 (line in Coconut source)
        and utcDayLength(leap, ymd(2000, 1, 1)) == nothing)  #307 (line in Coconut source)
    tais = list(catMaybes([utcToTAITime(leap, t) for t in (second, after)]))  #309 (line in Coconut source)
    assert diffAbsoluteTime(tais[1], tais[0]) == 1 and [taiToUTCTime(leap, t) for t in tais] == [  #310 (line in Coconut source)
        Just(second), Just(after)]  #311 (line in Coconut source)
    assert show(tais[1]) == "2017-01-01 00:00:37 TAI"  #313 (line in Coconut source)
    assert systemToUTCTime(MkSystemTime(0, 5)) == UTCTime(  #314 (line in Coconut source)
        ymd(1970, 1, 1), picosecondsToDiffTime(5000))  #315 (line in Coconut source)
    assert (  #317 (line in Coconut source)
        utcToSystemTime(second) == MkSystemTime(1483228799, 10**9)  #318 (line in Coconut source)
        and systemToUTCTime(utcToSystemTime(second)) == second)  #319 (line in Coconut source)
    assert (  #321 (line in Coconut source)
        truncateSystemTimeLeapSecond(utcToSystemTime(second))  #322 (line in Coconut source)
        == utcToSystemTime(after)  #323 (line in Coconut source)
        == MkSystemTime(1483228800, 0))  #324 (line in Coconut source)
    assert systemToPOSIXTime(MkSystemTime(1, 5 * 10**8)) == 1.5  #326 (line in Coconut source)
    assert show(systemToTAITime(MkSystemTime(1, 0))) == "1970-01-01 00:00:01 TAI"  #327 (line in Coconut source)
    assert (  #328 (line in Coconut source)
        abs(diffUTCTime((unIO)(getCurrentTime), systemToUTCTime((unIO)(getSystemTime))))  #329 (line in Coconut source)
        < 5)  #330 (line in Coconut source)
    assert [show((unIO)(io)).endswith(" TAI") for _, io in taiClock] == [  #332 (line in Coconut source)
        True for _ in taiClock]  #333 (line in Coconut source)



def test_format_more():  #337 (line in Coconut source)
    loc = defaultTimeLocale  #338 (line in Coconut source)
    assert formatTime(loc, "%B %Y", YearMonth(2024, 2)) == "February 2024"  #339 (line in Coconut source)
    t = secondsToNominalDiffTime(-90061.5)  #340 (line in Coconut source)
    assert (  #341 (line in Coconut source)
        formatTime(loc, "%dd %H:%M:%S %h %m %s %Es %ES", t)  #342 (line in Coconut source)
        == "-1d -01:-01:-01 -25 -1501 -90061 -90061.5 -1.5")  #343 (line in Coconut source)
    assert formatTime(loc, "%yy %Bm %Dd %ww", CalendarDiffDays(14, 10)) == "1y 02m 3d 1w"  #345 (line in Coconut source)
    with pytest.raises(ValueError):  #346 (line in Coconut source)
        formatTime(loc, "%H", YearMonth(2024, 2))  #347 (line in Coconut source)
    pairs = [("%Y-%m", "2024-02"), ("%d", "29")]  #348 (line in Coconut source)
    assert ((asTypeOf)(parseTimeMultipleM(Day, False, loc, pairs), nothing)) == Just(  #349 (line in Coconut source)
        ymd(2024, 2, 29))  #350 (line in Coconut source)
    assert readSTime(Day, True, loc, "%Y-%m-%d", "  2024-02-03 rest") == [  #352 (line in Coconut source)
        (ymd(2024, 2, 3), " rest"),]  #353 (line in Coconut source)
    assert (ymd(2024, 2, 3), "") in readP_to_S(  #355 (line in Coconut source)
        readPTime(Day, False, loc, "%F"), "2024-02-03")  #356 (line in Coconut source)
    noon = UTCTime(ymd(2024, 2, 3), secondsToDiffTime(43200))  #358 (line in Coconut source)
    assert formatTime(loc, rfc822DateFormat, noon) == "Sat,  3 Feb 2024 12:00:00 UTC"  #359 (line in Coconut source)



def test_iso8601_formats():  #362 (line in Coconut source)
    ext, basic = ExtendedFormat(), BasicFormat()  #363 (line in Coconut source)
    day, tod = ymd(2024, 1, 5), TimeOfDay(13, 4, 30)  #364 (line in Coconut source)
    cases = [  #365 (line in Coconut source)
        (calendarFormat(ext), day, "2024-01-05"),  #366 (line in Coconut source)
        (calendarFormat(basic), day, "20240105"),  #367 (line in Coconut source)
        (calendarFormat(ext), ymd(-5, 1, 5), "-0005-01-05"),  #368 (line in Coconut source)
        (expandedCalendarFormat(6, basic), day, "+0020240105"),  #369 (line in Coconut source)
        (ordinalDateFormat(ext), day, "2024-005"),  #370 (line in Coconut source)
        (weekDateFormat(ext), day, "2024-W01-5"),  #371 (line in Coconut source)
        (weekDateFormat(basic), day, "2024W015"),  #372 (line in Coconut source)
        (weekFormat(ext), (2024, 1), "2024-W01"),  #373 (line in Coconut source)
        (yearMonthFormat, (2024, 1), "2024-01"),  #374 (line in Coconut source)
        (timeOfDayFormat(basic), tod, "130430"),  #375 (line in Coconut source)
        (hourMinuteFormat(ext), tod, "13:04.5"),  #376 (line in Coconut source)
        (hourFormat, TimeOfDay(13, 30, 0), "13.5"),  #377 (line in Coconut source)
        (withTimeDesignator(hourFormat), midnight, "T00"),  #378 (line in Coconut source)
        (timeOffsetFormat(ext), minutesToTimeZone(-90), "-01:30"),  #379 (line in Coconut source)
        (timeOfDayAndOffsetFormat(basic), (tod, hoursToTimeZone(1)), "130430+0100"),  #380 (line in Coconut source)
        (durationDaysFormat, CalendarDiffDays(14, 3), "P1Y2M3D"),  #381 (line in Coconut source)
        (durationDaysFormat, CalendarDiffDays(0, 0), "P0D"), (  #382 (line in Coconut source)
            durationTimeFormat,  #384 (line in Coconut source)
            CalendarDiffTime(1, secondsToNominalDiffTime(90061.5)),  #385 (line in Coconut source)
            "P1M1DT1H1M1.5S"), (  #386 (line in Coconut source)
            durationTimeFormat,  #389 (line in Coconut source)
            CalendarDiffTime(0, secondsToNominalDiffTime(-60)),  #390 (line in Coconut source)
            "PT-1M"),  #391 (line in Coconut source)
        (alternativeDurationDaysFormat(ext), CalendarDiffDays(14, 3), "P0001-02-03"), (  #393 (line in Coconut source)
            alternativeDurationTimeFormat(basic),  #395 (line in Coconut source)
            CalendarDiffTime(14, secondsToNominalDiffTime(90061)),  #396 (line in Coconut source)
            "P00010201T010101"), (  #397 (line in Coconut source)
            intervalFormat(calendarFormat(ext), durationDaysFormat),  #400 (line in Coconut source)
            (day, CalendarDiffDays(1, 0)),  #401 (line in Coconut source)
            "2024-01-05/P1M"), (  #402 (line in Coconut source)
            recurringIntervalFormat(yearFormat, yearFormat),  #405 (line in Coconut source)
            (3, 1999, 2000),  #406 (line in Coconut source)
            "R3/1999/2000")]  #407 (line in Coconut source)
    assert [formatShow(fmt, x) for fmt, x, _ in cases] == [s for *_, s in cases]  #410 (line in Coconut source)
    assert [(asTypeOf)(formatParseM(fmt, s), nothing) for fmt, _, s in cases] == [  #411 (line in Coconut source)
        Just(x) for _, x, _ in cases]  #412 (line in Coconut source)
    assert ((asTypeOf)(formatParseM(durationDaysFormat, "P2W1D"), nothing)) == Just(  #414 (line in Coconut source)
        CalendarDiffDays(0, 15))  #415 (line in Coconut source)
    assert ((asTypeOf)(iso8601ParseM(TimeOfDay, "24:00:00"), nothing)) == Just(  #417 (line in Coconut source)
        TimeOfDay(24, 0, 0))  #418 (line in Coconut source)
    assert ((asTypeOf)(iso8601ParseM(Day, "2024-02-30"), Left(""))) == Left(  #420 (line in Coconut source)
        "no parse of '2024-02-30'")  #421 (line in Coconut source)
    assert all(  #423 (line in Coconut source)
        (((asTypeOf)(parseFormatExtension(calendarFormat, s), nothing)) == Just(day)  #424 (line in Coconut source)
        for s in ("2024-01-05", "20240105")))  #425 (line in Coconut source)
    assert iso8601Show(CalendarDiffDays(0, 3)) == "P3D"  #427 (line in Coconut source)
    with pytest.raises(ValueError):  #428 (line in Coconut source)
        formatShow(yearMonthFormat, (2024, -1))  #429 (line in Coconut source)
