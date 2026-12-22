#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x34448e69

# Compiled with Coconut version 3.4.0-post_dev10
# This file was compiled from ../../../../prelude-source/Data/Time/Calendar/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Time.Calendar: days in the proleptic Gregorian calendar (the time
package). A Day is a count of days, its Modified Julian Day number (day 0
is 1858-11-17), so it has no year limits, unlike Python's date.

    fromGregorian(2024, 2, 30) == fromGregorian(2024, 2, 29)  # days clip
    addGregorianMonthsClip(1, fromGregorian(2024, 1, 31))  # 2024-02-29
    dayOfWeek(fromGregorian(2024, 1, 1)) == Monday()
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev10', '39', True)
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
if _coconut_pop_path:
    _coconut_sys.path.pop(0)
    _coconut_loaded_header = _coconut_sys.modules.get('__coconut__')
    if _coconut_loaded_header is not None:
        _coconut_headers = _coconut_sys.__dict__.setdefault("_coconut_headers", {})
        _coconut_headers.setdefault(getattr(_coconut_loaded_header, "_coconut_header_info", None), _coconut_loaded_header)
        _coconut_headers.setdefault(_coconut_os.path.dirname(getattr(_coconut_loaded_header, "__file__", None) or ""), _coconut_loaded_header)
if _coconut_other_header is not None:
    _coconut_sys.modules['__coconut__'] = _coconut_other_header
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



if TYPE_CHECKING:  #11 (line in Coconut source)
    import typing as T  #11 (line in Coconut source)
else:  #11 (line in Coconut source)
    try:  #11 (line in Coconut source)
        T = _coconut.typing  #11 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #11 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #11 (line in Coconut source)

from prelude.base.types import Maybe  #13 (line in Coconut source)
from prelude.base.types import Just  #13 (line in Coconut source)
from prelude.base.types import nothing  #13 (line in Coconut source)
from prelude.util import deriving  #14 (line in Coconut source)


class Day(_coconut.typing.NamedTuple("Day", [("toModifiedJulianDay", 'int')])):  #17 (line in Coconut source)
    """
    newtype Day = ModifiedJulianDay {toModifiedJulianDay :: Integer}
    -- shown as YYYY-MM-DD; Days are ordered, and Enum steps by days
    """  #21 (line in Coconut source)
    __slots__ = ()  #17 (line in Coconut source)
    _coconut_is_data = True  #17 (line in Coconut source)
    __match_args__ = ('toModifiedJulianDay',)  #17 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #17 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #17 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #17 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #17 (line in Coconut source)
    def __eq__(self, other):  #17 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #17 (line in Coconut source)
    def __hash__(self):  #17 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #17 (line in Coconut source)
    if not TYPE_CHECKING:  #17 (line in Coconut source)
        toModifiedJulianDay: int  #17 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #17 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #17 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #17 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #17 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #17 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (toModifiedJulianDay,) = _coconut.data_field_getters(1)  #17 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #17 (line in Coconut source)

    @_coconut_tco  #22 (line in Coconut source)
    def __show__(self) -> str:  #22 (line in Coconut source)
        return _coconut_tail_call_of(showGregorian)(self)  #22 (line in Coconut source)


    def __fromEnum__(self) -> int:  #24 (line in Coconut source)
        return self.toModifiedJulianDay  #24 (line in Coconut source)


    @staticmethod  #26 (line in Coconut source)
    @_coconut_tco  #27 (line in Coconut source)
    def __toEnum__(n: int) -> Day:  #27 (line in Coconut source)
        return _coconut_tail_call_of(Day)(n)  #27 (line in Coconut source)


#: ModifiedJulianDay :: Integer -> Day

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('toModifiedJulianDay',))  #27 (line in Coconut source)

ModifiedJulianDay = Day  #31 (line in Coconut source)

toModifiedJulianDay = ((lambda _coconut_obj: _coconut_obj.toModifiedJulianDay) if TYPE_CHECKING else _coconut.operator.attrgetter("toModifiedJulianDay"))  #33 (line in Coconut source)


