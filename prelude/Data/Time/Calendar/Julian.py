#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xa2bf6c8

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../../prelude-source/Data/Time/Calendar/Julian.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Time.Calendar.Julian: the Julian calendar, in which every fourth year
is a leap year.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-3])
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



from prelude.base.types import Maybe  #6 (line in Coconut source)
from prelude.base.types import Just  #6 (line in Coconut source)
from prelude.base.types import nothing  #6 (line in Coconut source)
from prelude.Data.Time.Calendar import Year  #7 (line in Coconut source)
from prelude.Data.Time.Calendar import MonthOfYear  #7 (line in Coconut source)
from prelude.Data.Time.Calendar import DayOfMonth  #7 (line in Coconut source)
from prelude.Data.Time.Calendar import DayOfYear  #7 (line in Coconut source)
from prelude.Data.Time.Calendar import Day  #7 (line in Coconut source)
from prelude.Data.Time.Calendar import CalendarDiffDays  #7 (line in Coconut source)
from prelude.Data.Time.Calendar import addDays  #7 (line in Coconut source)
from prelude.Data.Time.Calendar import _clip  #7 (line in Coconut source)
from prelude.Data.Time.Calendar import _diff_months  #7 (line in Coconut source)
from prelude.Data.Time.Calendar import _show_year  #7 (line in Coconut source)
from prelude.Data.Time.Calendar.MonthDay import dayOfYearToMonthAndDay  #19 (line in Coconut source)
from prelude.Data.Time.Calendar.MonthDay import monthAndDayToDayOfYear  #19 (line in Coconut source)
from prelude.Data.Time.Calendar.MonthDay import monthLength  #19 (line in Coconut source)


def isJulianLeapYear(year: int) -> bool:  #26 (line in Coconut source)
    """
    isJulianLeapYear :: Year -> Bool
    """  #29 (line in Coconut source)
    return year % 4 == 0  #30 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isJulianLeapYear)  #26 (line in Coconut source)


def _julian_year_length(year: int) -> int:  #33 (line in Coconut source)
    return 366 if isJulianLeapYear(year) else 365  #33 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_julian_year_length)  #33 (line in Coconut source)


