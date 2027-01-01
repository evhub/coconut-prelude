#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xbea882b4

# Compiled with Coconut version 3.4.0-post_dev140
# This file was compiled from ../../prelude-source/tests/test_time.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for Data.Time (the time package)."""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev140', '39', True)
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



import datetime  #3 (line in Coconut source)
import os  #4 (line in Coconut source)
import random  #5 (line in Coconut source)
from fractions import Fraction  #6 (line in Coconut source)

import pytest  #8 (line in Coconut source)

from prelude import show  #10 (line in Coconut source)
from prelude import nothing  #10 (line in Coconut source)
from prelude import Just  #10 (line in Coconut source)
from prelude import asTypeOf  #10 (line in Coconut source)
from prelude import succ  #10 (line in Coconut source)
from prelude import enumFromTo  #10 (line in Coconut source)
from prelude import read  #10 (line in Coconut source)
from prelude.base.io import unIO  #11 (line in Coconut source)
from prelude.Data.Time import Day  #12 (line in Coconut source)
from prelude.Data.Time import fromGregorian  #12 (line in Coconut source)
from prelude.Data.Time import fromGregorianValid  #12 (line in Coconut source)
from prelude.Data.Time import toGregorian  #12 (line in Coconut source)
from prelude.Data.Time import addDays  #12 (line in Coconut source)
from prelude.Data.Time import diffDays  #12 (line in Coconut source)
from prelude.Data.Time import addGregorianMonthsClip  #12 (line in Coconut source)
from prelude.Data.Time import addGregorianMonthsRollOver  #12 (line in Coconut source)
from prelude.Data.Time import addGregorianYearsClip  #12 (line in Coconut source)
from prelude.Data.Time import gregorianMonthLength  #12 (line in Coconut source)
from prelude.Data.Time import isLeapYear  #12 (line in Coconut source)
from prelude.Data.Time import DayOfWeek  #12 (line in Coconut source)
from prelude.Data.Time import Monday  #12 (line in Coconut source)
from prelude.Data.Time import Friday  #12 (line in Coconut source)
from prelude.Data.Time import Sunday  #12 (line in Coconut source)
from prelude.Data.Time import dayOfWeek  #12 (line in Coconut source)
from prelude.Data.Time import firstDayOfWeekOnAfter  #12 (line in Coconut source)
from prelude.Data.Time import UTCTime  #12 (line in Coconut source)
from prelude.Data.Time import NominalDiffTime  #12 (line in Coconut source)
from prelude.Data.Time import secondsToDiffTime  #12 (line in Coconut source)
from prelude.Data.Time import secondsToNominalDiffTime  #12 (line in Coconut source)
from prelude.Data.Time import nominalDiffTimeToSeconds  #12 (line in Coconut source)
from prelude.Data.Time import nominalDay  #12 (line in Coconut source)
from prelude.Data.Time import addUTCTime  #12 (line in Coconut source)
from prelude.Data.Time import diffUTCTime  #12 (line in Coconut source)
from prelude.Data.Time import getCurrentTime  #12 (line in Coconut source)
from prelude.Data.Time import TimeOfDay  #12 (line in Coconut source)
from prelude.Data.Time import LocalTime  #12 (line in Coconut source)
from prelude.Data.Time import TimeZone  #12 (line in Coconut source)
from prelude.Data.Time import ZonedTime  #12 (line in Coconut source)
from prelude.Data.Time import midday  #12 (line in Coconut source)
from prelude.Data.Time import utc  #12 (line in Coconut source)
from prelude.Data.Time import hoursToTimeZone  #12 (line in Coconut source)
from prelude.Data.Time import utcToLocalTime  #12 (line in Coconut source)
from prelude.Data.Time import localTimeToUTC  #12 (line in Coconut source)
from prelude.Data.Time import utcToZonedTime  #12 (line in Coconut source)
from prelude.Data.Time import zonedTimeToUTC  #12 (line in Coconut source)
from prelude.Data.Time import timeToTimeOfDay  #12 (line in Coconut source)
from prelude.Data.Time import timeOfDayToTime  #12 (line in Coconut source)
from prelude.Data.Time import getZonedTime  #12 (line in Coconut source)
from prelude.Data.Time import formatTime  #12 (line in Coconut source)
from prelude.Data.Time import parseTimeM  #12 (line in Coconut source)
from prelude.Data.Time import parseTimeOrError  #12 (line in Coconut source)
from prelude.Data.Time import defaultTimeLocale  #12 (line in Coconut source)
from prelude.Data.Time import iso8601Show  #12 (line in Coconut source)
from prelude.Data.Time import iso8601ParseM  #12 (line in Coconut source)
from prelude.Data.Time.Calendar.OrdinalDate import toOrdinalDate  #60 (line in Coconut source)
from prelude.Data.Time.Calendar.OrdinalDate import sundayStartWeek  #60 (line in Coconut source)
from prelude.Data.Time.Calendar.OrdinalDate import mondayStartWeek  #60 (line in Coconut source)
from prelude.Data.Time.Calendar.WeekDate import toWeekDate  #65 (line in Coconut source)
from prelude.Data.Time.Calendar.WeekDate import fromWeekDate  #65 (line in Coconut source)
from prelude.Data.Time.Clock.POSIX import posixSecondsToUTCTime  #66 (line in Coconut source)
from prelude.Data.Time.Clock.POSIX import utcTimeToPOSIXSeconds  #66 (line in Coconut source)
from prelude.Data.Time.Clock.POSIX import getPOSIXTime  #66 (line in Coconut source)


