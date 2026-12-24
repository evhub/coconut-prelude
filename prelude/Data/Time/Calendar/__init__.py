#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x9bde575c

# Compiled with Coconut version 3.4.0-post_dev39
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
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev39', '39', True)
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



if TYPE_CHECKING:  #11 (line in Coconut source)
    import typing as T  #11 (line in Coconut source)
else:  #11 (line in Coconut source)
    try:  #11 (line in Coconut source)
        T = _coconut.typing  #11 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #11 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #11 (line in Coconut source)

from prelude.base.deriving import deriving  #13 (line in Coconut source)
from prelude.base.deriving import Ord  #13 (line in Coconut source)
from prelude.base.deriving import Read  #13 (line in Coconut source)
from prelude.base.instances import method  #14 (line in Coconut source)
from prelude.base.types import Maybe  #15 (line in Coconut source)
from prelude.base.types import Just  #15 (line in Coconut source)
from prelude.base.types import nothing  #15 (line in Coconut source)
from prelude.util import unalias  #16 (line in Coconut source)


class Day(_coconut.typing.NamedTuple("Day", [("toModifiedJulianDay", 'int')])):  #19 (line in Coconut source)
    """
    newtype Day = ModifiedJulianDay {toModifiedJulianDay :: Integer}
    -- shown as YYYY-MM-DD; Days are ordered, and Enum steps by days
    """  #23 (line in Coconut source)
    __slots__ = ()  #19 (line in Coconut source)
    _coconut_is_data = True  #19 (line in Coconut source)
    __match_args__ = ('toModifiedJulianDay',)  #19 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #19 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #19 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #19 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #19 (line in Coconut source)
    def __eq__(self, other):  #19 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #19 (line in Coconut source)
    def __hash__(self):  #19 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #19 (line in Coconut source)
    if not TYPE_CHECKING:  #19 (line in Coconut source)
        toModifiedJulianDay: int  #19 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #19 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #19 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #19 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #19 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #19 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (toModifiedJulianDay,) = _coconut.data_field_getters(1)  #19 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #19 (line in Coconut source)

    @_coconut_tco  #24 (line in Coconut source)
    def __show__(self) -> str:  #24 (line in Coconut source)
        return _coconut_tail_call_of(showGregorian)(self)  #24 (line in Coconut source)


    def __fromEnum__(self) -> int:  #26 (line in Coconut source)
        return self.toModifiedJulianDay  #26 (line in Coconut source)


    @staticmethod  #28 (line in Coconut source)
    def __toEnum__(n: int) -> Day:  #29 (line in Coconut source)
        return Day(n)  #29 (line in Coconut source)


#: ModifiedJulianDay :: Integer -> Day

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('toModifiedJulianDay',))  #29 (line in Coconut source)

ModifiedJulianDay = Day  #33 (line in Coconut source)

toModifiedJulianDay = ((lambda _coconut_obj: _coconut_obj.toModifiedJulianDay) if TYPE_CHECKING else _coconut.operator.attrgetter("toModifiedJulianDay"))  #35 (line in Coconut source)


def isLeapYear(year: int) -> bool:  #38 (line in Coconut source)
    """
    isLeapYear :: Integer -> Bool
    """  #41 (line in Coconut source)
    return year % 4 == 0 and (year % 100 != 0 or year % 400 == 0)  #42 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isLeapYear)  #38 (line in Coconut source)


if TYPE_CHECKING:  #45 (line in Coconut source)
    Year = _coconut.TypeAliasType("Year", 'int')  # type: _coconut.typing.TypeAlias  #45 (line in Coconut source)
else:  #45 (line in Coconut source)
    Year = _coconut_type_alias('Year', 'int', _coconut.globals())  #45 (line in Coconut source)

if TYPE_CHECKING:  #46 (line in Coconut source)
    MonthOfYear = _coconut.TypeAliasType("MonthOfYear", 'int')  # type: _coconut.typing.TypeAlias  #46 (line in Coconut source)
else:  #46 (line in Coconut source)
    MonthOfYear = _coconut_type_alias('MonthOfYear', 'int', _coconut.globals())  #46 (line in Coconut source)

if TYPE_CHECKING:  #47 (line in Coconut source)
    DayOfMonth = _coconut.TypeAliasType("DayOfMonth", 'int')  # type: _coconut.typing.TypeAlias  #47 (line in Coconut source)
else:  #47 (line in Coconut source)
    DayOfMonth = _coconut_type_alias('DayOfMonth', 'int', _coconut.globals())  #47 (line in Coconut source)

if TYPE_CHECKING:  #48 (line in Coconut source)
    DayOfYear = _coconut.TypeAliasType("DayOfYear", 'int')  # type: _coconut.typing.TypeAlias  #48 (line in Coconut source)
else:  #48 (line in Coconut source)
    DayOfYear = _coconut_type_alias('DayOfYear', 'int', _coconut.globals())  #48 (line in Coconut source)

if TYPE_CHECKING:  #49 (line in Coconut source)
    WeekOfYear = _coconut.TypeAliasType("WeekOfYear", 'int')  # type: _coconut.typing.TypeAlias  #49 (line in Coconut source)
else:  #49 (line in Coconut source)
    WeekOfYear = _coconut_type_alias('WeekOfYear', 'int', _coconut.globals())  #49 (line in Coconut source)


January, February, March, April, May, June, July, August, September, October, November, December = (  #51 (line in Coconut source)
    range(1, 13))  #52 (line in Coconut source)


def _month_lengths(leap: bool) -> T.List[int]:  #56 (line in Coconut source)
    return [31, 29 if leap else 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]  #57 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_month_lengths)  #56 (line in Coconut source)


def _clip(lo: int, hi: int, x: int) -> int:  #61 (line in Coconut source)
    return max(lo, min(hi, x))  #61 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_clip)  #61 (line in Coconut source)


def _year_length(year: int) -> int:  #64 (line in Coconut source)
    return 366 if isLeapYear(year) else 365  #64 (line in Coconut source)


# Ordinal dates (year and day of the year):


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_year_length)  #64 (line in Coconut source)


