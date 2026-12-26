#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x84c27596

# Compiled with Coconut version 3.4.0-post_dev75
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



if TYPE_CHECKING:  #11 (line in Coconut source)
    import typing as T  #11 (line in Coconut source)
else:  #11 (line in Coconut source)
    try:  #11 (line in Coconut source)
        T = _coconut.typing  #11 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #11 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #11 (line in Coconut source)

from prelude.base.deriving import deriving  #13 (line in Coconut source)
from prelude.base.deriving import Ord  #13 (line in Coconut source)
from prelude.base.deriving import Read  #13 (line in Coconut source)
from prelude.base.instances import method  #14 (line in Coconut source)
from prelude.base.types import Maybe  #15 (line in Coconut source)
from prelude.base.types import Just  #15 (line in Coconut source)
from prelude.base.types import nothing  #15 (line in Coconut source)
from prelude.util import unalias  #16 (line in Coconut source)


class Day(_coconut.NamedTuple("Day", [("toModifiedJulianDay", 'int')])):  #19 (line in Coconut source)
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
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #19 (line in Coconut source)
    def __hash__(self):  #19 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #19 (line in Coconut source)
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
    _coconut_where_y_1 = year - 1  #96 (line in Coconut source)


    return Day(  #88 (line in Coconut source)
        _clip(1, _year_length(year), day_of_year)  #89 (line in Coconut source)
        + 365 * _coconut_where_y_1 + _coconut_where_y_1 // 4 - _coconut_where_y_1 // 100 +  #90 (line in Coconut source)
        _coconut_where_y_1 // 400  #93 (line in Coconut source)
        - 678576)  #94 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromOrdinalDate)  #82 (line in Coconut source)


@_coconut_tco  #99 (line in Coconut source)
def fromOrdinalDateValid(year: int, day_of_year: int) -> Maybe:  #99 (line in Coconut source)
    """
    import Data.Time.Calendar.OrdinalDate
    fromOrdinalDateValid :: Year -> DayOfYear -> Maybe Day
    """  #103 (line in Coconut source)
    if 1 <= day_of_year <= _year_length(year):  #106 (line in Coconut source)
        return _coconut_tail_call_of(Just)(fromOrdinalDate(year, day_of_year))  #105 (line in Coconut source)
    return nothing  #107 (line in Coconut source)


# Gregorian dates:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromOrdinalDateValid)  #99 (line in Coconut source)


def gregorianMonthLength(year: int, month: int) -> int:  #114 (line in Coconut source)
    """
    gregorianMonthLength :: Year -> MonthOfYear -> DayOfMonth
    """  #117 (line in Coconut source)
    return _month_lengths(isLeapYear(year))[_clip(1, 12, month) - 1]  #118 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(gregorianMonthLength)  #114 (line in Coconut source)


@_coconut_tco  #121 (line in Coconut source)
def fromGregorian(year: int, month: int, day: int) -> Day:  #121 (line in Coconut source)
    """
    fromGregorian :: Year -> MonthOfYear -> DayOfMonth -> Day
    -- clips the month and day to valid values
    """  #125 (line in Coconut source)
    _coconut_where_m_0 = _clip(1, 12, month)  #129 (line in Coconut source)
    _coconut_where_k_0 = 0 if _coconut_where_m_0 <= 2 else -1 if isLeapYear(year) else -2  #130 (line in Coconut source)


    return _coconut_tail_call_of(fromOrdinalDate)(  #126 (line in Coconut source)
        year, (367 * _coconut_where_m_0 - 362) // 12 + _coconut_where_k_0 + _clip(1, gregorianMonthLength(year, _coconut_where_m_0), day))  #127 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromGregorian)  #121 (line in Coconut source)


@_coconut_tco  #133 (line in Coconut source)
def fromGregorianValid(year: int, month: int, day: int) -> Maybe:  #133 (line in Coconut source)
    """
    fromGregorianValid :: Year -> MonthOfYear -> DayOfMonth -> Maybe Day
    """  #136 (line in Coconut source)
    if 1 <= month <= 12 and 1 <= day <= gregorianMonthLength(  #137 (line in Coconut source)
        year, month):  #138 (line in Coconut source)
        return _coconut_tail_call_of(Just)(fromGregorian(year, month, day))  #137 (line in Coconut source)
    return nothing  #139 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromGregorianValid)  #133 (line in Coconut source)


def toGregorian(day: Day) -> (_coconut.typing.Tuple[int, int, int]):  #142 (line in Coconut source)
    """
    toGregorian :: Day -> (Year, MonthOfYear, DayOfMonth)
    """  #145 (line in Coconut source)
    _coconut_where_year_0, _coconut_where_day_of_year_0 = toOrdinalDate(day)  #147 (line in Coconut source)
    _coconut_where_starts_0 = (list)(_coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in (lambda: (0,), lambda: scan((_coconut.operator.add), _month_lengths(isLeapYear(_coconut_where_year_0)))))))  #148 (line in Coconut source)
    _coconut_where_month_0 = (  #149 (line in Coconut source)
        (_coconut_forward_compose(list, len))(  #152 (line in Coconut source)
        (takewhile)(_coconut_complex_partial(_coconut.operator.lt, {1: _coconut_where_day_of_year_0}, 2, ()), _coconut_where_starts_0)))  #151 (line in Coconut source)


    return (_coconut_where_year_0, _coconut_where_month_0, _coconut_where_day_of_year_0 - _coconut_where_starts_0[_coconut_where_month_0 - 1])  #146 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(toGregorian)  #142 (line in Coconut source)


def showGregorian(day: Day) -> str:  #156 (line in Coconut source)
    """
    showGregorian :: Day -> String
    -- YYYY-MM-DD
    """  #160 (line in Coconut source)
    _coconut_where_y_2, _coconut_where_m_1, _coconut_where_d_1 = toGregorian(day)  #162 (line in Coconut source)


    return f"{_show_year(_coconut_where_y_2)}-{_coconut_where_m_1:02d}-{_coconut_where_d_1:02d}"  #161 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(showGregorian)  #156 (line in Coconut source)


def _show_year(year: int) -> str:  #165 (line in Coconut source)
    return ("-" if year < 0 else "") + str(abs(year)).zfill(4)  #165 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_show_year)  #165 (line in Coconut source)


def addDays(n: int, day: Day) -> Day:  #168 (line in Coconut source)
    """
    addDays :: Integer -> Day -> Day
    """  #171 (line in Coconut source)
    return Day(day.toModifiedJulianDay + n)  #172 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(addDays)  #168 (line in Coconut source)