@_coconut_tco  #73 (line in Coconut source)
def _t() -> UTCTime:  #73 (line in Coconut source)
    return _coconut_tail_call_of(UTCTime)(  #73 (line in Coconut source)
        fromGregorian(2024, 1, 5), secondsToDiffTime(13 * 3600 + 4 * 60 + 5) + Fraction(1, 4))  #74 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_t)  #73 (line in Coconut source)


def _check_calendar(d: datetime.date) -> None:  #78 (line in Coconut source)
    day = fromGregorian(d.year, d.month, d.day)  #79 (line in Coconut source)
    assert day.toModifiedJulianDay == d.toordinal() - 678576  #80 (line in Coconut source)
    assert toGregorian(day) == (d.year, d.month, d.day)  #81 (line in Coconut source)
    assert toOrdinalDate(day) == (d.year, d.timetuple().tm_yday)  #82 (line in Coconut source)
    assert (  #83 (line in Coconut source)
        toWeekDate(day) == tuple(d.isocalendar())  #84 (line in Coconut source)
        and fromWeekDate(*d.isocalendar()) == day)  #85 (line in Coconut source)
    assert sundayStartWeek(day) == (int(d.strftime("%U")), int(d.strftime("%w")))  #87 (line in Coconut source)
    assert mondayStartWeek(day) == (int(d.strftime("%W")), d.isoweekday())  #88 (line in Coconut source)
    # (Windows only knows about these since then)
    if os.name == "nt" and d.year < 1900:  #90 (line in Coconut source)
        return  #91 (line in Coconut source)
    assert formatTime(defaultTimeLocale, "%a %A %b %B %d %e %j %m %u %U %V %w %W %y %Y %G %D %F", day) == d.strftime(  #92 (line in Coconut source)
        "%a %A %b %B %d %e %j %m %u %U %V %w %W %y %Y %G %D %F")  #93 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_check_calendar)  #78 (line in Coconut source)


def test_calendar_matches_python() -> None:  #97 (line in Coconut source)
    rng = random.Random(0)  #98 (line in Coconut source)
    # from 1000 (strftime doesn't zero-pad earlier years, but %Y does)
    ((  #100 (line in Coconut source)
        consume)(  #103 (line in Coconut source)
        (map)(_check_calendar,  #102 (line in Coconut source)
        (datetime.date.fromordinal(rng.randint(364878, 3652059)) for _ in range(500)))))  #101 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_calendar_matches_python)  #97 (line in Coconut source)