def toJulianYearAndDay(day: Day) -> (_coconut.typing.Tuple[int, int]):  #36 (line in Coconut source)
    """
    toJulianYearAndDay :: Day -> (Year, DayOfYear)
    """  #39 (line in Coconut source)
    _coconut_where_quad_0, _coconut_where_d_0 = divmod(day.toModifiedJulianDay + 678577, 1461)  #41 (line in Coconut source)
    _coconut_where_y_0 = min(_coconut_where_d_0 // 365, 3)  #42 (line in Coconut source)


    return (_coconut_where_quad_0 * 4 + _coconut_where_y_0 + 1, _coconut_where_d_0 - _coconut_where_y_0 * 365 + 1)  #40 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(toJulianYearAndDay)  #36 (line in Coconut source)


@_coconut_tco  #45 (line in Coconut source)
def fromJulianYearAndDay(year: int, day_of_year: int) -> Day:  #45 (line in Coconut source)
    """
    fromJulianYearAndDay :: Year -> DayOfYear -> Day
    -- the day is clipped to the year's length
    """  #49 (line in Coconut source)
    _coconut_where_y_1 = year - 1  #53 (line in Coconut source)


    return _coconut_tail_call_of(Day)(  #50 (line in Coconut source)
        _clip(1, _julian_year_length(year), day_of_year) + 365 * _coconut_where_y_1 + _coconut_where_y_1 // 4 - 678578)  #51 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromJulianYearAndDay)  #45 (line in Coconut source)


@_coconut_tco  #56 (line in Coconut source)
def fromJulianYearAndDayValid(year: int, day_of_year: int) -> Maybe[Day]:  #56 (line in Coconut source)
    """
    fromJulianYearAndDayValid :: Year -> DayOfYear -> Maybe Day
    """  #59 (line in Coconut source)
    if 1 <= day_of_year <= _julian_year_length(year):  #62 (line in Coconut source)
        return _coconut_tail_call_of(Just)(fromJulianYearAndDay(year, day_of_year))  #61 (line in Coconut source)
    return nothing  #63 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromJulianYearAndDayValid)  #56 (line in Coconut source)


def showJulianYearAndDay(day: Day) -> str:  #67 (line in Coconut source)
    """
    showJulianYearAndDay :: Day -> String
    """  #70 (line in Coconut source)
    _coconut_where_year_0, _coconut_where_n_0 = toJulianYearAndDay(day)  #72 (line in Coconut source)


    return f"{_show_year(_coconut_where_year_0)}-{_coconut_where_n_0:03d}"  #71 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(showJulianYearAndDay)  #67 (line in Coconut source)


@_coconut_tco  #75 (line in Coconut source)
def julianMonthLength(year: int, month: int) -> int:  #75 (line in Coconut source)
    """
    julianMonthLength :: Year -> MonthOfYear -> DayOfMonth
    """  #78 (line in Coconut source)
    return _coconut_tail_call_of(monthLength)(isJulianLeapYear(year), month)  #79 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(julianMonthLength)  #75 (line in Coconut source)


def toJulian(day: Day) -> (_coconut.typing.Tuple[int, int, int]):  #82 (line in Coconut source)
    """
    toJulian :: Day -> (Year, MonthOfYear, DayOfMonth)
    """  #85 (line in Coconut source)
    _coconut_where_year_1, _coconut_where_n_1 = toJulianYearAndDay(day)  #87 (line in Coconut source)
    _coconut_where_month_0, _coconut_where_d_1 = dayOfYearToMonthAndDay(isJulianLeapYear(_coconut_where_year_1), _coconut_where_n_1)  #88 (line in Coconut source)


    return (_coconut_where_year_1, _coconut_where_month_0, _coconut_where_d_1)  #86 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(toJulian)  #82 (line in Coconut source)


@_coconut_tco  #91 (line in Coconut source)
def fromJulian(year: int, month: int, day: int) -> Day:  #91 (line in Coconut source)
    """
    fromJulian :: Year -> MonthOfYear -> DayOfMonth -> Day
    -- clips the month and the day
    """  #95 (line in Coconut source)
    return _coconut_tail_call_of(fromJulianYearAndDay)(  #96 (line in Coconut source)
        year, monthAndDayToDayOfYear(isJulianLeapYear(year), month, day))  #97 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromJulian)  #91 (line in Coconut source)


JulianYearDay = fromJulianYearAndDay  #101 (line in Coconut source)
JulianYearMonthDay = fromJulian  #102 (line in Coconut source)


@_coconut_tco  #105 (line in Coconut source)
def fromJulianValid(year: int, month: int, day: int) -> Maybe[Day]:  #105 (line in Coconut source)
    """
    fromJulianValid :: Year -> MonthOfYear -> DayOfMonth -> Maybe Day
    """  #108 (line in Coconut source)
    if 1 <= month <= 12 and 1 <= day <= julianMonthLength(year, month):  #111 (line in Coconut source)
        return _coconut_tail_call_of(Just)(fromJulian(year, month, day))  #110 (line in Coconut source)
    return nothing  #112 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromJulianValid)  #105 (line in Coconut source)


def showJulian(day: Day) -> str:  #116 (line in Coconut source)
    """
    showJulian :: Day -> String
    """  #119 (line in Coconut source)
    _coconut_where_year_2, _coconut_where_month_1, _coconut_where_d_2 = toJulian(day)  #121 (line in Coconut source)


    return f"{_show_year(_coconut_where_year_2)}-{_coconut_where_month_1:02d}-{_coconut_where_d_2:02d}"  #120 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(showJulian)  #116 (line in Coconut source)


def _add_months(n: int, day: Day) -> (_coconut.typing.Tuple[int, int, int]):  #124 (line in Coconut source)
    _coconut_where_y_2, _coconut_where_m_0, _coconut_where_d_3 = toJulian(day)  #126 (line in Coconut source)
    _coconut_where_year_3, _coconut_where_month_2 = divmod(_coconut_where_y_2 * 12 + _coconut_where_m_0 - 1 + n, 12)  #127 (line in Coconut source)


    return (_coconut_where_year_3, _coconut_where_month_2 + 1, _coconut_where_d_3)  #125 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_add_months)  #124 (line in Coconut source)


@_coconut_tco  #130 (line in Coconut source)
def addJulianMonthsClip(n: int, day: Day) -> Day:  #130 (line in Coconut source)
    """
    addJulianMonthsClip :: Integer -> Day -> Day
    """  #133 (line in Coconut source)
    return _coconut_tail_call_of(fromJulian)(*_add_months(n, day))  #134 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(addJulianMonthsClip)  #130 (line in Coconut source)


@_coconut_tco  #137 (line in Coconut source)
def addJulianMonthsRollOver(n: int, day: Day) -> Day:  #137 (line in Coconut source)
    """
    addJulianMonthsRollOver :: Integer -> Day -> Day
    """  #140 (line in Coconut source)
    _coconut_where_y_3, _coconut_where_m_1, _coconut_where_d_4 = _add_months(n, day)  #142 (line in Coconut source)


    return _coconut_tail_call_of(addDays)(_coconut_where_d_4 - 1, fromJulian(_coconut_where_y_3, _coconut_where_m_1, 1))  #141 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(addJulianMonthsRollOver)  #137 (line in Coconut source)


@_coconut_tco  #145 (line in Coconut source)
def addJulianYearsClip(n: int, day: Day) -> Day:  #145 (line in Coconut source)
    """
    addJulianYearsClip :: Integer -> Day -> Day
    """  #148 (line in Coconut source)
    return _coconut_tail_call_of(addJulianMonthsClip)(n * 12, day)  #149 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(addJulianYearsClip)  #145 (line in Coconut source)


@_coconut_tco  #152 (line in Coconut source)
def addJulianYearsRollOver(n: int, day: Day) -> Day:  #152 (line in Coconut source)
    """
    addJulianYearsRollOver :: Integer -> Day -> Day
    """  #155 (line in Coconut source)
    return _coconut_tail_call_of(addJulianMonthsRollOver)(n * 12, day)  #156 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(addJulianYearsRollOver)  #152 (line in Coconut source)


@_coconut_tco  #159 (line in Coconut source)
def addJulianDurationClip(d: CalendarDiffDays, day: Day) -> Day:  #159 (line in Coconut source)
    """
    addJulianDurationClip :: CalendarDiffDays -> Day -> Day
    """  #162 (line in Coconut source)
    return _coconut_tail_call_of(addDays)(d.cdDays, addJulianMonthsClip(d.cdMonths, day))  #163 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(addJulianDurationClip)  #159 (line in Coconut source)


@_coconut_tco  #166 (line in Coconut source)
def addJulianDurationRollOver(d: CalendarDiffDays, day: Day) -> Day:  #166 (line in Coconut source)
    """
    addJulianDurationRollOver :: CalendarDiffDays -> Day -> Day
    """  #169 (line in Coconut source)
    return _coconut_tail_call_of(addDays)(d.cdDays, addJulianMonthsRollOver(d.cdMonths, day))  #170 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(addJulianDurationRollOver)  #166 (line in Coconut source)


@_coconut_tco  #173 (line in Coconut source)
def diffJulianDurationClip(day2: Day, day1: Day) -> CalendarDiffDays:  #173 (line in Coconut source)
    """
    diffJulianDurationClip :: Day -> Day -> CalendarDiffDays
    """  #176 (line in Coconut source)
    return _coconut_tail_call_of(_diff_months)(toJulian, addJulianMonthsClip, day2, day1)  #177 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(diffJulianDurationClip)  #173 (line in Coconut source)


@_coconut_tco  #180 (line in Coconut source)
def diffJulianDurationRollOver(day2: Day, day1: Day) -> CalendarDiffDays:  #180 (line in Coconut source)
    """
    diffJulianDurationRollOver :: Day -> Day -> CalendarDiffDays
    """  #183 (line in Coconut source)
    return _coconut_tail_call_of(_diff_months)(toJulian, addJulianMonthsRollOver, day2, day1)  #184 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(diffJulianDurationRollOver)  #180 (line in Coconut source)


__all__ = [  #187 (line in Coconut source)
    "Year",  #188 (line in Coconut source)
    "MonthOfYear",  #189 (line in Coconut source)
    "DayOfMonth",  #190 (line in Coconut source)
    "DayOfYear",  #191 (line in Coconut source)
    "isJulianLeapYear",  #192 (line in Coconut source)
    "JulianYearDay",  #193 (line in Coconut source)
    "toJulianYearAndDay",  #194 (line in Coconut source)
    "fromJulianYearAndDay",  #195 (line in Coconut source)
    "fromJulianYearAndDayValid",  #196 (line in Coconut source)
    "showJulianYearAndDay",  #197 (line in Coconut source)
    "JulianYearMonthDay",  #198 (line in Coconut source)
    "toJulian",  #199 (line in Coconut source)
    "fromJulian",  #200 (line in Coconut source)
    "fromJulianValid",  #201 (line in Coconut source)
    "showJulian",  #202 (line in Coconut source)
    "julianMonthLength",  #203 (line in Coconut source)
    "addJulianMonthsClip",  #204 (line in Coconut source)
    "addJulianMonthsRollOver",  #205 (line in Coconut source)
    "addJulianYearsClip",  #206 (line in Coconut source)
    "addJulianYearsRollOver",  #207 (line in Coconut source)
    "addJulianDurationClip",  #208 (line in Coconut source)
    "addJulianDurationRollOver",  #209 (line in Coconut source)
    "diffJulianDurationClip",  #210 (line in Coconut source)
    "diffJulianDurationRollOver"]  #211 (line in Coconut source)