def toOrdinalDate(day: Day) -> (_coconut.typing.Tuple[int, int]):  #70 (line in Coconut source)
    """
    import Data.Time.Calendar.OrdinalDate
    toOrdinalDate :: Day -> (Year, DayOfYear)
    """  #74 (line in Coconut source)
    _coconut_where_quadcent_0, _coconut_where_b_0 = divmod(day.toModifiedJulianDay + 678575, 146097)  #76 (line in Coconut source)
    _coconut_where_cent_0 = min(_coconut_where_b_0 // 36524, 3)  #77 (line in Coconut source)
    _coconut_where_quad_0, _coconut_where_d_0 = divmod(_coconut_where_b_0 - _coconut_where_cent_0 * 36524, 1461)  #78 (line in Coconut source)
    _coconut_where_y_0 = min(_coconut_where_d_0 // 365, 3)  #79 (line in Coconut source)


    return (_coconut_where_quadcent_0 * 400 + _coconut_where_cent_0 * 100 + _coconut_where_quad_0 * 4 + _coconut_where_y_0 + 1, _coconut_where_d_0 - _coconut_where_y_0 * 365 + 1)  #75 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(toOrdinalDate)  #70 (line in Coconut source)


def fromOrdinalDate(year: int, day_of_year: int) -> Day:  #82 (line in Coconut source)
    """
    import Data.Time.Calendar.OrdinalDate
    fromOrdinalDate :: Year -> DayOfYear -> Day
    -- clips the day to the year
    """  #87 (line in Coconut source)
    _coconut_where_y_1 = year - 1  #89 (line in Coconut source)


    return Day(_clip(1, _year_length(year), day_of_year) + 365 * _coconut_where_y_1 + _coconut_where_y_1 // 4 - _coconut_where_y_1 // 100 + _coconut_where_y_1 // 400 - 678576)  #88 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromOrdinalDate)  #82 (line in Coconut source)


@_coconut_tco  #92 (line in Coconut source)
def fromOrdinalDateValid(year: int, day_of_year: int) -> Maybe:  #92 (line in Coconut source)
    """
    import Data.Time.Calendar.OrdinalDate
    fromOrdinalDateValid :: Year -> DayOfYear -> Maybe Day
    """  #96 (line in Coconut source)
    if 1 <= day_of_year <= _year_length(year):  #99 (line in Coconut source)
        return _coconut_tail_call_of(Just)(fromOrdinalDate(year, day_of_year))  #98 (line in Coconut source)
    return nothing  #100 (line in Coconut source)


# Gregorian dates:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromOrdinalDateValid)  #92 (line in Coconut source)


def gregorianMonthLength(year: int, month: int) -> int:  #107 (line in Coconut source)
    """
    gregorianMonthLength :: Year -> MonthOfYear -> DayOfMonth
    """  #110 (line in Coconut source)
    return _month_lengths(isLeapYear(year))[_clip(1, 12, month) - 1]  #111 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(gregorianMonthLength)  #107 (line in Coconut source)


@_coconut_tco  #114 (line in Coconut source)
def fromGregorian(year: int, month: int, day: int) -> Day:  #114 (line in Coconut source)
    """
    fromGregorian :: Year -> MonthOfYear -> DayOfMonth -> Day
    -- clips the month and day to valid values
    """  #118 (line in Coconut source)
    _coconut_where_m_0 = _clip(1, 12, month)  #120 (line in Coconut source)
    _coconut_where_k_0 = 0 if _coconut_where_m_0 <= 2 else -1 if isLeapYear(year) else -2  #121 (line in Coconut source)


    return _coconut_tail_call_of(fromOrdinalDate)(year, (367 * _coconut_where_m_0 - 362) // 12 + _coconut_where_k_0 + _clip(1, gregorianMonthLength(year, _coconut_where_m_0), day))  #119 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromGregorian)  #114 (line in Coconut source)


@_coconut_tco  #124 (line in Coconut source)
def fromGregorianValid(year: int, month: int, day: int) -> Maybe:  #124 (line in Coconut source)
    """
    fromGregorianValid :: Year -> MonthOfYear -> DayOfMonth -> Maybe Day
    """  #127 (line in Coconut source)
    if 1 <= month <= 12 and 1 <= day <= gregorianMonthLength(  #128 (line in Coconut source)
        year, month):  #129 (line in Coconut source)
        return _coconut_tail_call_of(Just)(fromGregorian(year, month, day))  #128 (line in Coconut source)
    return nothing  #130 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromGregorianValid)  #124 (line in Coconut source)


def toGregorian(day: Day) -> (_coconut.typing.Tuple[int, int, int]):  #133 (line in Coconut source)
    """
    toGregorian :: Day -> (Year, MonthOfYear, DayOfMonth)
    """  #136 (line in Coconut source)
    _coconut_where_year_0, _coconut_where_day_of_year_0 = toOrdinalDate(day)  #138 (line in Coconut source)
    _coconut_where_starts_0 = (list)(_coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in (lambda: (0,), lambda: scan((_coconut.operator.add), _month_lengths(isLeapYear(_coconut_where_year_0)))))))  #139 (line in Coconut source)
    _coconut_where_month_0 = (  #140 (line in Coconut source)
        (_coconut_forward_compose(list, len))(  #143 (line in Coconut source)
        (takewhile)(_coconut_complex_partial(_coconut.operator.lt, {1: _coconut_where_day_of_year_0}, 2, ()), _coconut_where_starts_0)))  #142 (line in Coconut source)


    return (_coconut_where_year_0, _coconut_where_month_0, _coconut_where_day_of_year_0 - _coconut_where_starts_0[_coconut_where_month_0 - 1])  #137 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(toGregorian)  #133 (line in Coconut source)


def showGregorian(day: Day) -> str:  #147 (line in Coconut source)
    """
    showGregorian :: Day -> String
    -- YYYY-MM-DD
    """  #151 (line in Coconut source)
    _coconut_where_y_2, _coconut_where_m_1, _coconut_where_d_1 = toGregorian(day)  #153 (line in Coconut source)


    return f"{_show_year(_coconut_where_y_2)}-{_coconut_where_m_1:02d}-{_coconut_where_d_1:02d}"  #152 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(showGregorian)  #147 (line in Coconut source)


def _show_year(year: int) -> str:  #156 (line in Coconut source)
    return ("-" if year < 0 else "") + str(abs(year)).zfill(4)  #156 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_show_year)  #156 (line in Coconut source)


def addDays(n: int, day: Day) -> Day:  #159 (line in Coconut source)
    """
    addDays :: Integer -> Day -> Day
    """  #162 (line in Coconut source)
    return Day(day.toModifiedJulianDay + n)  #163 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(addDays)  #159 (line in Coconut source)


def diffDays(a: Day, b: Day) -> int:  #166 (line in Coconut source)
    """
    diffDays :: Day -> Day -> Integer
    -- a - b, in days
    """  #170 (line in Coconut source)
    return a.toModifiedJulianDay - b.toModifiedJulianDay  #171 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(diffDays)  #166 (line in Coconut source)


def _add_months(n: int, day: Day) -> (_coconut.typing.Tuple[int, int, int]):  #174 (line in Coconut source)
    """The year and month n months after day's, and day's day of the month."""  #175 (line in Coconut source)
    _coconut_where_y_3, _coconut_where_m_2, _coconut_where_d_2 = toGregorian(day)  #177 (line in Coconut source)
    _coconut_where_months_0 = _coconut_where_m_2 - 1 + n  #178 (line in Coconut source)


    return (_coconut_where_y_3 + _coconut_where_months_0 // 12, _coconut_where_months_0 % 12 + 1, _coconut_where_d_2)  #176 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_add_months)  #174 (line in Coconut source)


@_coconut_tco  #181 (line in Coconut source)
def addGregorianMonthsClip(n: int, day: Day) -> Day:  #181 (line in Coconut source)
    """
    addGregorianMonthsClip :: Integer -> Day -> Day
    -- n months later, clipping the day to the end of the month
    """  #185 (line in Coconut source)
    return _coconut_tail_call_of(fromGregorian)(*_add_months(n, day))  #186 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(addGregorianMonthsClip)  #181 (line in Coconut source)


@_coconut_tco  #189 (line in Coconut source)
def addGregorianMonthsRollOver(n: int, day: Day) -> Day:  #189 (line in Coconut source)
    """
    addGregorianMonthsRollOver :: Integer -> Day -> Day
    -- n months later, rolling a day past the end of the month into the next
    """  #193 (line in Coconut source)
    _coconut_where_y_4, _coconut_where_m_3, _coconut_where_d_3 = _add_months(n, day)  #195 (line in Coconut source)


    return _coconut_tail_call_of(addDays)(_coconut_where_d_3 - 1, fromGregorian(_coconut_where_y_4, _coconut_where_m_3, 1))  #194 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(addGregorianMonthsRollOver)  #189 (line in Coconut source)


@_coconut_tco  #198 (line in Coconut source)
def addGregorianYearsClip(n: int, day: Day) -> Day:  #198 (line in Coconut source)
    """
    addGregorianYearsClip :: Integer -> Day -> Day
    """  #201 (line in Coconut source)
    return _coconut_tail_call_of(addGregorianMonthsClip)(n * 12, day)  #202 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(addGregorianYearsClip)  #198 (line in Coconut source)


@_coconut_tco  #205 (line in Coconut source)
def addGregorianYearsRollOver(n: int, day: Day) -> Day:  #205 (line in Coconut source)
    """
    addGregorianYearsRollOver :: Integer -> Day -> Day
    """  #208 (line in Coconut source)
    return _coconut_tail_call_of(addGregorianMonthsRollOver)(n * 12, day)  #209 (line in Coconut source)


# Week dates:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(addGregorianYearsRollOver)  #205 (line in Coconut source)


def _iso_week_of(d: int, k: int) -> int:  #215 (line in Coconut source)
    return d // 7 - k // 7  #215 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_iso_week_of)  #215 (line in Coconut source)


def toWeekDate(day: Day) -> (_coconut.typing.Tuple[int, int, int]):  #218 (line in Coconut source)
    """
    import Data.Time.Calendar.WeekDate
    toWeekDate :: Day -> (Year, WeekOfYear, DayOfWeek)
    -- the ISO 8601 week date: the week-numbering year, the week (1 to 53),
    --  and the day of the week (1 for Monday to 7 for Sunday)
    """  #224 (line in Coconut source)
    _coconut_where_y0_0, _coconut_where_yd_0 = toOrdinalDate(day)  #226 (line in Coconut source)
    _coconut_where_d_4 = day.toModifiedJulianDay + 2  #227 (line in Coconut source)
    _coconut_where_first_week_0 = lambda y: _iso_week_of(_coconut_where_d_4, fromOrdinalDate(y, 6).toModifiedJulianDay)  #228 (line in Coconut source)
    _coconut_where_w0_0 = _iso_week_of(_coconut_where_d_4, _coconut_where_d_4 - _coconut_where_yd_0 + 4)  #229 (line in Coconut source)
    _coconut_where_y1_0, _coconut_where_w1_0 = ((_coconut_where_y0_0 - 1,  #230 (line in Coconut source)
        _coconut_where_first_week_0(_coconut_where_y0_0 - 1)) if _coconut_where_w0_0 == -1 else  #231 (line in Coconut source)
        (_coconut_where_y0_0 + 1, 0) if _coconut_where_w0_0 == 52 and _coconut_where_first_week_0(_coconut_where_y0_0 + 1) == 0  #232 (line in Coconut source)
        else (_coconut_where_y0_0, _coconut_where_w0_0))  #233 (line in Coconut source)


    return (_coconut_where_y1_0, _coconut_where_w1_0 + 1, _coconut_where_d_4 % 7 + 1)  #225 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(toWeekDate)  #218 (line in Coconut source)


def fromWeekDate(year: int, week: int, day_of_week: int) -> Day:  #237 (line in Coconut source)
    """
    import Data.Time.Calendar.WeekDate
    fromWeekDate :: Year -> WeekOfYear -> Int -> Day
    -- clips the week and day to valid values
    """  #242 (line in Coconut source)
    _coconut_where_k_1 = fromOrdinalDate(year, 6).toModifiedJulianDay  #244 (line in Coconut source)
    _coconut_where_long_year_0 = toWeekDate(fromOrdinalDate(year, 365))[1] == 53  #245 (line in Coconut source)


    return Day(_coconut_where_k_1 - _coconut_where_k_1 % 7 + _clip(1, 53 if _coconut_where_long_year_0 else 52, week) * 7 + _clip(1, 7, day_of_week) - 10)  #243 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromWeekDate)  #237 (line in Coconut source)


def sundayStartWeek(day: Day) -> (_coconut.typing.Tuple[int, int]):  #248 (line in Coconut source)
    """
    import Data.Time.Calendar.OrdinalDate
    sundayStartWeek :: Day -> (WeekOfYear, Int)
    -- the week of the year (weeks start on Sunday; days before the first
    --  Sunday are in week 0) and the day of the week (0 for Sunday)
    """  #254 (line in Coconut source)
    _coconut_where_yd_1 = toOrdinalDate(day)[1]  #256 (line in Coconut source)
    _coconut_where_d_5 = day.toModifiedJulianDay + 3  #257 (line in Coconut source)


    return (_coconut_where_d_5 // 7 - (_coconut_where_d_5 - _coconut_where_yd_1) // 7, _coconut_where_d_5 % 7)  #255 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(sundayStartWeek)  #248 (line in Coconut source)


def mondayStartWeek(day: Day) -> (_coconut.typing.Tuple[int, int]):  #260 (line in Coconut source)
    """
    import Data.Time.Calendar.OrdinalDate
    mondayStartWeek :: Day -> (WeekOfYear, Int)
    -- the week of the year (weeks start on Monday; days before the first
    --  Monday are in week 0) and the day of the week (1 for Monday)
    """  #266 (line in Coconut source)
    _coconut_where_yd_2 = toOrdinalDate(day)[1]  #268 (line in Coconut source)
    _coconut_where_d_6 = day.toModifiedJulianDay + 2  #269 (line in Coconut source)


# Days of the week:


    return (_coconut_where_d_6 // 7 - (_coconut_where_d_6 - _coconut_where_yd_2) // 7, _coconut_where_d_6 % 7 + 1)  #267 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(mondayStartWeek)  #260 (line in Coconut source)


@deriving(Ord, Read)  #275 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('DayOfWeek'))  #276 (line in Coconut source)
class _coconut_union_DayOfWeek(_coconut.union_base):  #276 (line in Coconut source)
    """
    data DayOfWeek = Monday | Tuesday | Wednesday | Thursday | Friday | Saturday | Sunday
    -- fromEnum gives 1 for Monday through 7 for Sunday, and toEnum takes
    --  any Int (mod 7, with 0 for Sunday), so succ(Sunday()) is Monday()
    """  #281 (line in Coconut source)
    __slots__ = ()  #276 (line in Coconut source)
    if TYPE_CHECKING:  #276 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Monday], _coconut.typing.Type[Tuesday], _coconut.typing.Type[Wednesday], _coconut.typing.Type[Thursday], _coconut.typing.Type[Friday], _coconut.typing.Type[Saturday], _coconut.typing.Type[Sunday]], ...]]'  #276 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_DayOfWeek]]'  #276 (line in Coconut source)
    else:  #276 (line in Coconut source)
        _coconut_union_variants = ('Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday')  #276 (line in Coconut source)

    def __fromEnum__(self: DayOfWeek) -> int:  # pyright: ignore[reportGeneralTypeIssues]  #291 (line in Coconut source)
        return _days_of_week.index(self) + 1  #291 (line in Coconut source)


    @staticmethod  #293 (line in Coconut source)
    def __toEnum__(n: int) -> DayOfWeek:  #294 (line in Coconut source)
        return _days_of_week[(n - 1) % 7]  #294 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #276 (line in Coconut source)
class Monday(_coconut_union_DayOfWeek, _coconut.collections.namedtuple("Monday", ()), _coconut.union_variant):  #282 (line in Coconut source)
    __slots__ = ()  #282 (line in Coconut source)
    _coconut_is_data = True  #282 (line in Coconut source)
    __match_args__ = ()  #282 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #282 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #282 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #282 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #282 (line in Coconut source)
    def __eq__(self, other):  #282 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #282 (line in Coconut source)
    def __hash__(self):  #282 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #282 (line in Coconut source)
    if not TYPE_CHECKING:  #282 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #282 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #282 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #282 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #282 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #282 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #282 (line in Coconut source)

class Tuesday(_coconut_union_DayOfWeek, _coconut.collections.namedtuple("Tuesday", ()), _coconut.union_variant):  #283 (line in Coconut source)
    __slots__ = ()  #283 (line in Coconut source)
    _coconut_is_data = True  #283 (line in Coconut source)
    __match_args__ = ()  #283 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #283 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #283 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #283 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #283 (line in Coconut source)
    def __eq__(self, other):  #283 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #283 (line in Coconut source)
    def __hash__(self):  #283 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #283 (line in Coconut source)
    if not TYPE_CHECKING:  #283 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #283 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #283 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #283 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #283 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #283 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #283 (line in Coconut source)

class Wednesday(_coconut_union_DayOfWeek, _coconut.collections.namedtuple("Wednesday", ()), _coconut.union_variant):  #284 (line in Coconut source)
    __slots__ = ()  #284 (line in Coconut source)
    _coconut_is_data = True  #284 (line in Coconut source)
    __match_args__ = ()  #284 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #284 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #284 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #284 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #284 (line in Coconut source)
    def __eq__(self, other):  #284 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #284 (line in Coconut source)
    def __hash__(self):  #284 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #284 (line in Coconut source)
    if not TYPE_CHECKING:  #284 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #284 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #284 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #284 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #284 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #284 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #284 (line in Coconut source)

class Thursday(_coconut_union_DayOfWeek, _coconut.collections.namedtuple("Thursday", ()), _coconut.union_variant):  #285 (line in Coconut source)
    __slots__ = ()  #285 (line in Coconut source)
    _coconut_is_data = True  #285 (line in Coconut source)
    __match_args__ = ()  #285 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #285 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #285 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #285 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #285 (line in Coconut source)
    def __eq__(self, other):  #285 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #285 (line in Coconut source)
    def __hash__(self):  #285 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #285 (line in Coconut source)
    if not TYPE_CHECKING:  #285 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #285 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #285 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #285 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #285 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #285 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #285 (line in Coconut source)

class Friday(_coconut_union_DayOfWeek, _coconut.collections.namedtuple("Friday", ()), _coconut.union_variant):  #286 (line in Coconut source)
    __slots__ = ()  #286 (line in Coconut source)
    _coconut_is_data = True  #286 (line in Coconut source)
    __match_args__ = ()  #286 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #286 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #286 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #286 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #286 (line in Coconut source)
    def __eq__(self, other):  #286 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #286 (line in Coconut source)
    def __hash__(self):  #286 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #286 (line in Coconut source)
    if not TYPE_CHECKING:  #286 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #286 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #286 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #286 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #286 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #286 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #286 (line in Coconut source)

class Saturday(_coconut_union_DayOfWeek, _coconut.collections.namedtuple("Saturday", ()), _coconut.union_variant):  #287 (line in Coconut source)
    __slots__ = ()  #287 (line in Coconut source)
    _coconut_is_data = True  #287 (line in Coconut source)
    __match_args__ = ()  #287 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #287 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #287 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #287 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #287 (line in Coconut source)
    def __eq__(self, other):  #287 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #287 (line in Coconut source)
    def __hash__(self):  #287 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #287 (line in Coconut source)
    if not TYPE_CHECKING:  #287 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #287 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #287 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #287 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #287 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #287 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #287 (line in Coconut source)

class Sunday(_coconut_union_DayOfWeek, _coconut.collections.namedtuple("Sunday", ()), _coconut.union_variant):  #288 (line in Coconut source)
    __slots__ = ()  #288 (line in Coconut source)
    _coconut_is_data = True  #288 (line in Coconut source)
    __match_args__ = ()  #288 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #288 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #288 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #288 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #288 (line in Coconut source)
    def __eq__(self, other):  #288 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #288 (line in Coconut source)
    def __hash__(self):  #288 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #288 (line in Coconut source)
    if not TYPE_CHECKING:  #288 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #288 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #288 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #288 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #288 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #288 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #288 (line in Coconut source)


if TYPE_CHECKING:  #276 (line in Coconut source)
    DayOfWeek = Monday | Tuesday | Wednesday | Thursday | Friday | Saturday | Sunday  #276 (line in Coconut source)
else:  #276 (line in Coconut source)
    _coconut_union_DayOfWeek.__union_variants__ = (Monday, Tuesday, Wednesday, Thursday, Friday, Saturday, Sunday)  #276 (line in Coconut source)
    _coconut_union_DayOfWeek.__union__ = _coconut_union_DayOfWeek  #276 (line in Coconut source)
    DayOfWeek = _coconut_union_DayOfWeek  #276 (line in Coconut source)

_days_of_week: T.Tuple[DayOfWeek, ...] = (  #297 (line in Coconut source)
    Monday(), Tuesday(), Wednesday(), Thursday(), Friday(), Saturday(), Sunday())  #298 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(),  #297 (line in Coconut source)
    _coconut.globals())  #298 (line in Coconut source)


def dayOfWeek(day: Day) -> DayOfWeek:  #302 (line in Coconut source)
    """
    dayOfWeek :: Day -> DayOfWeek
    """  #305 (line in Coconut source)
    return _days_of_week[(day.toModifiedJulianDay + 2) % 7]  #306 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dayOfWeek)  #302 (line in Coconut source)


def dayOfWeekDiff(a: DayOfWeek, b: DayOfWeek) -> int:  #309 (line in Coconut source)
    """
    dayOfWeekDiff :: DayOfWeek -> DayOfWeek -> Int
    -- the number of days from b forward to a (0 to 6)
    """  #313 (line in Coconut source)
    return (a.__fromEnum__() - b.__fromEnum__()) % 7  #314 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dayOfWeekDiff)  #309 (line in Coconut source)


@_coconut_tco  #317 (line in Coconut source)
def firstDayOfWeekOnAfter(dw: DayOfWeek, day: Day) -> Day:  #317 (line in Coconut source)
    """
    firstDayOfWeekOnAfter :: DayOfWeek -> Day -> Day
    -- the first day on or after day that's a dw
    """  #321 (line in Coconut source)
    return _coconut_tail_call_of(addDays)(dayOfWeekDiff(dw, dayOfWeek(day)), day)  #322 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(firstDayOfWeekOnAfter)  #317 (line in Coconut source)


YearMonthDay = fromGregorian  #325 (line in Coconut source)


def CommonEra(n: int) -> int:  #328 (line in Coconut source)
    """
    pattern CommonEra :: Integer -> Year
    -- the year n CE
    """  #332 (line in Coconut source)
    return n  #333 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(CommonEra)  #328 (line in Coconut source)


def BeforeCommonEra(n: int) -> int:  #336 (line in Coconut source)
    """
    pattern BeforeCommonEra :: Integer -> Year
    -- the year n BCE: 1 BCE is the year 0
    """  #340 (line in Coconut source)
    return 1 - n  #341 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(BeforeCommonEra)  #336 (line in Coconut source)


@_coconut_tco  #344 (line in Coconut source)
def weekFirstDay(first: DayOfWeek, day: Day) -> Day:  #344 (line in Coconut source)
    """
    weekFirstDay :: DayOfWeek -> Day -> Day
    -- the first day of day's week, if weeks start on first
    """  #348 (line in Coconut source)
    return _coconut_tail_call_of(addDays)(-dayOfWeekDiff(dayOfWeek(day), first), day)  #349 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(weekFirstDay)  #344 (line in Coconut source)


@_coconut_tco  #352 (line in Coconut source)
def weekLastDay(first: DayOfWeek, day: Day) -> Day:  #352 (line in Coconut source)
    """
    weekLastDay :: DayOfWeek -> Day -> Day
    """  #355 (line in Coconut source)
    return _coconut_tail_call_of(addDays)(6, weekFirstDay(first, day))  #356 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(weekLastDay)  #352 (line in Coconut source)


def weekAllDays(first: DayOfWeek, day: Day) -> T.List[Day]:  #359 (line in Coconut source)
    """
    weekAllDays :: DayOfWeek -> Day -> [Day]
    """  #362 (line in Coconut source)
    _coconut_where_start_0 = weekFirstDay(first, day)  #364 (line in Coconut source)


# Lengths of time in months and days:


    return [addDays(n, _coconut_where_start_0) for n in range(7)]  #363 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(weekAllDays)  #359 (line in Coconut source)


class CalendarDiffDays(_coconut.typing.NamedTuple("CalendarDiffDays", [("cdMonths", 'int'), ("cdDays", 'int')])):  #370 (line in Coconut source)
    """
    data CalendarDiffDays = CalendarDiffDays {cdMonths :: Integer, cdDays :: Integer}
    -- a number of months and a number of days; a Monoid under addition,
    --  shown as P1M2D
    """  #375 (line in Coconut source)

    __slots__ = ()  #370 (line in Coconut source)
    _coconut_is_data = True  #370 (line in Coconut source)
    __match_args__ = ('cdMonths', 'cdDays')  #370 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #370 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #370 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #370 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #370 (line in Coconut source)
    def __eq__(self, other):  #370 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #370 (line in Coconut source)
    def __hash__(self):  #370 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #370 (line in Coconut source)
    if not TYPE_CHECKING:  #370 (line in Coconut source)
        cdMonths: int  #370 (line in Coconut source)
        cdDays: int  #370 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #370 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #370 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #370 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #370 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #370 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (cdMonths, cdDays,) = _coconut.data_field_getters(2)  #370 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #370 (line in Coconut source)

    def __mappend__(self, other: CalendarDiffDays) -> CalendarDiffDays:  #377 (line in Coconut source)
        return CalendarDiffDays(self.cdMonths + other.cdMonths, self.cdDays + other.cdDays)  #378 (line in Coconut source)


    @staticmethod  #380 (line in Coconut source)
    def __mempty__() -> CalendarDiffDays:  #381 (line in Coconut source)
        return CalendarDiffDays(0, 0)  #381 (line in Coconut source)


    def __show__(self) -> str:  #383 (line in Coconut source)
        return f"P{self.cdMonths}M{self.cdDays}D"  #383 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('cdMonths', 'cdDays'))  #383 (line in Coconut source)

cdMonths = ((lambda _coconut_obj: _coconut_obj.cdMonths) if TYPE_CHECKING else _coconut.operator.attrgetter("cdMonths"))  #386 (line in Coconut source)
cdDays = ((lambda _coconut_obj: _coconut_obj.cdDays) if TYPE_CHECKING else _coconut.operator.attrgetter("cdDays"))  #387 (line in Coconut source)

calendarDay: CalendarDiffDays = CalendarDiffDays(0, 1)  #389 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #389 (line in Coconut source)
calendarWeek: CalendarDiffDays = CalendarDiffDays(0, 7)  #390 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #390 (line in Coconut source)
calendarMonth: CalendarDiffDays = CalendarDiffDays(1, 0)  #391 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #391 (line in Coconut source)
calendarYear: CalendarDiffDays = CalendarDiffDays(12, 0)  #392 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #392 (line in Coconut source)


def scaleCalendarDiffDays(k: int, d: CalendarDiffDays) -> CalendarDiffDays:  #395 (line in Coconut source)
    """
    scaleCalendarDiffDays :: Integer -> CalendarDiffDays -> CalendarDiffDays
    """  #398 (line in Coconut source)
    return CalendarDiffDays(k * d.cdMonths, k * d.cdDays)  #399 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scaleCalendarDiffDays)  #395 (line in Coconut source)


@_coconut_tco  #402 (line in Coconut source)
def addGregorianDurationClip(d: CalendarDiffDays, day: Day) -> Day:  #402 (line in Coconut source)
    """
    addGregorianDurationClip :: CalendarDiffDays -> Day -> Day
    -- adds the months (as addGregorianMonthsClip does), and then the days
    """  #406 (line in Coconut source)
    return _coconut_tail_call_of(addDays)(d.cdDays, addGregorianMonthsClip(d.cdMonths, day))  #407 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(addGregorianDurationClip)  #402 (line in Coconut source)


@_coconut_tco  #410 (line in Coconut source)
def addGregorianDurationRollOver(d: CalendarDiffDays, day: Day) -> Day:  #410 (line in Coconut source)
    """
    addGregorianDurationRollOver :: CalendarDiffDays -> Day -> Day
    """  #413 (line in Coconut source)
    return _coconut_tail_call_of(addDays)(d.cdDays, addGregorianMonthsRollOver(d.cdMonths, day))  #414 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(addGregorianDurationRollOver)  #410 (line in Coconut source)


def _whole_months(  #417 (line in Coconut source)
    add_months: _coconut.typing.Callable[[int, T.Any], T.Any],  #418 (line in Coconut source)
    most: int,  #419 (line in Coconut source)
    later: T.Any,  #420 (line in Coconut source)
    earlier: T.Any  #421 (line in Coconut source)
    ) -> int:  #422 (line in Coconut source)
    """The most whole months from earlier that don't go past later, given that it's most or a little less."""  #423 (line in Coconut source)
    return (  #424 (line in Coconut source)
        next((n for n in range(most, -1, -1) if add_months(n, earlier) <= later))  #425 (line in Coconut source)
        if later >= earlier  #426 (line in Coconut source)
        else next((n for n in range(most, 1) if add_months(n, earlier) >= later)))  #427 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_whole_months)  #417 (line in Coconut source)


def _diff_months(  #431 (line in Coconut source)
    to_date: _coconut.typing.Callable[[Day], (_coconut.typing.Tuple[int, int, int])], add_months: _coconut.typing.Callable[[int, Day], Day], later: Day, earlier: Day  #432 (line in Coconut source)
    ) -> CalendarDiffDays:  #433 (line in Coconut source)
    """The most whole months from earlier that don't go past later, and then the days that are left."""  #434 (line in Coconut source)
    (_coconut_where_y1_1, _coconut_where_m1_0), (_coconut_where_y2_0, _coconut_where_m2_0) = to_date(earlier)[:2], to_date(later)[:2]  #436 (line in Coconut source)
    _coconut_where_months_1 = _whole_months(add_months, (_coconut_where_y2_0 - _coconut_where_y1_1) * 12 + _coconut_where_m2_0 - _coconut_where_m1_0, later, earlier)  #437 (line in Coconut source)


    return CalendarDiffDays(_coconut_where_months_1, diffDays(later, add_months(_coconut_where_months_1, earlier)))  #435 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_diff_months)  #431 (line in Coconut source)


@_coconut_tco  #440 (line in Coconut source)
def diffGregorianDurationClip(day2: Day, day1: Day) -> CalendarDiffDays:  #440 (line in Coconut source)
    """
    diffGregorianDurationClip :: Day -> Day -> CalendarDiffDays
    -- day2 - day1, with as many whole months as possible, so that
    --  addGregorianDurationClip(diffGregorianDurationClip(d2, d1), d1) == d2
    """  #445 (line in Coconut source)
    return _coconut_tail_call_of(_diff_months)(toGregorian, addGregorianMonthsClip, day2, day1)  #446 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(diffGregorianDurationClip)  #440 (line in Coconut source)


@_coconut_tco  #449 (line in Coconut source)
def diffGregorianDurationRollOver(day2: Day, day1: Day) -> CalendarDiffDays:  #449 (line in Coconut source)
    """
    diffGregorianDurationRollOver :: Day -> Day -> CalendarDiffDays
    """  #452 (line in Coconut source)
    return _coconut_tail_call_of(_diff_months)(toGregorian, addGregorianMonthsRollOver, day2, day1)  #453 (line in Coconut source)


# Periods of days:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(diffGregorianDurationRollOver)  #449 (line in Coconut source)


class DayPeriod(T.Protocol):  #459 (line in Coconut source)
    """
    class Ord p => DayPeriod p where
        periodFirstDay :: p -> Day
        periodLastDay :: p -> Day
        dayPeriod :: Day -> p
    -- a Day, a Data.Time.Calendar.Month or .Quarter, or a Year (an int)
    """  #466 (line in Coconut source)
    def __periodFirstDay__(self) -> Day:  #467 (line in Coconut source)
        ...  #467 (line in Coconut source)


    def __periodLastDay__(self) -> Day:  #469 (line in Coconut source)
        ...  #469 (line in Coconut source)


    @staticmethod  #471 (line in Coconut source)
    def __dayPeriod__(day: Day, /) -> T.Any:  #472 (line in Coconut source)
        ...  #472 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #472 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #472 (line in Coconut source)

if TYPE_CHECKING:  #475 (line in Coconut source)
    @_coconut_tco  #475 (line in Coconut source)
    def periodFirstDay(p: T.Any) -> Day:  #475 (line in Coconut source)
        """
    periodFirstDay :: DayPeriod p => p -> Day
    """  #475 (line in Coconut source)

        if _coconut.isinstance(p, Day):  #480 (line in Coconut source)
            day = p  #480 (line in Coconut source)
            return day  #480 (line in Coconut source)
        if _coconut.isinstance(p, int):  #481 (line in Coconut source)
            year = p  #481 (line in Coconut source)
            return fromOrdinalDate(year, 1)  #481 (line in Coconut source)
        return method(p, "__periodFirstDay__")()  #482 (line in Coconut source)


else:  #475 (line in Coconut source)
    @_coconut_tco  #475 (line in Coconut source)
    @_coconut_match_params('0 p', {"p": 'T.Any', "return": 'Day'})  #478 (line in Coconut source)
    def periodFirstDay(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #475 (line in Coconut source)
        """
    periodFirstDay :: DayPeriod p => p -> Day
    """  #475 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #475 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #475 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #475 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #475 (line in Coconut source)
        if not _coconut_match_check_0:  #480 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #480 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("day" in _coconut_match_kwargs)):  #480 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("day")  #480 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_0, Day):  #480 (line in Coconut source)
                    _coconut_match_set_name_day = _coconut_match_temp_0  #480 (line in Coconut source)
                    if not _coconut_match_kwargs:  #480 (line in Coconut source)
                        _coconut_match_check_0 = True  #480 (line in Coconut source)
            if _coconut_match_check_0:  #480 (line in Coconut source)
                day = _coconut_match_set_name_day  #480 (line in Coconut source)

                return day  #480 (line in Coconut source)

        if not _coconut_match_check_0:  #481 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #481 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("year" in _coconut_match_kwargs)):  #481 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("year")  #481 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_1, int):  #481 (line in Coconut source)
                    _coconut_match_set_name_year = _coconut_match_temp_1  #481 (line in Coconut source)
                    if not _coconut_match_kwargs:  #481 (line in Coconut source)
                        _coconut_match_check_0 = True  #481 (line in Coconut source)
            if _coconut_match_check_0:  #481 (line in Coconut source)
                year = _coconut_match_set_name_year  #481 (line in Coconut source)

                return _coconut_tail_call_of(fromOrdinalDate)(year, 1)  #481 (line in Coconut source)

        if not _coconut_match_check_0:  #482 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #482 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)):  #482 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #482 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_2  #482 (line in Coconut source)
                if not _coconut_match_kwargs:  #482 (line in Coconut source)
                    _coconut_match_check_0 = True  #482 (line in Coconut source)
            if _coconut_match_check_0:  #482 (line in Coconut source)
                p = _coconut_match_set_name_p  #482 (line in Coconut source)

                return _coconut_tail_call_of(method(p, "__periodFirstDay__"))()  #482 (line in Coconut source)



        if _coconut_match_check_0 is False:  #475 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def periodFirstDay:', _coconut_match_args, _coconut_match_kwargs)  #475 (line in Coconut source)




if TYPE_CHECKING:  #485 (line in Coconut source)
    @_coconut_tco  #485 (line in Coconut source)
    def periodLastDay(p: T.Any) -> Day:  #485 (line in Coconut source)
        """
    periodLastDay :: DayPeriod p => p -> Day
    """  #485 (line in Coconut source)

        if _coconut.isinstance(p, Day):  #490 (line in Coconut source)
            day = p  #490 (line in Coconut source)
            return day  #490 (line in Coconut source)
        if _coconut.isinstance(p, int):  #491 (line in Coconut source)
            year = p  #491 (line in Coconut source)
            return fromOrdinalDate(year, 366)  #491 (line in Coconut source)
        return method(p, "__periodLastDay__")()  #492 (line in Coconut source)


else:  #485 (line in Coconut source)
    @_coconut_tco  #485 (line in Coconut source)
    @_coconut_match_params('0 p', {"p": 'T.Any', "return": 'Day'})  #488 (line in Coconut source)
    def periodLastDay(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #485 (line in Coconut source)
        """
    periodLastDay :: DayPeriod p => p -> Day
    """  #485 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #485 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #485 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #485 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #485 (line in Coconut source)
        if not _coconut_match_check_1:  #490 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #490 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("day" in _coconut_match_kwargs)):  #490 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("day")  #490 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_3, Day):  #490 (line in Coconut source)
                    _coconut_match_set_name_day = _coconut_match_temp_3  #490 (line in Coconut source)
                    if not _coconut_match_kwargs:  #490 (line in Coconut source)
                        _coconut_match_check_1 = True  #490 (line in Coconut source)
            if _coconut_match_check_1:  #490 (line in Coconut source)
                day = _coconut_match_set_name_day  #490 (line in Coconut source)

                return day  #490 (line in Coconut source)

        if not _coconut_match_check_1:  #491 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #491 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("year" in _coconut_match_kwargs)):  #491 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("year")  #491 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_4, int):  #491 (line in Coconut source)
                    _coconut_match_set_name_year = _coconut_match_temp_4  #491 (line in Coconut source)
                    if not _coconut_match_kwargs:  #491 (line in Coconut source)
                        _coconut_match_check_1 = True  #491 (line in Coconut source)
            if _coconut_match_check_1:  #491 (line in Coconut source)
                year = _coconut_match_set_name_year  #491 (line in Coconut source)

                return _coconut_tail_call_of(fromOrdinalDate)(year, 366)  #491 (line in Coconut source)

        if not _coconut_match_check_1:  #492 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #492 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)):  #492 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #492 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_5  #492 (line in Coconut source)
                if not _coconut_match_kwargs:  #492 (line in Coconut source)
                    _coconut_match_check_1 = True  #492 (line in Coconut source)
            if _coconut_match_check_1:  #492 (line in Coconut source)
                p = _coconut_match_set_name_p  #492 (line in Coconut source)

                return _coconut_tail_call_of(method(p, "__periodLastDay__"))()  #492 (line in Coconut source)



        if _coconut_match_check_1 is False:  #485 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def periodLastDay:', _coconut_match_args, _coconut_match_kwargs)  #485 (line in Coconut source)




if TYPE_CHECKING:  #495 (line in Coconut source)
    @_coconut_tco  #495 (line in Coconut source)
    def dayPeriod(tp: T.Any, day: Day) -> T.Any:  #495 (line in Coconut source)
        """
    dayPeriod :: DayPeriod p => Day -> p
    -- the period of type tp (such as Month) that day is in
    """  #495 (line in Coconut source)

        _coconut_case_tp_0 = tp  #501 (line in Coconut source)
        if unalias(_coconut_case_tp_0) is not _coconut_case_tp_0:  #501 (line in Coconut source)
            return dayPeriod(unalias(_coconut_case_tp_0), day)  #501 (line in Coconut source)
        _coconut_case_item_0 = tp  #502 (line in Coconut source)
        if _coconut.bool():  #502 (line in Coconut source)
            return day  #502 (line in Coconut source)
        _coconut_case_item_1 = tp  #503 (line in Coconut source)
        if _coconut.bool():  #503 (line in Coconut source)
            return toOrdinalDate(day)[0]  #503 (line in Coconut source)
        _coconut_case_tp_1 = _coconut_sentinel  #504 (line in Coconut source)
        return method(_coconut_case_tp_1, "__dayPeriod__")(day)  #504 (line in Coconut source)


else:  #495 (line in Coconut source)
    @_coconut_tco  #495 (line in Coconut source)
    @_coconut_match_params('0 tp, day', {"tp": 'T.Any', "day": 'Day', "return": 'T.Any'})  #499 (line in Coconut source)
    def dayPeriod(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #495 (line in Coconut source)
        """
    dayPeriod :: DayPeriod p => Day -> p
    -- the period of type tp (such as Month) that day is in
    """  #495 (line in Coconut source)
        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #495 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #495 (line in Coconut source)
        while True:  #495 (line in Coconut source)

            _coconut_match_check_2 = False  # type: _coconut.bool  #495 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #495 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #495 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #495 (line in Coconut source)
            if not _coconut_match_check_2:  #501 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #501 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("day" in _coconut_match_kwargs)):  #501 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #501 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("day")  #501 (line in Coconut source)
                    _coconut_match_set_name_tp = _coconut_match_temp_6  #501 (line in Coconut source)
                    _coconut_match_set_name_day = _coconut_match_temp_7  #501 (line in Coconut source)
                    if not _coconut_match_kwargs:  #501 (line in Coconut source)
                        _coconut_match_check_2 = True  #501 (line in Coconut source)
                if _coconut_match_check_2:  #501 (line in Coconut source)
                    tp = _coconut_match_set_name_tp  #501 (line in Coconut source)
                    day = _coconut_match_set_name_day  #501 (line in Coconut source)
                    if unalias(tp) is not tp:  #501 (line in Coconut source)

                        try:  #501 (line in Coconut source)
                            _coconut_tre_check_0 = dayPeriod is _coconut_recursive_func_0  #501 (line in Coconut source)
                        except _coconut.NameError:  #501 (line in Coconut source)
                            _coconut_tre_check_0 = False  #501 (line in Coconut source)
                        if _coconut_tre_check_0:  #501 (line in Coconut source)
                            (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(unalias(tp), day)  #501 (line in Coconut source)
                            continue  #501 (line in Coconut source)
                        else:  #501 (line in Coconut source)
                            return _coconut_tail_call_of(dayPeriod)(unalias(tp), day)  #501 (line in Coconut source)

                    else:  #501 (line in Coconut source)
                        _coconut_match_check_2 = False  #501 (line in Coconut source)

            if not _coconut_match_check_2:  #502 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #502 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("day" in _coconut_match_kwargs)):  #502 (line in Coconut source)
                    if _coconut_match_args[0] == Day:  #502 (line in Coconut source)
                        _coconut_match_temp_8 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("day")  #502 (line in Coconut source)
                        _coconut_match_set_name_day = _coconut_match_temp_8  #502 (line in Coconut source)
                        if not _coconut_match_kwargs:  #502 (line in Coconut source)
                            _coconut_match_check_2 = True  #502 (line in Coconut source)
                if _coconut_match_check_2:  #502 (line in Coconut source)
                    day = _coconut_match_set_name_day  #502 (line in Coconut source)

                    return day  #502 (line in Coconut source)

            if not _coconut_match_check_2:  #503 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #503 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("day" in _coconut_match_kwargs)):  #503 (line in Coconut source)
                    if _coconut_match_args[0] == int:  #503 (line in Coconut source)
                        _coconut_match_temp_9 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("day")  #503 (line in Coconut source)
                        _coconut_match_set_name_day = _coconut_match_temp_9  #503 (line in Coconut source)
                        if not _coconut_match_kwargs:  #503 (line in Coconut source)
                            _coconut_match_check_2 = True  #503 (line in Coconut source)
                if _coconut_match_check_2:  #503 (line in Coconut source)
                    day = _coconut_match_set_name_day  #503 (line in Coconut source)

                    return toOrdinalDate(day)[0]  #503 (line in Coconut source)

            if not _coconut_match_check_2:  #504 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #504 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("day" in _coconut_match_kwargs)):  #504 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #504 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("day")  #504 (line in Coconut source)
                    _coconut_match_set_name_tp = _coconut_match_temp_10  #504 (line in Coconut source)
                    _coconut_match_set_name_day = _coconut_match_temp_11  #504 (line in Coconut source)
                    if not _coconut_match_kwargs:  #504 (line in Coconut source)
                        _coconut_match_check_2 = True  #504 (line in Coconut source)
                if _coconut_match_check_2:  #504 (line in Coconut source)
                    tp = _coconut_match_set_name_tp  #504 (line in Coconut source)
                    day = _coconut_match_set_name_day  #504 (line in Coconut source)

                    return _coconut_tail_call_of(method(tp, "__dayPeriod__"))(day)  #504 (line in Coconut source)



            if _coconut_match_check_2 is False:  #495 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def dayPeriod:', _coconut_match_args, _coconut_match_kwargs)  #495 (line in Coconut source)
            return None  #495 (line in Coconut source)

    _coconut_recursive_func_0 = dayPeriod  #495 (line in Coconut source)



def periodAllDays(p: T.Any) -> T.List[Day]:  #507 (line in Coconut source)
    """
    periodAllDays :: DayPeriod p => p -> [Day]
    """  #510 (line in Coconut source)
    return [addDays(n, periodFirstDay(p)) for n in range(periodLength(p))]  #511 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(periodAllDays)  #507 (line in Coconut source)


def periodLength(p: T.Any) -> int:  #514 (line in Coconut source)
    """
    periodLength :: DayPeriod p => p -> Int
    -- how many days are in p
    """  #518 (line in Coconut source)
    return diffDays(periodLastDay(p), periodFirstDay(p)) + 1  #519 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(periodLength)  #514 (line in Coconut source)


def periodIn(p: T.Any, day: Day) -> bool:  #522 (line in Coconut source)
    """
    periodIn :: DayPeriod p => p -> Day -> Bool
    """  #525 (line in Coconut source)
    return periodFirstDay(p) <= day <= periodLastDay(p)  #526 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(periodIn)  #522 (line in Coconut source)


def periodFromDay(tp: T.Any, day: Day) -> (_coconut.typing.Tuple[T.Any, int]):  #529 (line in Coconut source)
    """
    periodFromDay :: DayPeriod p => Day -> (p, Int)
    -- the period of type tp that day is in, and the day's number in it, from 1
    """  #533 (line in Coconut source)
    _coconut_where_p_0 = dayPeriod(tp, day)  #535 (line in Coconut source)


    return (_coconut_where_p_0, diffDays(day, periodFirstDay(_coconut_where_p_0)) + 1)  #534 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(periodFromDay)  #529 (line in Coconut source)


@_coconut_tco  #538 (line in Coconut source)
def periodToDay(p: T.Any, n: int) -> Day:  #538 (line in Coconut source)
    """
    periodToDay :: DayPeriod p => p -> Int -> Day
    -- the inverse of periodFromDay
    """  #542 (line in Coconut source)
    return _coconut_tail_call_of(addDays)(n - 1, periodFirstDay(p))  #543 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(periodToDay)  #538 (line in Coconut source)


@_coconut_tco  #546 (line in Coconut source)
def periodToDayClip(p: T.Any, n: int) -> Day:  #546 (line in Coconut source)
    """
    periodToDayClip :: DayPeriod p => p -> Int -> Day
    """  #549 (line in Coconut source)
    return _coconut_tail_call_of(periodToDay)(p, _clip(1, periodLength(p), n))  #550 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(periodToDayClip)  #546 (line in Coconut source)


@_coconut_tco  #553 (line in Coconut source)
def periodToDayValid(p: T.Any, n: int) -> Maybe[Day]:  #553 (line in Coconut source)
    """
    periodToDayValid :: DayPeriod p => p -> Int -> Maybe Day
    """  #556 (line in Coconut source)
    if 1 <= n <= periodLength(p):  #557 (line in Coconut source)
        return _coconut_tail_call_of(Just)(periodToDay(p, n))  #557 (line in Coconut source)
    return nothing  #557 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(periodToDayValid)  #553 (line in Coconut source)


__all__ = [  #560 (line in Coconut source)
    "Day",  #561 (line in Coconut source)
    "ModifiedJulianDay",  #562 (line in Coconut source)
    "toModifiedJulianDay",  #563 (line in Coconut source)
    "isLeapYear",  #564 (line in Coconut source)
    "toOrdinalDate",  #565 (line in Coconut source)
    "fromOrdinalDate",  #566 (line in Coconut source)
    "fromOrdinalDateValid",  #567 (line in Coconut source)
    "gregorianMonthLength",  #568 (line in Coconut source)
    "fromGregorian",  #569 (line in Coconut source)
    "fromGregorianValid",  #570 (line in Coconut source)
    "toGregorian",  #571 (line in Coconut source)
    "showGregorian",  #572 (line in Coconut source)
    "addDays",  #573 (line in Coconut source)
    "diffDays",  #574 (line in Coconut source)
    "addGregorianMonthsClip",  #575 (line in Coconut source)
    "addGregorianMonthsRollOver",  #576 (line in Coconut source)
    "addGregorianYearsClip",  #577 (line in Coconut source)
    "addGregorianYearsRollOver",  #578 (line in Coconut source)
    "toWeekDate",  #579 (line in Coconut source)
    "fromWeekDate",  #580 (line in Coconut source)
    "sundayStartWeek",  #581 (line in Coconut source)
    "mondayStartWeek",  #582 (line in Coconut source)
    "DayOfWeek",  #583 (line in Coconut source)
    "Monday",  #584 (line in Coconut source)
    "Tuesday",  #585 (line in Coconut source)
    "Wednesday",  #586 (line in Coconut source)
    "Thursday",  #587 (line in Coconut source)
    "Friday",  #588 (line in Coconut source)
    "Saturday",  #589 (line in Coconut source)
    "Sunday",  #590 (line in Coconut source)
    "dayOfWeek",  #591 (line in Coconut source)
    "dayOfWeekDiff",  #592 (line in Coconut source)
    "firstDayOfWeekOnAfter",  #593 (line in Coconut source)
    "Year",  #594 (line in Coconut source)
    "MonthOfYear",  #595 (line in Coconut source)
    "DayOfMonth",  #596 (line in Coconut source)
    "DayOfYear",  #597 (line in Coconut source)
    "WeekOfYear",  #598 (line in Coconut source)
    "January",  #599 (line in Coconut source)
    "February",  #600 (line in Coconut source)
    "March",  #601 (line in Coconut source)
    "April",  #602 (line in Coconut source)
    "May",  #603 (line in Coconut source)
    "June",  #604 (line in Coconut source)
    "July",  #605 (line in Coconut source)
    "August",  #606 (line in Coconut source)
    "September",  #607 (line in Coconut source)
    "October",  #608 (line in Coconut source)
    "November",  #609 (line in Coconut source)
    "December",  #610 (line in Coconut source)
    "CommonEra",  #611 (line in Coconut source)
    "BeforeCommonEra",  #612 (line in Coconut source)
    "YearMonthDay",  #613 (line in Coconut source)
    "CalendarDiffDays",  #614 (line in Coconut source)
    "cdMonths",  #615 (line in Coconut source)
    "cdDays",  #616 (line in Coconut source)
    "calendarDay",  #617 (line in Coconut source)
    "calendarWeek",  #618 (line in Coconut source)
    "calendarMonth",  #619 (line in Coconut source)
    "calendarYear",  #620 (line in Coconut source)
    "scaleCalendarDiffDays",  #621 (line in Coconut source)
    "addGregorianDurationClip",  #622 (line in Coconut source)
    "addGregorianDurationRollOver",  #623 (line in Coconut source)
    "diffGregorianDurationClip",  #624 (line in Coconut source)
    "diffGregorianDurationRollOver",  #625 (line in Coconut source)
    "weekFirstDay",  #626 (line in Coconut source)
    "weekLastDay",  #627 (line in Coconut source)
    "weekAllDays",  #628 (line in Coconut source)
    "DayPeriod",  #629 (line in Coconut source)
    "periodFirstDay",  #630 (line in Coconut source)
    "periodLastDay",  #631 (line in Coconut source)
    "dayPeriod",  #632 (line in Coconut source)
    "periodAllDays",  #633 (line in Coconut source)
    "periodLength",  #634 (line in Coconut source)
    "periodIn",  #635 (line in Coconut source)
    "periodFromDay",  #636 (line in Coconut source)
    "periodToDay",  #637 (line in Coconut source)
    "periodToDayClip",  #638 (line in Coconut source)
    "periodToDayValid"]  #639 (line in Coconut source)