def test_calendar_arithmetic() -> None:  #107 (line in Coconut source)
    assert show(fromGregorian(2024, 2, 30)) == "2024-02-29"  #108 (line in Coconut source)
    assert fromGregorianValid(2023, 2, 29) == nothing  #109 (line in Coconut source)
    assert (  #110 (line in Coconut source)
        show(fromGregorian(-5, 3, 1)) == "-0005-03-01"  #111 (line in Coconut source)
        and toGregorian(fromGregorian(-5, 3, 1)) == (-5, 3, 1))  #112 (line in Coconut source)
    jan31 = fromGregorian(2024, 1, 31)  #114 (line in Coconut source)
    assert show(addGregorianMonthsClip(1, jan31)) == "2024-02-29"  #115 (line in Coconut source)
    assert show(addGregorianMonthsRollOver(1, jan31)) == "2024-03-02"  #116 (line in Coconut source)
    assert show(addGregorianYearsClip(1, fromGregorian(2024, 2, 29))) == "2025-02-28"  #117 (line in Coconut source)
    assert diffDays(addDays(100, jan31), jan31) == 100  #118 (line in Coconut source)
    assert (  #119 (line in Coconut source)
        gregorianMonthLength(1900, 2) == 28 and isLeapYear(2000) and not isLeapYear(1900))  #120 (line in Coconut source)
    assert [show(d) for d in enumFromTo(fromGregorian(2024, 2, 28), fromGregorian(2024, 3, 1))] == [  #122 (line in Coconut source)
        "2024-02-28", "2024-02-29", "2024-03-01"]  #123 (line in Coconut source)
    assert fromGregorian(2024, 1, 1) < fromGregorian(2024, 1, 2)  #125 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_calendar_arithmetic)  #107 (line in Coconut source)


def test_day_of_week() -> None:  #128 (line in Coconut source)
    assert dayOfWeek(fromGregorian(2024, 1, 1)) == Monday()  #129 (line in Coconut source)
    assert succ(Sunday()) == Monday()  #130 (line in Coconut source)
    assert (  #131 (line in Coconut source)
        show(firstDayOfWeekOnAfter(Friday(), fromGregorian(2024, 1, 1))) == "2024-01-05")  #132 (line in Coconut source)
    assert read("Friday", DayOfWeek) == Friday() and Monday() < Sunday()  #134 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_day_of_week)  #128 (line in Coconut source)


def test_clock() -> None:  #137 (line in Coconut source)
    t = _t()  #138 (line in Coconut source)
    assert show(t) == "2024-01-05 13:04:05.25 UTC"  #139 (line in Coconut source)
    assert show(addUTCTime(nominalDay, t)) == "2024-01-06 13:04:05.25 UTC"  #140 (line in Coconut source)
    assert (  #141 (line in Coconut source)
        diffUTCTime(addUTCTime(90, t), t) == 90  #142 (line in Coconut source)
        and show(diffUTCTime(addUTCTime(90, t), t)) == "90s")  #143 (line in Coconut source)
    assert (  #145 (line in Coconut source)
        show(secondsToNominalDiffTime(1.5) * 2) == "3s"  #146 (line in Coconut source)
        and show(nominalDay / 3) == "28800s")  #147 (line in Coconut source)
    assert show(-secondsToDiffTime(1) / 3) == "-0.333333333334s"  #149 (line in Coconut source)
    assert (  #150 (line in Coconut source)
        nominalDiffTimeToSeconds(secondsToNominalDiffTime(Fraction(3, 2)))  #151 (line in Coconut source)
        == Fraction(3, 2))  #152 (line in Coconut source)
    assert (  #154 (line in Coconut source)
        float(secondsToNominalDiffTime(Fraction(3, 2))) == 1.5  #155 (line in Coconut source)
        and abs(-secondsToDiffTime(2)) == 2)  #156 (line in Coconut source)
    assert (  #158 (line in Coconut source)
        show(UTCTime(fromGregorian(2016, 12, 31), secondsToDiffTime(86400)))  #159 (line in Coconut source)
        == "2016-12-31 23:59:60 UTC")  #160 (line in Coconut source)
    assert (  #162 (line in Coconut source)
        utcTimeToPOSIXSeconds(UTCTime(fromGregorian(2000, 1, 1), secondsToDiffTime(0)))  #163 (line in Coconut source)
        == 946684800)  #164 (line in Coconut source)
    assert posixSecondsToUTCTime(secondsToNominalDiffTime(0)) == UTCTime(  #166 (line in Coconut source)
        fromGregorian(1970, 1, 1), secondsToDiffTime(0))  #167 (line in Coconut source)
    now = unIO(getCurrentTime)  #169 (line in Coconut source)
    assert abs(float(utcTimeToPOSIXSeconds(now)) - float(unIO(getPOSIXTime))) < 5  #170 (line in Coconut source)
    assert (isinstance)(unIO(getPOSIXTime), NominalDiffTime)  #171 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_clock)  #137 (line in Coconut source)