def diffDays(a: Day, b: Day) -> int:  #175 (line in Coconut source)
    """
    diffDays :: Day -> Day -> Integer
    -- a - b, in days
    """  #179 (line in Coconut source)
    return a.toModifiedJulianDay - b.toModifiedJulianDay  #180 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(diffDays)  #175 (line in Coconut source)


def _add_months(n: int, day: Day) -> (_coconut.typing.Tuple[int, int, int]):  #183 (line in Coconut source)
    """The year and month n months after day's, and day's day of the month."""  #184 (line in Coconut source)
    _coconut_where_y_3, _coconut_where_m_2, _coconut_where_d_2 = toGregorian(day)  #186 (line in Coconut source)
    _coconut_where_months_0 = _coconut_where_m_2 - 1 + n  #187 (line in Coconut source)


    return (_coconut_where_y_3 + _coconut_where_months_0 // 12, _coconut_where_months_0 % 12 + 1, _coconut_where_d_2)  #185 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_add_months)  #183 (line in Coconut source)


@_coconut_tco  #190 (line in Coconut source)
def addGregorianMonthsClip(n: int, day: Day) -> Day:  #190 (line in Coconut source)
    """
    addGregorianMonthsClip :: Integer -> Day -> Day
    -- n months later, clipping the day to the end of the month
    """  #194 (line in Coconut source)
    return _coconut_tail_call_of(fromGregorian)(*_add_months(n, day))  #195 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(addGregorianMonthsClip)  #190 (line in Coconut source)


@_coconut_tco  #198 (line in Coconut source)
def addGregorianMonthsRollOver(n: int, day: Day) -> Day:  #198 (line in Coconut source)
    """
    addGregorianMonthsRollOver :: Integer -> Day -> Day
    -- n months later, rolling a day past the end of the month into the next
    """  #202 (line in Coconut source)
    _coconut_where_y_4, _coconut_where_m_3, _coconut_where_d_3 = _add_months(n, day)  #204 (line in Coconut source)


    return _coconut_tail_call_of(addDays)(_coconut_where_d_3 - 1, fromGregorian(_coconut_where_y_4, _coconut_where_m_3, 1))  #203 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(addGregorianMonthsRollOver)  #198 (line in Coconut source)


@_coconut_tco  #207 (line in Coconut source)
def addGregorianYearsClip(n: int, day: Day) -> Day:  #207 (line in Coconut source)
    """
    addGregorianYearsClip :: Integer -> Day -> Day
    """  #210 (line in Coconut source)
    return _coconut_tail_call_of(addGregorianMonthsClip)(n * 12, day)  #211 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(addGregorianYearsClip)  #207 (line in Coconut source)


@_coconut_tco  #214 (line in Coconut source)
def addGregorianYearsRollOver(n: int, day: Day) -> Day:  #214 (line in Coconut source)
    """
    addGregorianYearsRollOver :: Integer -> Day -> Day
    """  #217 (line in Coconut source)
    return _coconut_tail_call_of(addGregorianMonthsRollOver)(n * 12, day)  #218 (line in Coconut source)


# Week dates:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(addGregorianYearsRollOver)  #214 (line in Coconut source)


def _iso_week_of(d: int, k: int) -> int:  #224 (line in Coconut source)
    return d // 7 - k // 7  #224 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_iso_week_of)  #224 (line in Coconut source)


def toWeekDate(day: Day) -> (_coconut.typing.Tuple[int, int, int]):  #227 (line in Coconut source)
    """
    import Data.Time.Calendar.WeekDate
    toWeekDate :: Day -> (Year, WeekOfYear, DayOfWeek)
    -- the ISO 8601 week date: the week-numbering year, the week (1 to 53),
    --  and the day of the week (1 for Monday to 7 for Sunday)
    """  #233 (line in Coconut source)
    _coconut_where_y0_0, _coconut_where_yd_0 = toOrdinalDate(day)  #235 (line in Coconut source)
    _coconut_where_d_4 = day.toModifiedJulianDay + 2  #236 (line in Coconut source)
    _coconut_where_first_week_0 = lambda y: _iso_week_of(_coconut_where_d_4, fromOrdinalDate(y, 6).toModifiedJulianDay)  #237 (line in Coconut source)
    _coconut_where_w0_0 = _iso_week_of(_coconut_where_d_4, _coconut_where_d_4 - _coconut_where_yd_0 + 4)  #238 (line in Coconut source)
    _coconut_where_y1_0, _coconut_where_w1_0 = ((_coconut_where_y0_0 - 1,  #239 (line in Coconut source)
        _coconut_where_first_week_0(_coconut_where_y0_0 - 1)) if _coconut_where_w0_0 == -1 else  #240 (line in Coconut source)
        (_coconut_where_y0_0 + 1, 0) if _coconut_where_w0_0 == 52 and _coconut_where_first_week_0(_coconut_where_y0_0 + 1) == 0  #241 (line in Coconut source)
        else (_coconut_where_y0_0, _coconut_where_w0_0))  #242 (line in Coconut source)


    return (_coconut_where_y1_0, _coconut_where_w1_0 + 1, _coconut_where_d_4 % 7 + 1)  #234 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(toWeekDate)  #227 (line in Coconut source)


def fromWeekDate(year: int, week: int, day_of_week: int) -> Day:  #246 (line in Coconut source)
    """
    import Data.Time.Calendar.WeekDate
    fromWeekDate :: Year -> WeekOfYear -> Int -> Day
    -- clips the week and day to valid values
    """  #251 (line in Coconut source)
    _coconut_where_k_1 = fromOrdinalDate(year, 6).toModifiedJulianDay  #259 (line in Coconut source)
    _coconut_where_long_year_0 = toWeekDate(fromOrdinalDate(year, 365))[1] == 53  #260 (line in Coconut source)


    return Day(  #252 (line in Coconut source)
        _coconut_where_k_1 - _coconut_where_k_1 % 7  #254 (line in Coconut source)
        + _clip(1, 53 if _coconut_where_long_year_0 else 52, week) * 7  #255 (line in Coconut source)
        + _clip(1, 7, day_of_week)  #256 (line in Coconut source)
        - 10)  #257 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromWeekDate)  #246 (line in Coconut source)


def sundayStartWeek(day: Day) -> (_coconut.typing.Tuple[int, int]):  #263 (line in Coconut source)
    """
    import Data.Time.Calendar.OrdinalDate
    sundayStartWeek :: Day -> (WeekOfYear, Int)
    -- the week of the year (weeks start on Sunday; days before the first
    --  Sunday are in week 0) and the day of the week (0 for Sunday)
    """  #269 (line in Coconut source)
    _coconut_where_yd_1 = toOrdinalDate(day)[1]  #271 (line in Coconut source)
    _coconut_where_d_5 = day.toModifiedJulianDay + 3  #272 (line in Coconut source)


    return (_coconut_where_d_5 // 7 - (_coconut_where_d_5 - _coconut_where_yd_1) // 7, _coconut_where_d_5 % 7)  #270 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(sundayStartWeek)  #263 (line in Coconut source)


def mondayStartWeek(day: Day) -> (_coconut.typing.Tuple[int, int]):  #275 (line in Coconut source)
    """
    import Data.Time.Calendar.OrdinalDate
    mondayStartWeek :: Day -> (WeekOfYear, Int)
    -- the week of the year (weeks start on Monday; days before the first
    --  Monday are in week 0) and the day of the week (1 for Monday)
    """  #281 (line in Coconut source)
    _coconut_where_yd_2 = toOrdinalDate(day)[1]  #283 (line in Coconut source)
    _coconut_where_d_6 = day.toModifiedJulianDay + 2  #284 (line in Coconut source)


    # Days of the week:


    return (_coconut_where_d_6 // 7 - (_coconut_where_d_6 - _coconut_where_yd_2) // 7, _coconut_where_d_6 % 7 + 1)  #282 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(mondayStartWeek)  #275 (line in Coconut source)


@deriving(Ord, Read)  #290 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('DayOfWeek'))  #291 (line in Coconut source)
class _coconut_union_DayOfWeek(_coconut.union_base):  #291 (line in Coconut source)
    """
    data DayOfWeek = Monday | Tuesday | Wednesday | Thursday | Friday | Saturday | Sunday
    -- fromEnum gives 1 for Monday through 7 for Sunday, and toEnum takes
    --  any Int (mod 7, with 0 for Sunday), so succ(Sunday()) is Monday()
    """  #296 (line in Coconut source)
    __slots__ = ()  #291 (line in Coconut source)
    if TYPE_CHECKING:  #291 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Monday], _coconut.typing.Type[Tuesday], _coconut.typing.Type[Wednesday], _coconut.typing.Type[Thursday], _coconut.typing.Type[Friday], _coconut.typing.Type[Saturday], _coconut.typing.Type[Sunday]], ...]]'  #291 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_DayOfWeek]]'  #291 (line in Coconut source)
    else:  #291 (line in Coconut source)
        _coconut_union_variants = ('Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday')  #291 (line in Coconut source)

    def __fromEnum__(self: DayOfWeek) -> int:  # pyright: ignore[reportGeneralTypeIssues]  #306 (line in Coconut source)
        return _days_of_week.index(self) + 1  #306 (line in Coconut source)


    @staticmethod  #308 (line in Coconut source)
    def __toEnum__(n: int) -> DayOfWeek:  #309 (line in Coconut source)
        return _days_of_week[(n - 1) % 7]  #309 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #291 (line in Coconut source)
class Monday(_coconut_union_DayOfWeek, _coconut.collections.namedtuple("Monday", ()), _coconut.union_variant):  #297 (line in Coconut source)
    __slots__ = ()  #297 (line in Coconut source)
    _coconut_is_data = True  #297 (line in Coconut source)
    __match_args__ = ()  #297 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #297 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #297 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #297 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #297 (line in Coconut source)
    def __eq__(self, other):  #297 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #297 (line in Coconut source)
    def __hash__(self):  #297 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #297 (line in Coconut source)
    if not TYPE_CHECKING:  #297 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #297 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #297 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #297 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #297 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #297 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #297 (line in Coconut source)

class Tuesday(_coconut_union_DayOfWeek, _coconut.collections.namedtuple("Tuesday", ()), _coconut.union_variant):  #298 (line in Coconut source)
    __slots__ = ()  #298 (line in Coconut source)
    _coconut_is_data = True  #298 (line in Coconut source)
    __match_args__ = ()  #298 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #298 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #298 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #298 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #298 (line in Coconut source)
    def __eq__(self, other):  #298 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #298 (line in Coconut source)
    def __hash__(self):  #298 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #298 (line in Coconut source)
    if not TYPE_CHECKING:  #298 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #298 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #298 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #298 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #298 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #298 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #298 (line in Coconut source)

class Wednesday(_coconut_union_DayOfWeek, _coconut.collections.namedtuple("Wednesday", ()), _coconut.union_variant):  #299 (line in Coconut source)
    __slots__ = ()  #299 (line in Coconut source)
    _coconut_is_data = True  #299 (line in Coconut source)
    __match_args__ = ()  #299 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #299 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #299 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #299 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #299 (line in Coconut source)
    def __eq__(self, other):  #299 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #299 (line in Coconut source)
    def __hash__(self):  #299 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #299 (line in Coconut source)
    if not TYPE_CHECKING:  #299 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #299 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #299 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #299 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #299 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #299 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #299 (line in Coconut source)

class Thursday(_coconut_union_DayOfWeek, _coconut.collections.namedtuple("Thursday", ()), _coconut.union_variant):  #300 (line in Coconut source)
    __slots__ = ()  #300 (line in Coconut source)
    _coconut_is_data = True  #300 (line in Coconut source)
    __match_args__ = ()  #300 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #300 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #300 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #300 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #300 (line in Coconut source)
    def __eq__(self, other):  #300 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #300 (line in Coconut source)
    def __hash__(self):  #300 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #300 (line in Coconut source)
    if not TYPE_CHECKING:  #300 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #300 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #300 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #300 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #300 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #300 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #300 (line in Coconut source)

class Friday(_coconut_union_DayOfWeek, _coconut.collections.namedtuple("Friday", ()), _coconut.union_variant):  #301 (line in Coconut source)
    __slots__ = ()  #301 (line in Coconut source)
    _coconut_is_data = True  #301 (line in Coconut source)
    __match_args__ = ()  #301 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #301 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #301 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #301 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #301 (line in Coconut source)
    def __eq__(self, other):  #301 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #301 (line in Coconut source)
    def __hash__(self):  #301 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #301 (line in Coconut source)
    if not TYPE_CHECKING:  #301 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #301 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #301 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #301 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #301 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #301 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #301 (line in Coconut source)

class Saturday(_coconut_union_DayOfWeek, _coconut.collections.namedtuple("Saturday", ()), _coconut.union_variant):  #302 (line in Coconut source)
    __slots__ = ()  #302 (line in Coconut source)
    _coconut_is_data = True  #302 (line in Coconut source)
    __match_args__ = ()  #302 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #302 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #302 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #302 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #302 (line in Coconut source)
    def __eq__(self, other):  #302 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #302 (line in Coconut source)
    def __hash__(self):  #302 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #302 (line in Coconut source)
    if not TYPE_CHECKING:  #302 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #302 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #302 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #302 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #302 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #302 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #302 (line in Coconut source)

class Sunday(_coconut_union_DayOfWeek, _coconut.collections.namedtuple("Sunday", ()), _coconut.union_variant):  #303 (line in Coconut source)
    __slots__ = ()  #303 (line in Coconut source)
    _coconut_is_data = True  #303 (line in Coconut source)
    __match_args__ = ()  #303 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #303 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #303 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #303 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #303 (line in Coconut source)
    def __eq__(self, other):  #303 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #303 (line in Coconut source)
    def __hash__(self):  #303 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #303 (line in Coconut source)
    if not TYPE_CHECKING:  #303 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #303 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #303 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #303 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #303 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #303 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #303 (line in Coconut source)


if TYPE_CHECKING:  #291 (line in Coconut source)
    DayOfWeek = Monday | Tuesday | Wednesday | Thursday | Friday | Saturday | Sunday  #291 (line in Coconut source)
else:  #291 (line in Coconut source)
    _coconut_union_DayOfWeek.__union_variants__ = (Monday, Tuesday, Wednesday, Thursday, Friday, Saturday, Sunday)  #291 (line in Coconut source)
    _coconut_union_DayOfWeek.__union__ = _coconut_union_DayOfWeek  #291 (line in Coconut source)
    DayOfWeek = _coconut_union_DayOfWeek  #291 (line in Coconut source)

_days_of_week: T.Tuple[DayOfWeek, ...] = (  #312 (line in Coconut source)
    Monday(), Tuesday(), Wednesday(), Thursday(), Friday(), Saturday(), Sunday())  #313 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(),  #312 (line in Coconut source)
    _coconut.globals())  #313 (line in Coconut source)


def dayOfWeek(day: Day) -> DayOfWeek:  #317 (line in Coconut source)
    """
    dayOfWeek :: Day -> DayOfWeek
    """  #320 (line in Coconut source)
    return _days_of_week[(day.toModifiedJulianDay + 2) % 7]  #321 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dayOfWeek)  #317 (line in Coconut source)


def dayOfWeekDiff(a: DayOfWeek, b: DayOfWeek) -> int:  #324 (line in Coconut source)
    """
    dayOfWeekDiff :: DayOfWeek -> DayOfWeek -> Int
    -- the number of days from b forward to a (0 to 6)
    """  #328 (line in Coconut source)
    return (a.__fromEnum__() - b.__fromEnum__()) % 7  #329 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dayOfWeekDiff)  #324 (line in Coconut source)


@_coconut_tco  #332 (line in Coconut source)
def firstDayOfWeekOnAfter(dw: DayOfWeek, day: Day) -> Day:  #332 (line in Coconut source)
    """
    firstDayOfWeekOnAfter :: DayOfWeek -> Day -> Day
    -- the first day on or after day that's a dw
    """  #336 (line in Coconut source)
    return _coconut_tail_call_of(addDays)(dayOfWeekDiff(dw, dayOfWeek(day)), day)  #337 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(firstDayOfWeekOnAfter)  #332 (line in Coconut source)


YearMonthDay = fromGregorian  #340 (line in Coconut source)


def CommonEra(n: int) -> int:  #343 (line in Coconut source)
    """
    pattern CommonEra :: Integer -> Year
    -- the year n CE
    """  #347 (line in Coconut source)
    return n  #348 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(CommonEra)  #343 (line in Coconut source)


def BeforeCommonEra(n: int) -> int:  #351 (line in Coconut source)
    """
    pattern BeforeCommonEra :: Integer -> Year
    -- the year n BCE: 1 BCE is the year 0
    """  #355 (line in Coconut source)
    return 1 - n  #356 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(BeforeCommonEra)  #351 (line in Coconut source)


@_coconut_tco  #359 (line in Coconut source)
def weekFirstDay(first: DayOfWeek, day: Day) -> Day:  #359 (line in Coconut source)
    """
    weekFirstDay :: DayOfWeek -> Day -> Day
    -- the first day of day's week, if weeks start on first
    """  #363 (line in Coconut source)
    return _coconut_tail_call_of(addDays)(-dayOfWeekDiff(dayOfWeek(day), first), day)  #364 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(weekFirstDay)  #359 (line in Coconut source)


@_coconut_tco  #367 (line in Coconut source)
def weekLastDay(first: DayOfWeek, day: Day) -> Day:  #367 (line in Coconut source)
    """
    weekLastDay :: DayOfWeek -> Day -> Day
    """  #370 (line in Coconut source)
    return _coconut_tail_call_of(addDays)(6, weekFirstDay(first, day))  #371 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(weekLastDay)  #367 (line in Coconut source)


def weekAllDays(first: DayOfWeek, day: Day) -> T.List[Day]:  #374 (line in Coconut source)
    """
    weekAllDays :: DayOfWeek -> Day -> [Day]
    """  #377 (line in Coconut source)
    _coconut_where_start_0 = weekFirstDay(first, day)  #379 (line in Coconut source)


    # Lengths of time in months and days:


    return [addDays(n, _coconut_where_start_0) for n in range(7)]  #378 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(weekAllDays)  #374 (line in Coconut source)


class CalendarDiffDays(_coconut.NamedTuple("CalendarDiffDays", [("cdMonths", 'int'), ("cdDays", 'int')])):  #385 (line in Coconut source)
    """
    data CalendarDiffDays = CalendarDiffDays {cdMonths :: Integer, cdDays :: Integer}
    -- a number of months and a number of days; a Monoid under addition,
    --  shown as P1M2D
    """  #390 (line in Coconut source)

    __slots__ = ()  #385 (line in Coconut source)
    _coconut_is_data = True  #385 (line in Coconut source)
    __match_args__ = ('cdMonths', 'cdDays')  #385 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #385 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #385 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #385 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #385 (line in Coconut source)
    def __eq__(self, other):  #385 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #385 (line in Coconut source)
    def __hash__(self):  #385 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #385 (line in Coconut source)
    if not TYPE_CHECKING:  #385 (line in Coconut source)
        cdMonths: int  #385 (line in Coconut source)
        cdDays: int  #385 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #385 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #385 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #385 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #385 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #385 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (cdMonths, cdDays,) = _coconut.data_field_getters(2)  #385 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #385 (line in Coconut source)

    def __mappend__(self, other: CalendarDiffDays) -> CalendarDiffDays:  #392 (line in Coconut source)
        return CalendarDiffDays(self.cdMonths + other.cdMonths, self.cdDays + other.cdDays)  #393 (line in Coconut source)


    @staticmethod  #395 (line in Coconut source)
    def __mempty__() -> CalendarDiffDays:  #396 (line in Coconut source)
        return CalendarDiffDays(0, 0)  #396 (line in Coconut source)


    def __show__(self) -> str:  #398 (line in Coconut source)
        return f"P{self.cdMonths}M{self.cdDays}D"  #398 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('cdMonths', 'cdDays'))  #398 (line in Coconut source)

cdMonths = ((lambda _coconut_obj: _coconut_obj.cdMonths) if TYPE_CHECKING else _coconut.operator.attrgetter("cdMonths"))  #401 (line in Coconut source)
cdDays = ((lambda _coconut_obj: _coconut_obj.cdDays) if TYPE_CHECKING else _coconut.operator.attrgetter("cdDays"))  #402 (line in Coconut source)

calendarDay: CalendarDiffDays = CalendarDiffDays(0, 1)  #404 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #404 (line in Coconut source)
calendarWeek: CalendarDiffDays = CalendarDiffDays(0, 7)  #405 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #405 (line in Coconut source)
calendarMonth: CalendarDiffDays = CalendarDiffDays(1, 0)  #406 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #406 (line in Coconut source)
calendarYear: CalendarDiffDays = CalendarDiffDays(12, 0)  #407 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #407 (line in Coconut source)


def scaleCalendarDiffDays(k: int, d: CalendarDiffDays) -> CalendarDiffDays:  #410 (line in Coconut source)
    """
    scaleCalendarDiffDays :: Integer -> CalendarDiffDays -> CalendarDiffDays
    """  #413 (line in Coconut source)
    return CalendarDiffDays(k * d.cdMonths, k * d.cdDays)  #414 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scaleCalendarDiffDays)  #410 (line in Coconut source)


@_coconut_tco  #417 (line in Coconut source)
def addGregorianDurationClip(d: CalendarDiffDays, day: Day) -> Day:  #417 (line in Coconut source)
    """
    addGregorianDurationClip :: CalendarDiffDays -> Day -> Day
    -- adds the months (as addGregorianMonthsClip does), and then the days
    """  #421 (line in Coconut source)
    return _coconut_tail_call_of(addDays)(d.cdDays, addGregorianMonthsClip(d.cdMonths, day))  #422 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(addGregorianDurationClip)  #417 (line in Coconut source)


@_coconut_tco  #425 (line in Coconut source)
def addGregorianDurationRollOver(d: CalendarDiffDays, day: Day) -> Day:  #425 (line in Coconut source)
    """
    addGregorianDurationRollOver :: CalendarDiffDays -> Day -> Day
    """  #428 (line in Coconut source)
    return _coconut_tail_call_of(addDays)(d.cdDays, addGregorianMonthsRollOver(d.cdMonths, day))  #429 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(addGregorianDurationRollOver)  #425 (line in Coconut source)


def _whole_months(  #432 (line in Coconut source)
    add_months: _coconut.typing.Callable[[int, T.Any], T.Any],  #433 (line in Coconut source)
    most: int,  #434 (line in Coconut source)
    later: T.Any,  #435 (line in Coconut source)
    earlier: T.Any  #436 (line in Coconut source)
    ) -> int:  #437 (line in Coconut source)
    """The most whole months from earlier that don't go past later, given that it's most or a little less."""  #438 (line in Coconut source)
    return (  #439 (line in Coconut source)
        next((n for n in range(most, -1, -1) if add_months(n, earlier) <= later))  #440 (line in Coconut source)
        if later >= earlier  #441 (line in Coconut source)
        else next((n for n in range(most, 1) if add_months(n, earlier) >= later)))  #442 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_whole_months)  #432 (line in Coconut source)


def _diff_months(  #446 (line in Coconut source)
    to_date: _coconut.typing.Callable[[Day], (_coconut.typing.Tuple[int, int, int])],  #447 (line in Coconut source)
    add_months: _coconut.typing.Callable[[int, Day], Day],  #448 (line in Coconut source)
    later: Day,  #449 (line in Coconut source)
    earlier: Day  #450 (line in Coconut source)
    ) -> CalendarDiffDays:  #451 (line in Coconut source)
    """The most whole months from earlier that don't go past later, and then the days that are left."""  #452 (line in Coconut source)
    (_coconut_where_y1_1, _coconut_where_m1_0), (_coconut_where_y2_0, _coconut_where_m2_0) = to_date(earlier)[:2], to_date(later)[:2]  #454 (line in Coconut source)
    _coconut_where_months_1 = _whole_months(add_months, (_coconut_where_y2_0 - _coconut_where_y1_1) * 12 + _coconut_where_m2_0 - _coconut_where_m1_0, later, earlier)  #455 (line in Coconut source)


    return CalendarDiffDays(_coconut_where_months_1, diffDays(later, add_months(_coconut_where_months_1, earlier)))  #453 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_diff_months)  #446 (line in Coconut source)


@_coconut_tco  #458 (line in Coconut source)
def diffGregorianDurationClip(day2: Day, day1: Day) -> CalendarDiffDays:  #458 (line in Coconut source)
    """
    diffGregorianDurationClip :: Day -> Day -> CalendarDiffDays
    -- day2 - day1, with as many whole months as possible, so that
    --  addGregorianDurationClip(diffGregorianDurationClip(d2, d1), d1) == d2
    """  #463 (line in Coconut source)
    return _coconut_tail_call_of(_diff_months)(toGregorian, addGregorianMonthsClip, day2, day1)  #464 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(diffGregorianDurationClip)  #458 (line in Coconut source)


@_coconut_tco  #467 (line in Coconut source)
def diffGregorianDurationRollOver(day2: Day, day1: Day) -> CalendarDiffDays:  #467 (line in Coconut source)
    """
    diffGregorianDurationRollOver :: Day -> Day -> CalendarDiffDays
    """  #470 (line in Coconut source)
    return _coconut_tail_call_of(_diff_months)(toGregorian, addGregorianMonthsRollOver, day2, day1)  #471 (line in Coconut source)


# Periods of days:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(diffGregorianDurationRollOver)  #467 (line in Coconut source)


class DayPeriod(T.Protocol):  #477 (line in Coconut source)
    """
    class Ord p => DayPeriod p where
        periodFirstDay :: p -> Day
        periodLastDay :: p -> Day
        dayPeriod :: Day -> p
    -- a Day, a Data.Time.Calendar.Month or .Quarter, or a Year (an int)
    """  #484 (line in Coconut source)
    def __periodFirstDay__(self) -> Day:  #485 (line in Coconut source)
        ...  #485 (line in Coconut source)


    def __periodLastDay__(self) -> Day:  #487 (line in Coconut source)
        ...  #487 (line in Coconut source)


    @staticmethod  #489 (line in Coconut source)
    def __dayPeriod__(day: Day, /) -> T.Any:  #490 (line in Coconut source)
        ...  #490 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #490 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #490 (line in Coconut source)

if TYPE_CHECKING:  #493 (line in Coconut source)
    @_coconut_tco  #493 (line in Coconut source)
    def periodFirstDay(p: T.Any) -> Day:  #493 (line in Coconut source)
        """
    periodFirstDay :: DayPeriod p => p -> Day
    """  #493 (line in Coconut source)

        if _coconut.isinstance(p, Day):  #498 (line in Coconut source)
            day = p  #498 (line in Coconut source)
            return day  #498 (line in Coconut source)
        if _coconut.isinstance(p, int):  #499 (line in Coconut source)
            year = p  #499 (line in Coconut source)
            return fromOrdinalDate(year, 1)  #499 (line in Coconut source)
        return method(p, "__periodFirstDay__")()  #500 (line in Coconut source)


else:  #493 (line in Coconut source)
    @_coconut_tco  #493 (line in Coconut source)
    @_coconut_match_params('0 p', {"p": 'T.Any', "return": 'Day'})  #493 (line in Coconut source)
    def periodFirstDay(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #493 (line in Coconut source)
        """
    periodFirstDay :: DayPeriod p => p -> Day
    """  #493 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #493 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #493 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #493 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #493 (line in Coconut source)
        if not _coconut_match_check_0:  #498 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #498 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("day" in _coconut_match_kwargs)):  #498 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("day")  #498 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_0, Day):  #498 (line in Coconut source)
                    _coconut_match_set_name_day = _coconut_match_temp_0  #498 (line in Coconut source)
                    if not _coconut_match_kwargs:  #498 (line in Coconut source)
                        _coconut_match_check_0 = True  #498 (line in Coconut source)
            if _coconut_match_check_0:  #498 (line in Coconut source)
                day = _coconut_match_set_name_day  #498 (line in Coconut source)

                return day  #498 (line in Coconut source)

        if not _coconut_match_check_0:  #499 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #499 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("year" in _coconut_match_kwargs)):  #499 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("year")  #499 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_1, int):  #499 (line in Coconut source)
                    _coconut_match_set_name_year = _coconut_match_temp_1  #499 (line in Coconut source)
                    if not _coconut_match_kwargs:  #499 (line in Coconut source)
                        _coconut_match_check_0 = True  #499 (line in Coconut source)
            if _coconut_match_check_0:  #499 (line in Coconut source)
                year = _coconut_match_set_name_year  #499 (line in Coconut source)

                return _coconut_tail_call_of(fromOrdinalDate)(year, 1)  #499 (line in Coconut source)

        if not _coconut_match_check_0:  #500 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #500 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)):  #500 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #500 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_2  #500 (line in Coconut source)
                if not _coconut_match_kwargs:  #500 (line in Coconut source)
                    _coconut_match_check_0 = True  #500 (line in Coconut source)
            if _coconut_match_check_0:  #500 (line in Coconut source)
                p = _coconut_match_set_name_p  #500 (line in Coconut source)

                return _coconut_tail_call_of(method(p, "__periodFirstDay__"))()  #500 (line in Coconut source)



        if _coconut_match_check_0 is False:  #493 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def periodFirstDay', _coconut_match_args, _coconut_match_kwargs)  #493 (line in Coconut source)




if TYPE_CHECKING:  #503 (line in Coconut source)
    @_coconut_tco  #503 (line in Coconut source)
    def periodLastDay(p: T.Any) -> Day:  #503 (line in Coconut source)
        """
    periodLastDay :: DayPeriod p => p -> Day
    """  #503 (line in Coconut source)

        if _coconut.isinstance(p, Day):  #508 (line in Coconut source)
            day = p  #508 (line in Coconut source)
            return day  #508 (line in Coconut source)
        if _coconut.isinstance(p, int):  #509 (line in Coconut source)
            year = p  #509 (line in Coconut source)
            return fromOrdinalDate(year, 366)  #509 (line in Coconut source)
        return method(p, "__periodLastDay__")()  #510 (line in Coconut source)


else:  #503 (line in Coconut source)
    @_coconut_tco  #503 (line in Coconut source)
    @_coconut_match_params('0 p', {"p": 'T.Any', "return": 'Day'})  #503 (line in Coconut source)
    def periodLastDay(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #503 (line in Coconut source)
        """
    periodLastDay :: DayPeriod p => p -> Day
    """  #503 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #503 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #503 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #503 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #503 (line in Coconut source)
        if not _coconut_match_check_1:  #508 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #508 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("day" in _coconut_match_kwargs)):  #508 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("day")  #508 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_3, Day):  #508 (line in Coconut source)
                    _coconut_match_set_name_day = _coconut_match_temp_3  #508 (line in Coconut source)
                    if not _coconut_match_kwargs:  #508 (line in Coconut source)
                        _coconut_match_check_1 = True  #508 (line in Coconut source)
            if _coconut_match_check_1:  #508 (line in Coconut source)
                day = _coconut_match_set_name_day  #508 (line in Coconut source)

                return day  #508 (line in Coconut source)

        if not _coconut_match_check_1:  #509 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #509 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("year" in _coconut_match_kwargs)):  #509 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("year")  #509 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_4, int):  #509 (line in Coconut source)
                    _coconut_match_set_name_year = _coconut_match_temp_4  #509 (line in Coconut source)
                    if not _coconut_match_kwargs:  #509 (line in Coconut source)
                        _coconut_match_check_1 = True  #509 (line in Coconut source)
            if _coconut_match_check_1:  #509 (line in Coconut source)
                year = _coconut_match_set_name_year  #509 (line in Coconut source)

                return _coconut_tail_call_of(fromOrdinalDate)(year, 366)  #509 (line in Coconut source)

        if not _coconut_match_check_1:  #510 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #510 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)):  #510 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #510 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_5  #510 (line in Coconut source)
                if not _coconut_match_kwargs:  #510 (line in Coconut source)
                    _coconut_match_check_1 = True  #510 (line in Coconut source)
            if _coconut_match_check_1:  #510 (line in Coconut source)
                p = _coconut_match_set_name_p  #510 (line in Coconut source)

                return _coconut_tail_call_of(method(p, "__periodLastDay__"))()  #510 (line in Coconut source)



        if _coconut_match_check_1 is False:  #503 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def periodLastDay', _coconut_match_args, _coconut_match_kwargs)  #503 (line in Coconut source)




if TYPE_CHECKING:  #513 (line in Coconut source)
    @_coconut_tco  #513 (line in Coconut source)
    def dayPeriod(tp: T.Any, day: Day) -> T.Any:  #513 (line in Coconut source)
        """
    dayPeriod :: DayPeriod p => Day -> p
    -- the period of type tp (such as Month) that day is in
    """  #513 (line in Coconut source)

        _coconut_case_tp_0 = tp  #519 (line in Coconut source)
        if unalias(_coconut_case_tp_0) is not _coconut_case_tp_0:  #519 (line in Coconut source)
            return dayPeriod(unalias(_coconut_case_tp_0), day)  #519 (line in Coconut source)
        _coconut_case_item_0 = tp  #520 (line in Coconut source)
        if _coconut.bool():  #520 (line in Coconut source)
            return day  #520 (line in Coconut source)
        _coconut_case_item_1 = tp  #521 (line in Coconut source)
        if _coconut.bool():  #521 (line in Coconut source)
            return toOrdinalDate(day)[0]  #521 (line in Coconut source)
        _coconut_case_tp_1 = _coconut_sentinel  #522 (line in Coconut source)
        return method(_coconut_case_tp_1, "__dayPeriod__")(day)  #522 (line in Coconut source)


else:  #513 (line in Coconut source)
    @_coconut_tco  #513 (line in Coconut source)
    @_coconut_match_params('0 tp, day', {"tp": 'T.Any', "day": 'Day', "return": 'T.Any'})  #513 (line in Coconut source)
    def dayPeriod(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #513 (line in Coconut source)
        """
    dayPeriod :: DayPeriod p => Day -> p
    -- the period of type tp (such as Month) that day is in
    """  #513 (line in Coconut source)
        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #513 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #513 (line in Coconut source)
        while True:  #513 (line in Coconut source)

            _coconut_match_check_2 = False  # type: _coconut.bool  #513 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #513 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #513 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #513 (line in Coconut source)
            if not _coconut_match_check_2:  #519 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #519 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("day" in _coconut_match_kwargs)):  #519 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #519 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("day")  #519 (line in Coconut source)
                    _coconut_match_set_name_tp = _coconut_match_temp_6  #519 (line in Coconut source)
                    _coconut_match_set_name_day = _coconut_match_temp_7  #519 (line in Coconut source)
                    if not _coconut_match_kwargs:  #519 (line in Coconut source)
                        _coconut_match_check_2 = True  #519 (line in Coconut source)
                if _coconut_match_check_2:  #519 (line in Coconut source)
                    tp = _coconut_match_set_name_tp  #519 (line in Coconut source)
                    day = _coconut_match_set_name_day  #519 (line in Coconut source)
                    if unalias(tp) is not tp:  #519 (line in Coconut source)

                        try:  #519 (line in Coconut source)
                            _coconut_tre_check_0 = dayPeriod is _coconut_recursive_func_0  #519 (line in Coconut source)
                        except _coconut.NameError:  #519 (line in Coconut source)
                            _coconut_tre_check_0 = False  #519 (line in Coconut source)
                        if not TYPE_CHECKING and _coconut_tre_check_0:  #519 (line in Coconut source)
                            (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(unalias(tp), day)  #519 (line in Coconut source)
                            continue  #519 (line in Coconut source)
                        else:  #519 (line in Coconut source)
                            return _coconut_tail_call_of(dayPeriod)(unalias(tp), day)  #519 (line in Coconut source)

                    else:  #519 (line in Coconut source)
                        _coconut_match_check_2 = False  #519 (line in Coconut source)

            if not _coconut_match_check_2:  #520 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #520 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("day" in _coconut_match_kwargs)):  #520 (line in Coconut source)
                    if _coconut_match_args[0] == Day:  #520 (line in Coconut source)
                        _coconut_match_temp_8 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("day")  #520 (line in Coconut source)
                        _coconut_match_set_name_day = _coconut_match_temp_8  #520 (line in Coconut source)
                        if not _coconut_match_kwargs:  #520 (line in Coconut source)
                            _coconut_match_check_2 = True  #520 (line in Coconut source)
                if _coconut_match_check_2:  #520 (line in Coconut source)
                    day = _coconut_match_set_name_day  #520 (line in Coconut source)

                    return day  #520 (line in Coconut source)

            if not _coconut_match_check_2:  #521 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #521 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("day" in _coconut_match_kwargs)):  #521 (line in Coconut source)
                    if _coconut_match_args[0] == int:  #521 (line in Coconut source)
                        _coconut_match_temp_9 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("day")  #521 (line in Coconut source)
                        _coconut_match_set_name_day = _coconut_match_temp_9  #521 (line in Coconut source)
                        if not _coconut_match_kwargs:  #521 (line in Coconut source)
                            _coconut_match_check_2 = True  #521 (line in Coconut source)
                if _coconut_match_check_2:  #521 (line in Coconut source)
                    day = _coconut_match_set_name_day  #521 (line in Coconut source)

                    return toOrdinalDate(day)[0]  #521 (line in Coconut source)

            if not _coconut_match_check_2:  #522 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #522 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("day" in _coconut_match_kwargs)):  #522 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #522 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("day")  #522 (line in Coconut source)
                    _coconut_match_set_name_tp = _coconut_match_temp_10  #522 (line in Coconut source)
                    _coconut_match_set_name_day = _coconut_match_temp_11  #522 (line in Coconut source)
                    if not _coconut_match_kwargs:  #522 (line in Coconut source)
                        _coconut_match_check_2 = True  #522 (line in Coconut source)
                if _coconut_match_check_2:  #522 (line in Coconut source)
                    tp = _coconut_match_set_name_tp  #522 (line in Coconut source)
                    day = _coconut_match_set_name_day  #522 (line in Coconut source)

                    return _coconut_tail_call_of(method(tp, "__dayPeriod__"))(day)  #522 (line in Coconut source)



            if _coconut_match_check_2 is False:  #513 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def dayPeriod', _coconut_match_args, _coconut_match_kwargs)  #513 (line in Coconut source)
            return None  #513 (line in Coconut source)

    _coconut_recursive_func_0 = dayPeriod  #513 (line in Coconut source)



def periodAllDays(p: T.Any) -> T.List[Day]:  #525 (line in Coconut source)
    """
    periodAllDays :: DayPeriod p => p -> [Day]
    """  #528 (line in Coconut source)
    return [addDays(n, periodFirstDay(p)) for n in range(periodLength(p))]  #529 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(periodAllDays)  #525 (line in Coconut source)


def periodLength(p: T.Any) -> int:  #532 (line in Coconut source)
    """
    periodLength :: DayPeriod p => p -> Int
    -- how many days are in p
    """  #536 (line in Coconut source)
    return diffDays(periodLastDay(p), periodFirstDay(p)) + 1  #537 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(periodLength)  #532 (line in Coconut source)


def periodIn(p: T.Any, day: Day) -> bool:  #540 (line in Coconut source)
    """
    periodIn :: DayPeriod p => p -> Day -> Bool
    """  #543 (line in Coconut source)
    return periodFirstDay(p) <= day <= periodLastDay(p)  #544 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(periodIn)  #540 (line in Coconut source)


def periodFromDay(tp: T.Any, day: Day) -> (_coconut.typing.Tuple[T.Any, int]):  #547 (line in Coconut source)
    """
    periodFromDay :: DayPeriod p => Day -> (p, Int)
    -- the period of type tp that day is in, and the day's number in it, from 1
    """  #551 (line in Coconut source)
    _coconut_where_p_0 = dayPeriod(tp, day)  #553 (line in Coconut source)


    return (_coconut_where_p_0, diffDays(day, periodFirstDay(_coconut_where_p_0)) + 1)  #552 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(periodFromDay)  #547 (line in Coconut source)


@_coconut_tco  #556 (line in Coconut source)
def periodToDay(p: T.Any, n: int) -> Day:  #556 (line in Coconut source)
    """
    periodToDay :: DayPeriod p => p -> Int -> Day
    -- the inverse of periodFromDay
    """  #560 (line in Coconut source)
    return _coconut_tail_call_of(addDays)(n - 1, periodFirstDay(p))  #561 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(periodToDay)  #556 (line in Coconut source)


@_coconut_tco  #564 (line in Coconut source)
def periodToDayClip(p: T.Any, n: int) -> Day:  #564 (line in Coconut source)
    """
    periodToDayClip :: DayPeriod p => p -> Int -> Day
    """  #567 (line in Coconut source)
    return _coconut_tail_call_of(periodToDay)(p, _clip(1, periodLength(p), n))  #568 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(periodToDayClip)  #564 (line in Coconut source)


@_coconut_tco  #571 (line in Coconut source)
def periodToDayValid(p: T.Any, n: int) -> Maybe[Day]:  #571 (line in Coconut source)
    """
    periodToDayValid :: DayPeriod p => p -> Int -> Maybe Day
    """  #574 (line in Coconut source)
    if 1 <= n <= periodLength(p):  #575 (line in Coconut source)
        return _coconut_tail_call_of(Just)(periodToDay(p, n))  #575 (line in Coconut source)
    return nothing  #575 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(periodToDayValid)  #571 (line in Coconut source)


__all__ = [  #578 (line in Coconut source)
    "Day",  #579 (line in Coconut source)
    "ModifiedJulianDay",  #580 (line in Coconut source)
    "toModifiedJulianDay",  #581 (line in Coconut source)
    "isLeapYear",  #582 (line in Coconut source)
    "toOrdinalDate",  #583 (line in Coconut source)
    "fromOrdinalDate",  #584 (line in Coconut source)
    "fromOrdinalDateValid",  #585 (line in Coconut source)
    "gregorianMonthLength",  #586 (line in Coconut source)
    "fromGregorian",  #587 (line in Coconut source)
    "fromGregorianValid",  #588 (line in Coconut source)
    "toGregorian",  #589 (line in Coconut source)
    "showGregorian",  #590 (line in Coconut source)
    "addDays",  #591 (line in Coconut source)
    "diffDays",  #592 (line in Coconut source)
    "addGregorianMonthsClip",  #593 (line in Coconut source)
    "addGregorianMonthsRollOver",  #594 (line in Coconut source)
    "addGregorianYearsClip",  #595 (line in Coconut source)
    "addGregorianYearsRollOver",  #596 (line in Coconut source)
    "toWeekDate",  #597 (line in Coconut source)
    "fromWeekDate",  #598 (line in Coconut source)
    "sundayStartWeek",  #599 (line in Coconut source)
    "mondayStartWeek",  #600 (line in Coconut source)
    "DayOfWeek",  #601 (line in Coconut source)
    "Monday",  #602 (line in Coconut source)
    "Tuesday",  #603 (line in Coconut source)
    "Wednesday",  #604 (line in Coconut source)
    "Thursday",  #605 (line in Coconut source)
    "Friday",  #606 (line in Coconut source)
    "Saturday",  #607 (line in Coconut source)
    "Sunday",  #608 (line in Coconut source)
    "dayOfWeek",  #609 (line in Coconut source)
    "dayOfWeekDiff",  #610 (line in Coconut source)
    "firstDayOfWeekOnAfter",  #611 (line in Coconut source)
    "Year",  #612 (line in Coconut source)
    "MonthOfYear",  #613 (line in Coconut source)
    "DayOfMonth",  #614 (line in Coconut source)
    "DayOfYear",  #615 (line in Coconut source)
    "WeekOfYear",  #616 (line in Coconut source)
    "January",  #617 (line in Coconut source)
    "February",  #618 (line in Coconut source)
    "March",  #619 (line in Coconut source)
    "April",  #620 (line in Coconut source)
    "May",  #621 (line in Coconut source)
    "June",  #622 (line in Coconut source)
    "July",  #623 (line in Coconut source)
    "August",  #624 (line in Coconut source)
    "September",  #625 (line in Coconut source)
    "October",  #626 (line in Coconut source)
    "November",  #627 (line in Coconut source)
    "December",  #628 (line in Coconut source)
    "CommonEra",  #629 (line in Coconut source)
    "BeforeCommonEra",  #630 (line in Coconut source)
    "YearMonthDay",  #631 (line in Coconut source)
    "CalendarDiffDays",  #632 (line in Coconut source)
    "cdMonths",  #633 (line in Coconut source)
    "cdDays",  #634 (line in Coconut source)
    "calendarDay",  #635 (line in Coconut source)
    "calendarWeek",  #636 (line in Coconut source)
    "calendarMonth",  #637 (line in Coconut source)
    "calendarYear",  #638 (line in Coconut source)
    "scaleCalendarDiffDays",  #639 (line in Coconut source)
    "addGregorianDurationClip",  #640 (line in Coconut source)
    "addGregorianDurationRollOver",  #641 (line in Coconut source)
    "diffGregorianDurationClip",  #642 (line in Coconut source)
    "diffGregorianDurationRollOver",  #643 (line in Coconut source)
    "weekFirstDay",  #644 (line in Coconut source)
    "weekLastDay",  #645 (line in Coconut source)
    "weekAllDays",  #646 (line in Coconut source)
    "DayPeriod",  #647 (line in Coconut source)
    "periodFirstDay",  #648 (line in Coconut source)
    "periodLastDay",  #649 (line in Coconut source)
    "dayPeriod",  #650 (line in Coconut source)
    "periodAllDays",  #651 (line in Coconut source)
    "periodLength",  #652 (line in Coconut source)
    "periodIn",  #653 (line in Coconut source)
    "periodFromDay",  #654 (line in Coconut source)
    "periodToDay",  #655 (line in Coconut source)
    "periodToDayClip",  #656 (line in Coconut source)
    "periodToDayValid"]  #657 (line in Coconut source)