def isLeapYear(year: int) -> bool:  #36 (line in Coconut source)
    """
    isLeapYear :: Integer -> Bool
    """  #39 (line in Coconut source)
    return year % 4 == 0 and (year % 100 != 0 or year % 400 == 0)  #40 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isLeapYear)  #36 (line in Coconut source)


def _month_lengths(leap: bool) -> T.List[int]:  #43 (line in Coconut source)
    return [31, 29 if leap else 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]  #43 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_month_lengths)  #43 (line in Coconut source)


def _clip(lo: int, hi: int, x: int) -> int:  #46 (line in Coconut source)
    return max(lo, min(hi, x))  #46 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_clip)  #46 (line in Coconut source)


def _year_length(year: int) -> int:  #49 (line in Coconut source)
    return 366 if isLeapYear(year) else 365  #49 (line in Coconut source)


# Ordinal dates (year and day of the year):


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_year_length)  #49 (line in Coconut source)


def toOrdinalDate(day: Day) -> (_coconut.typing.Tuple[int, int]):  #55 (line in Coconut source)
    """
    import Data.Time.Calendar.OrdinalDate
    toOrdinalDate :: Day -> (Year, DayOfYear)
    """  #59 (line in Coconut source)
    _coconut_where_quadcent_0, _coconut_where_b_0 = divmod(day.toModifiedJulianDay + 678575, 146097)  #61 (line in Coconut source)
    _coconut_where_cent_0 = min(_coconut_where_b_0 // 36524, 3)  #62 (line in Coconut source)
    _coconut_where_quad_0, _coconut_where_d_0 = divmod(_coconut_where_b_0 - _coconut_where_cent_0 * 36524, 1461)  #63 (line in Coconut source)
    _coconut_where_y_0 = min(_coconut_where_d_0 // 365, 3)  #64 (line in Coconut source)


    return (_coconut_where_quadcent_0 * 400 + _coconut_where_cent_0 * 100 + _coconut_where_quad_0 * 4 + _coconut_where_y_0 + 1, _coconut_where_d_0 - _coconut_where_y_0 * 365 + 1)  #60 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toOrdinalDate)  #55 (line in Coconut source)


def fromOrdinalDate(year: int, day_of_year: int) -> Day:  #67 (line in Coconut source)
    """
    import Data.Time.Calendar.OrdinalDate
    fromOrdinalDate :: Year -> DayOfYear -> Day
    -- clips the day to the year
    """  #72 (line in Coconut source)
    _coconut_where_y_1 = year - 1  #74 (line in Coconut source)


    return Day(_clip(1, _year_length(year), day_of_year) + 365 * _coconut_where_y_1 + _coconut_where_y_1 // 4 - _coconut_where_y_1 // 100 + _coconut_where_y_1 // 400 - 678576)  #73 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromOrdinalDate)  #67 (line in Coconut source)


@_coconut_tco  #73 (line in Coconut source)
def fromOrdinalDateValid(year: int, day_of_year: int) -> Maybe:  #77 (line in Coconut source)
    """
    import Data.Time.Calendar.OrdinalDate
    fromOrdinalDateValid :: Year -> DayOfYear -> Maybe Day
    """  #81 (line in Coconut source)
    if 1 <= day_of_year <= _year_length(year):  #82 (line in Coconut source)
        return _coconut_tail_call_of(Just)(fromOrdinalDate(year, day_of_year))  #82 (line in Coconut source)
    return nothing  #82 (line in Coconut source)


# Gregorian dates:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromOrdinalDateValid)  #77 (line in Coconut source)


def gregorianMonthLength(year: int, month: int) -> int:  #88 (line in Coconut source)
    """
    gregorianMonthLength :: Year -> MonthOfYear -> DayOfMonth
    """  #91 (line in Coconut source)
    return _month_lengths(isLeapYear(year))[_clip(1, 12, month) - 1]  #92 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(gregorianMonthLength)  #88 (line in Coconut source)


def fromGregorian(year: int, month: int, day: int) -> Day:  #95 (line in Coconut source)
    """
    fromGregorian :: Year -> MonthOfYear -> DayOfMonth -> Day
    -- clips the month and day to valid values
    """  #99 (line in Coconut source)
    _coconut_where_m_0 = _clip(1, 12, month)  #101 (line in Coconut source)
    _coconut_where_k_0 = 0 if _coconut_where_m_0 <= 2 else -1 if isLeapYear(year) else -2  #102 (line in Coconut source)


    return fromOrdinalDate(year, (367 * _coconut_where_m_0 - 362) // 12 + _coconut_where_k_0 + _clip(1, gregorianMonthLength(year, _coconut_where_m_0), day))  #100 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromGregorian)  #95 (line in Coconut source)


@_coconut_tco  #100 (line in Coconut source)
def fromGregorianValid(year: int, month: int, day: int) -> Maybe:  #105 (line in Coconut source)
    """
    fromGregorianValid :: Year -> MonthOfYear -> DayOfMonth -> Maybe Day
    """  #108 (line in Coconut source)
    if 1 <= month <= 12 and 1 <= day <= gregorianMonthLength(year, month):  #109 (line in Coconut source)
        return _coconut_tail_call_of(Just)(fromGregorian(year, month, day))  #109 (line in Coconut source)
    return nothing  #109 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromGregorianValid)  #105 (line in Coconut source)


def toGregorian(day: Day) -> (_coconut.typing.Tuple[int, int, int]):  #114 (line in Coconut source)
    """
    toGregorian :: Day -> (Year, MonthOfYear, DayOfMonth)
    """  #117 (line in Coconut source)
    _coconut_where_year_0, _coconut_where_day_of_year_0 = toOrdinalDate(day)  #119 (line in Coconut source)
    _coconut_where_starts_0 = (list)(_coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in (lambda: (0,), lambda: scan((_coconut.operator.add), _month_lengths(isLeapYear(_coconut_where_year_0)))))))  #120 (line in Coconut source)
    _coconut_where_month_0 = ((_coconut_forward_compose(list, len))((takewhile)(_coconut_complex_partial(_coconut.operator.lt, {1: _coconut_where_day_of_year_0}, 2, ()), _coconut_where_starts_0)))  #121 (line in Coconut source)


    return (_coconut_where_year_0, _coconut_where_month_0, _coconut_where_day_of_year_0 - _coconut_where_starts_0[_coconut_where_month_0 - 1])  #118 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toGregorian)  #114 (line in Coconut source)


def showGregorian(day: Day) -> str:  #128 (line in Coconut source)
    """
    showGregorian :: Day -> String
    -- YYYY-MM-DD
    """  #132 (line in Coconut source)
    _coconut_where_y_2, _coconut_where_m_1, _coconut_where_d_1 = toGregorian(day)  #134 (line in Coconut source)


    return "{_coconut_format_0}-{_coconut_format_1:02d}-{_coconut_format_2:02d}".format(_coconut_format_0=(_show_year(_coconut_where_y_2)), _coconut_format_1=(_coconut_where_m_1), _coconut_format_2=(_coconut_where_d_1))  #133 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(showGregorian)  #128 (line in Coconut source)


def _show_year(year: int) -> str:  #133 (line in Coconut source)
    return ("-" if year < 0 else "") + str(abs(year)).zfill(4)  #137 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_show_year)  #137 (line in Coconut source)


@_coconut_tco  #140 (line in Coconut source)
def addDays(n: int, day: Day) -> Day:  #140 (line in Coconut source)
    """
    addDays :: Integer -> Day -> Day
    """  #143 (line in Coconut source)
    return _coconut_tail_call_of(Day)(day.toModifiedJulianDay + n)  #144 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(addDays)  #140 (line in Coconut source)


def diffDays(a: Day, b: Day) -> int:  #147 (line in Coconut source)
    """
    diffDays :: Day -> Day -> Integer
    -- a - b, in days
    """  #151 (line in Coconut source)
    return a.toModifiedJulianDay - b.toModifiedJulianDay  #152 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(diffDays)  #147 (line in Coconut source)


def _add_months(n: int, day: Day) -> (_coconut.typing.Tuple[int, int, int]):  #155 (line in Coconut source)
    """The year and month n months after day's, and day's day of the month."""  #156 (line in Coconut source)
    _coconut_where_y_3, _coconut_where_m_2, _coconut_where_d_2 = toGregorian(day)  #158 (line in Coconut source)
    _coconut_where_months_0 = _coconut_where_m_2 - 1 + n  #159 (line in Coconut source)


    return (_coconut_where_y_3 + _coconut_where_months_0 // 12, _coconut_where_months_0 % 12 + 1, _coconut_where_d_2)  #157 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_add_months)  #155 (line in Coconut source)


@_coconut_tco  #157 (line in Coconut source)
def addGregorianMonthsClip(n: int, day: Day) -> Day:  #162 (line in Coconut source)
    """
    addGregorianMonthsClip :: Integer -> Day -> Day
    -- n months later, clipping the day to the end of the month
    """  #166 (line in Coconut source)
    return _coconut_tail_call_of(fromGregorian)(*_add_months(n, day))  #167 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(addGregorianMonthsClip)  #162 (line in Coconut source)


def addGregorianMonthsRollOver(n: int, day: Day) -> Day:  #170 (line in Coconut source)
    """
    addGregorianMonthsRollOver :: Integer -> Day -> Day
    -- n months later, rolling a day past the end of the month into the next
    """  #174 (line in Coconut source)
    _coconut_where_y_4, _coconut_where_m_3, _coconut_where_d_3 = _add_months(n, day)  #176 (line in Coconut source)


    return addDays(_coconut_where_d_3 - 1, fromGregorian(_coconut_where_y_4, _coconut_where_m_3, 1))  #175 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(addGregorianMonthsRollOver)  #170 (line in Coconut source)


@_coconut_tco  #175 (line in Coconut source)
def addGregorianYearsClip(n: int, day: Day) -> Day:  #179 (line in Coconut source)
    """
    addGregorianYearsClip :: Integer -> Day -> Day
    """  #182 (line in Coconut source)
    return _coconut_tail_call_of(addGregorianMonthsClip)(n * 12, day)  #183 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(addGregorianYearsClip)  #179 (line in Coconut source)


@_coconut_tco  #186 (line in Coconut source)
def addGregorianYearsRollOver(n: int, day: Day) -> Day:  #186 (line in Coconut source)
    """
    addGregorianYearsRollOver :: Integer -> Day -> Day
    """  #189 (line in Coconut source)
    return _coconut_tail_call_of(addGregorianMonthsRollOver)(n * 12, day)  #190 (line in Coconut source)


# Week dates:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(addGregorianYearsRollOver)  #186 (line in Coconut source)


def _iso_week_of(d: int, k: int) -> int:  #196 (line in Coconut source)
    return d // 7 - k // 7  #196 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_iso_week_of)  #196 (line in Coconut source)


def toWeekDate(day: Day) -> (_coconut.typing.Tuple[int, int, int]):  #199 (line in Coconut source)
    """
    import Data.Time.Calendar.WeekDate
    toWeekDate :: Day -> (Year, WeekOfYear, DayOfWeek)
    -- the ISO 8601 week date: the week-numbering year, the week (1 to 53),
    --  and the day of the week (1 for Monday to 7 for Sunday)
    """  #205 (line in Coconut source)
    _coconut_where_y0_0, _coconut_where_yd_0 = toOrdinalDate(day)  #207 (line in Coconut source)
    _coconut_where_d_4 = day.toModifiedJulianDay + 2  #208 (line in Coconut source)
    _coconut_where_first_week_0 = lambda y: _iso_week_of(_coconut_where_d_4, fromOrdinalDate(y, 6).toModifiedJulianDay)  #209 (line in Coconut source)
    _coconut_where_w0_0 = _iso_week_of(_coconut_where_d_4, _coconut_where_d_4 - _coconut_where_yd_0 + 4)  #210 (line in Coconut source)
    _coconut_where_y1_0, _coconut_where_w1_0 = ((_coconut_where_y0_0 - 1, _coconut_where_first_week_0(_coconut_where_y0_0 - 1)) if _coconut_where_w0_0 == -1 else (_coconut_where_y0_0 + 1, 0) if _coconut_where_w0_0 == 52 and _coconut_where_first_week_0(_coconut_where_y0_0 + 1) == 0 else (_coconut_where_y0_0, _coconut_where_w0_0))  #211 (line in Coconut source)


    return (_coconut_where_y1_0, _coconut_where_w1_0 + 1, _coconut_where_d_4 % 7 + 1)  #206 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toWeekDate)  #199 (line in Coconut source)


def fromWeekDate(year: int, week: int, day_of_week: int) -> Day:  #218 (line in Coconut source)
    """
    import Data.Time.Calendar.WeekDate
    fromWeekDate :: Year -> WeekOfYear -> Int -> Day
    -- clips the week and day to valid values
    """  #223 (line in Coconut source)
    _coconut_where_k_1 = fromOrdinalDate(year, 6).toModifiedJulianDay  #225 (line in Coconut source)
    _coconut_where_long_year_0 = toWeekDate(fromOrdinalDate(year, 365))[1] == 53  #226 (line in Coconut source)


    return Day(_coconut_where_k_1 - _coconut_where_k_1 % 7 + _clip(1, 53 if _coconut_where_long_year_0 else 52, week) * 7 + _clip(1, 7, day_of_week) - 10)  #224 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromWeekDate)  #218 (line in Coconut source)


def sundayStartWeek(day: Day) -> (_coconut.typing.Tuple[int, int]):  #229 (line in Coconut source)
    """
    import Data.Time.Calendar.OrdinalDate
    sundayStartWeek :: Day -> (WeekOfYear, Int)
    -- the week of the year (weeks start on Sunday; days before the first
    --  Sunday are in week 0) and the day of the week (0 for Sunday)
    """  #235 (line in Coconut source)
    _coconut_where_yd_1 = toOrdinalDate(day)[1]  #237 (line in Coconut source)
    _coconut_where_d_5 = day.toModifiedJulianDay + 3  #238 (line in Coconut source)


    return (_coconut_where_d_5 // 7 - (_coconut_where_d_5 - _coconut_where_yd_1) // 7, _coconut_where_d_5 % 7)  #236 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sundayStartWeek)  #229 (line in Coconut source)


def mondayStartWeek(day: Day) -> (_coconut.typing.Tuple[int, int]):  #241 (line in Coconut source)
    """
    import Data.Time.Calendar.OrdinalDate
    mondayStartWeek :: Day -> (WeekOfYear, Int)
    -- the week of the year (weeks start on Monday; days before the first
    --  Monday are in week 0) and the day of the week (1 for Monday)
    """  #247 (line in Coconut source)
    _coconut_where_yd_2 = toOrdinalDate(day)[1]  #249 (line in Coconut source)
    _coconut_where_d_6 = day.toModifiedJulianDay + 2  #250 (line in Coconut source)


# Days of the week:


    return (_coconut_where_d_6 // 7 - (_coconut_where_d_6 - _coconut_where_yd_2) // 7, _coconut_where_d_6 % 7 + 1)  #248 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mondayStartWeek)  #241 (line in Coconut source)


class _coconut_union_DayOfWeek(_coconut.union_base):  #256 (line in Coconut source)
    """
    data DayOfWeek = Monday | Tuesday | Wednesday | Thursday | Friday | Saturday | Sunday
    -- fromEnum gives 1 for Monday through 7 for Sunday, and toEnum takes
    --  any Int (mod 7, with 0 for Sunday), so succ(Sunday()) is Monday()
    """  #261 (line in Coconut source)
    __slots__ = ()  #256 (line in Coconut source)
    if TYPE_CHECKING:  #256 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Monday], _coconut.typing.Type[Tuesday], _coconut.typing.Type[Wednesday], _coconut.typing.Type[Thursday], _coconut.typing.Type[Friday], _coconut.typing.Type[Saturday], _coconut.typing.Type[Sunday]], ...]]'  #256 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_DayOfWeek]]'  #256 (line in Coconut source)
    else:  #256 (line in Coconut source)
        _coconut_union_variants = ('Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday')  #256 (line in Coconut source)

    def __fromEnum__(self: DayOfWeek) -> int:  # pyright: ignore[reportGeneralTypeIssues]  #271 (line in Coconut source)
        return _days_of_week.index(self) + 1  #271 (line in Coconut source)


    @staticmethod  #273 (line in Coconut source)
    def __toEnum__(n: int) -> DayOfWeek:  #274 (line in Coconut source)
        return _days_of_week[(n - 1) % 7]  #274 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #256 (line in Coconut source)
_coconut.class_named(_coconut_py_str('DayOfWeek'))(_coconut_union_DayOfWeek)  #256 (line in Coconut source)
class Monday(_coconut_union_DayOfWeek, _coconut.collections.namedtuple("Monday", ()), _coconut.union_variant):  #262 (line in Coconut source)
    __slots__ = ()  #262 (line in Coconut source)
    _coconut_is_data = True  #262 (line in Coconut source)
    __match_args__ = ()  #262 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #262 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #262 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #262 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #262 (line in Coconut source)
    def __eq__(self, other):  #262 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #262 (line in Coconut source)
    def __hash__(self):  #262 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #262 (line in Coconut source)
    if not TYPE_CHECKING:  #262 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #262 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #262 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #262 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #262 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #262 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #262 (line in Coconut source)

class Tuesday(_coconut_union_DayOfWeek, _coconut.collections.namedtuple("Tuesday", ()), _coconut.union_variant):  #263 (line in Coconut source)
    __slots__ = ()  #263 (line in Coconut source)
    _coconut_is_data = True  #263 (line in Coconut source)
    __match_args__ = ()  #263 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #263 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #263 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #263 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #263 (line in Coconut source)
    def __eq__(self, other):  #263 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #263 (line in Coconut source)
    def __hash__(self):  #263 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #263 (line in Coconut source)
    if not TYPE_CHECKING:  #263 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #263 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #263 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #263 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #263 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #263 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #263 (line in Coconut source)

class Wednesday(_coconut_union_DayOfWeek, _coconut.collections.namedtuple("Wednesday", ()), _coconut.union_variant):  #264 (line in Coconut source)
    __slots__ = ()  #264 (line in Coconut source)
    _coconut_is_data = True  #264 (line in Coconut source)
    __match_args__ = ()  #264 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #264 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #264 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #264 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #264 (line in Coconut source)
    def __eq__(self, other):  #264 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #264 (line in Coconut source)
    def __hash__(self):  #264 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #264 (line in Coconut source)
    if not TYPE_CHECKING:  #264 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #264 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #264 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #264 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #264 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #264 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #264 (line in Coconut source)

class Thursday(_coconut_union_DayOfWeek, _coconut.collections.namedtuple("Thursday", ()), _coconut.union_variant):  #265 (line in Coconut source)
    __slots__ = ()  #265 (line in Coconut source)
    _coconut_is_data = True  #265 (line in Coconut source)
    __match_args__ = ()  #265 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #265 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #265 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #265 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #265 (line in Coconut source)
    def __eq__(self, other):  #265 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #265 (line in Coconut source)
    def __hash__(self):  #265 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #265 (line in Coconut source)
    if not TYPE_CHECKING:  #265 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #265 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #265 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #265 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #265 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #265 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #265 (line in Coconut source)

class Friday(_coconut_union_DayOfWeek, _coconut.collections.namedtuple("Friday", ()), _coconut.union_variant):  #266 (line in Coconut source)
    __slots__ = ()  #266 (line in Coconut source)
    _coconut_is_data = True  #266 (line in Coconut source)
    __match_args__ = ()  #266 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #266 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #266 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #266 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #266 (line in Coconut source)
    def __eq__(self, other):  #266 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #266 (line in Coconut source)
    def __hash__(self):  #266 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #266 (line in Coconut source)
    if not TYPE_CHECKING:  #266 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #266 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #266 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #266 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #266 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #266 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #266 (line in Coconut source)

class Saturday(_coconut_union_DayOfWeek, _coconut.collections.namedtuple("Saturday", ()), _coconut.union_variant):  #267 (line in Coconut source)
    __slots__ = ()  #267 (line in Coconut source)
    _coconut_is_data = True  #267 (line in Coconut source)
    __match_args__ = ()  #267 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #267 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #267 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #267 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #267 (line in Coconut source)
    def __eq__(self, other):  #267 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #267 (line in Coconut source)
    def __hash__(self):  #267 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #267 (line in Coconut source)
    if not TYPE_CHECKING:  #267 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #267 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #267 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #267 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #267 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #267 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #267 (line in Coconut source)

class Sunday(_coconut_union_DayOfWeek, _coconut.collections.namedtuple("Sunday", ()), _coconut.union_variant):  #268 (line in Coconut source)
    __slots__ = ()  #268 (line in Coconut source)
    _coconut_is_data = True  #268 (line in Coconut source)
    __match_args__ = ()  #268 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #268 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #268 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #268 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #268 (line in Coconut source)
    def __eq__(self, other):  #268 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #268 (line in Coconut source)
    def __hash__(self):  #268 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #268 (line in Coconut source)
    if not TYPE_CHECKING:  #268 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #268 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #268 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #268 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #268 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #268 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #268 (line in Coconut source)


if TYPE_CHECKING:  #256 (line in Coconut source)
    DayOfWeek = Monday | Tuesday | Wednesday | Thursday | Friday | Saturday | Sunday  #256 (line in Coconut source)
else:  #256 (line in Coconut source)
    _coconut_union_DayOfWeek.__union_variants__ = (Monday, Tuesday, Wednesday, Thursday, Friday, Saturday, Sunday)  #256 (line in Coconut source)
    _coconut_union_DayOfWeek.__union__ = _coconut_union_DayOfWeek  #256 (line in Coconut source)
    DayOfWeek = _coconut_union_DayOfWeek  #256 (line in Coconut source)

_days_of_week: T.Tuple[DayOfWeek, ...] = (Monday(), Tuesday(), Wednesday(), Thursday(), Friday(), Saturday(), Sunday())  #277 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #277 (line in Coconut source)

deriving("Ord", "Read")(DayOfWeek)  #279 (line in Coconut source)


def dayOfWeek(day: Day) -> DayOfWeek:  #282 (line in Coconut source)
    """
    dayOfWeek :: Day -> DayOfWeek
    """  #285 (line in Coconut source)
    return _days_of_week[(day.toModifiedJulianDay + 2) % 7]  #286 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dayOfWeek)  #282 (line in Coconut source)


def dayOfWeekDiff(a: DayOfWeek, b: DayOfWeek) -> int:  #289 (line in Coconut source)
    """
    dayOfWeekDiff :: DayOfWeek -> DayOfWeek -> Int
    -- the number of days from b forward to a (0 to 6)
    """  #293 (line in Coconut source)
    return (a.__fromEnum__() - b.__fromEnum__()) % 7  #294 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dayOfWeekDiff)  #289 (line in Coconut source)


@_coconut_tco  #297 (line in Coconut source)
def firstDayOfWeekOnAfter(dw: DayOfWeek, day: Day) -> Day:  #297 (line in Coconut source)
    """
    firstDayOfWeekOnAfter :: DayOfWeek -> Day -> Day
    -- the first day on or after day that's a dw
    """  #301 (line in Coconut source)
    return _coconut_tail_call_of(addDays)(dayOfWeekDiff(dw, dayOfWeek(day)), day)  #302 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(firstDayOfWeekOnAfter)  #297 (line in Coconut source)


__all__ = ["Day", "ModifiedJulianDay", "toModifiedJulianDay", "isLeapYear", "toOrdinalDate", "fromOrdinalDate", "fromOrdinalDateValid", "gregorianMonthLength", "fromGregorian", "fromGregorianValid", "toGregorian", "showGregorian", "addDays", "diffDays", "addGregorianMonthsClip", "addGregorianMonthsRollOver", "addGregorianYearsClip", "addGregorianYearsRollOver", "toWeekDate", "fromWeekDate", "sundayStartWeek", "mondayStartWeek", "DayOfWeek", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday", "dayOfWeek", "dayOfWeekDiff", "firstDayOfWeekOnAfter"]  #305 (line in Coconut source)