def test_local_time() -> None:  #174 (line in Coconut source)
    t = _t()  #175 (line in Coconut source)
    tz = hoursToTimeZone(-5)  #176 (line in Coconut source)
    local = utcToLocalTime(tz, t)  #177 (line in Coconut source)
    assert show(local) == "2024-01-05 08:04:05.25" and localTimeToUTC(tz, local) == t  #178 (line in Coconut source)
    assert show(utcToZonedTime(tz, t)) == "2024-01-05 08:04:05.25 -0500"  #179 (line in Coconut source)
    assert (  #180 (line in Coconut source)
        show(utcToZonedTime(TimeZone(330, False, "IST"), t))  #181 (line in Coconut source)
        == "2024-01-05 18:34:05.25 IST")  #182 (line in Coconut source)
    assert zonedTimeToUTC(utcToZonedTime(tz, t)) == t  #184 (line in Coconut source)
    assert show(timeToTimeOfDay(secondsToDiffTime(3661))) == "01:01:01"  #185 (line in Coconut source)
    assert timeOfDayToTime(TimeOfDay(1, 1, 1.5)) == 3661.5  #186 (line in Coconut source)
    assert (  #187 (line in Coconut source)
        show(midday) == "12:00:00"  #188 (line in Coconut source)
        and show(utc) == "UTC"  #189 (line in Coconut source)
        and show(hoursToTimeZone(5)) == "+0500")  #190 (line in Coconut source)
    assert (isinstance)(unIO(getZonedTime), ZonedTime)  #192 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_local_time)  #174 (line in Coconut source)


def test_format() -> None:  #195 (line in Coconut source)
    t = _t()  #196 (line in Coconut source)
    fmt = "%A, %B %-d %Y at %H:%M:%S%Q %p %Z %z | %c | %T %R %r | %^a %#B %_m %10Y %s %%"  #197 (line in Coconut source)
    assert formatTime(defaultTimeLocale, fmt, t) == (  #198 (line in Coconut source)
        "Friday, January 5 2024 at 13:04:05.25 PM UTC +0000 | Fri Jan  5 13:04:05 UTC 2024 | 13:04:05 13:04 01:04:05 PM"  #199 (line in Coconut source)
        + " | FRI january  1 0000002024 1704459845 %")  #200 (line in Coconut source)
    zt = utcToZonedTime(hoursToTimeZone(-5), t)  #202 (line in Coconut source)
    assert formatTime(defaultTimeLocale, "%H:%M %Ez", zt) == "08:04 -05:00"  #203 (line in Coconut source)
    assert iso8601Show(t) == "2024-01-05T13:04:05.25Z"  #204 (line in Coconut source)
    assert iso8601Show(zt) == "2024-01-05T08:04:05.25-05:00"  #205 (line in Coconut source)
    assert (  #206 (line in Coconut source)
        iso8601Show(fromGregorian(2024, 1, 5)) == "2024-01-05"  #207 (line in Coconut source)
        and iso8601Show(midday) == "12:00:00")  #208 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_format)  #195 (line in Coconut source)


def test_parse() -> None:  #212 (line in Coconut source)
    L = defaultTimeLocale  #213 (line in Coconut source)
    assert (  #214 (line in Coconut source)
        ((asTypeOf)(parseTimeM(Day, True, L, "%Y-%m-%d", " 2024-01-05 "), nothing))  #215 (line in Coconut source)
        == Just(fromGregorian(2024, 1, 5)))  #216 (line in Coconut source)
    assert (  #218 (line in Coconut source)
        ((asTypeOf)(parseTimeM(Day, True, L, "%Y-%m-%d", "2024-02-30"), nothing))  #219 (line in Coconut source)
        == nothing)  #220 (line in Coconut source)
    assert (  #222 (line in Coconut source)
        ((asTypeOf)(parseTimeM(Day, False, L, "%Y-%m-%d", " 2024-01-05"), nothing))  #223 (line in Coconut source)
        == nothing)  #224 (line in Coconut source)
    assert (  #226 (line in Coconut source)
        parseTimeOrError(  #227 (line in Coconut source)
            UTCTime, True, L, "%Y-%m-%dT%H:%M:%S%Q%z", "2024-01-05T08:04:05.25-0500")  #228 (line in Coconut source)
        == _t())  #230 (line in Coconut source)
    assert (  #232 (line in Coconut source)
        show(  #233 (line in Coconut source)
            parseTimeOrError(  #234 (line in Coconut source)
                ZonedTime,  #235 (line in Coconut source)
                True,  #236 (line in Coconut source)
                L,  #237 (line in Coconut source)
                "%a %b %e %H:%M:%S %Z %Y",  #238 (line in Coconut source)
                "Fri Jan  5 13:04:05 EST 2024"))  #239 (line in Coconut source)
        == "2024-01-05 13:04:05 EST")  #242 (line in Coconut source)
    assert (  #244 (line in Coconut source)
        show(  #245 (line in Coconut source)
            parseTimeOrError(  #246 (line in Coconut source)
                LocalTime, True, L, "%d/%m/%Y %I:%M %p", "05/01/2024 01:04 pm"))  #247 (line in Coconut source)
        == "2024-01-05 13:04:00")  #250 (line in Coconut source)
    assert show(parseTimeOrError(TimeOfDay, True, L, "%T", "23:59:60")) == "23:59:60"  #252 (line in Coconut source)
    assert (  #253 (line in Coconut source)
        show(parseTimeOrError(UTCTime, True, L, "%s", "1704459845"))  #254 (line in Coconut source)
        == "2024-01-05 13:04:05 UTC")  #255 (line in Coconut source)
    assert (  #257 (line in Coconut source)
        show(parseTimeOrError(Day, True, L, "%G-W%V-%u", "2024-W01-5")) == "2024-01-05")  #258 (line in Coconut source)
    assert show(parseTimeOrError(Day, True, L, "%Y %j", "2024 366")) == "2024-12-31"  #260 (line in Coconut source)
    assert (  #261 (line in Coconut source)
        show(parseTimeOrError(Day, True, L, "%B %d, %Y", "february 29, 2024"))  #262 (line in Coconut source)
        == "2024-02-29")  #263 (line in Coconut source)
    assert show(parseTimeOrError(Day, True, L, "%y-%m-%d", "69-01-01")) == "1969-01-01"  #265 (line in Coconut source)
    assert show(parseTimeOrError(Day, True, L, "%y-%m-%d", "68-01-01")) == "2068-01-01"  #266 (line in Coconut source)
    assert (  #267 (line in Coconut source)
        ((asTypeOf)(iso8601ParseM(UTCTime, "2024-01-05T13:04:05.25Z"), nothing))  #268 (line in Coconut source)
        == Just(_t()))  #269 (line in Coconut source)
    assert ((asTypeOf)(iso8601ParseM(TimeZone, "+05:30"), nothing)) == Just(  #271 (line in Coconut source)
        TimeZone(330, False, ""))  #272 (line in Coconut source)
    with pytest.raises(ValueError):  #274 (line in Coconut source)
        parseTimeOrError(Day, True, L, "%Y-%m-%d", "yesterday")  #275 (line in Coconut source)
    times = [_t(), fromGregorian(1999, 12, 31), utcToZonedTime(hoursToTimeZone(3), _t())]  #276 (line in Coconut source)
    assert (  #277 (line in Coconut source)
        [(asTypeOf)(iso8601ParseM(type(t), iso8601Show(t)), nothing) for t in times]  #278 (line in Coconut source)
        == [Just(t) for t in times])  #279 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_parse)  #212 (line in Coconut source)
