#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xf396f223

# Compiled with Coconut version 3.4.0-post_dev39
# This file was compiled from ../../../../prelude-source/Data/Time/Format/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Time.Format: formatting and parsing times with strftime-style
format strings (the time package; see also Data.Time.Format.ISO8601).

    formatTime(defaultTimeLocale, "%A, %B %-d %Y at %H:%M", t)
    parseTimeM(Day, True, defaultTimeLocale, "%Y-%m-%d", "2024-01-05") `asTypeOf` nothing
        == Just(fromGregorian(2024, 1, 5))

Since the result type of a parse can't be inferred in Python, parseTimeM
and parseTimeOrError take it first (Day, TimeOfDay, LocalTime, TimeZone,
ZonedTime, or UTCTime), as Data.Aeson's decode does. parseTimeM gives
pure(value) or fail(message), which bind or asTypeOf resolve to any
MonadFail (Maybe, Either, IO, ...).

Specifiers: %% %t %n; %z %Ez %Z; %c %R %T %X %r %P %p %H %k %I %l %M %S
%q %Q %s; %D %F %x %Y %y %C %B %b %h %m %d %e %j %G %g %f %V %u %a %A %U
%w %W. After the %, - drops padding, _ pads with spaces, 0 with zeros, ^
uppercases, # lowercases, and a number sets the width.

Lengths of time have other specifiers, for how much of each unit there is
in all or left over from the next one: %y years, %b months and %B of the
year, %w weeks, %d days and %D of the week, %h hours and %H of the day, %m
minutes and %M of the hour, %s seconds and %S of the minute, and %Es and
%ES for those with decimals.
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



import datetime as _datetime  #27 (line in Coconut source)
if TYPE_CHECKING:  #28 (line in Coconut source)
    import typing as T  #28 (line in Coconut source)
else:  #28 (line in Coconut source)
    try:  #28 (line in Coconut source)
        T = _coconut.typing  #28 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #28 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #28 (line in Coconut source)
import re as _re  #29 (line in Coconut source)
from fractions import Fraction as _Fraction  #30 (line in Coconut source)

from prelude.base.types import Maybe  #32 (line in Coconut source)
from prelude.base.types import Just  #32 (line in Coconut source)
from prelude.base.types import nothing  #32 (line in Coconut source)
from prelude.base.types import maybe  #32 (line in Coconut source)
from prelude.base.classes import pure  #33 (line in Coconut source)
from prelude.base.classes import bind  #33 (line in Coconut source)
from prelude.base.classes import fail  #33 (line in Coconut source)
from prelude.base.foldable import traverse  #34 (line in Coconut source)
from prelude.util import unalias  #35 (line in Coconut source)
from prelude.Data.Time.Calendar import Day  #36 (line in Coconut source)
from prelude.Data.Time.Calendar import toGregorian  #36 (line in Coconut source)
from prelude.Data.Time.Calendar import toOrdinalDate  #36 (line in Coconut source)
from prelude.Data.Time.Calendar import CalendarDiffDays  #36 (line in Coconut source)
from prelude.Data.Time.Calendar import fromGregorian  #36 (line in Coconut source)
from prelude.Data.Time.Calendar import fromGregorianValid  #36 (line in Coconut source)
from prelude.Data.Time.Calendar import fromOrdinalDateValid  #36 (line in Coconut source)
from prelude.Data.Time.Calendar import fromWeekDate  #36 (line in Coconut source)
from prelude.Data.Time.Calendar import toWeekDate  #36 (line in Coconut source)
from prelude.Data.Time.Calendar import sundayStartWeek  #36 (line in Coconut source)
from prelude.Data.Time.Calendar import mondayStartWeek  #36 (line in Coconut source)
from prelude.Data.Time.Clock import UTCTime  #49 (line in Coconut source)
from prelude.Data.Time.Clock import _PICO  #49 (line in Coconut source)
from prelude.Data.Time.Clock import _to_pico  #49 (line in Coconut source)
from prelude.Data.Time.Clock import posixSecondsToUTCTime  #49 (line in Coconut source)
from prelude.Data.Time.Clock import utcTimeToPOSIXSeconds  #49 (line in Coconut source)
from prelude.Data.Time.Clock import NominalDiffTime  #49 (line in Coconut source)
from prelude.Data.Time.Clock import DiffTime  #49 (line in Coconut source)
from prelude.Data.Time.LocalTime import TimeOfDay  #58 (line in Coconut source)
from prelude.Data.Time.LocalTime import LocalTime  #58 (line in Coconut source)
from prelude.Data.Time.LocalTime import TimeZone  #58 (line in Coconut source)
from prelude.Data.Time.LocalTime import ZonedTime  #58 (line in Coconut source)
from prelude.Data.Time.LocalTime import CalendarDiffTime  #58 (line in Coconut source)
from prelude.Data.Time.LocalTime import utc  #58 (line in Coconut source)
from prelude.Data.Time.LocalTime import localTimeToUTC  #58 (line in Coconut source)
from prelude.Data.Time.LocalTime import utcToZonedTime  #58 (line in Coconut source)
from prelude.Data.Time.LocalTime import timeZoneOffsetString_  #58 (line in Coconut source)
from prelude.Data.Time.LocalTime import minutesToTimeZone  #58 (line in Coconut source)
from prelude.Data.Time.Calendar.Month import Month  #70 (line in Coconut source)
from prelude.Data.Time.Calendar.Month import toYearMonth  #70 (line in Coconut source)
from prelude.base.num import quotRem  #71 (line in Coconut source)
from prelude.base.num import quot  #71 (line in Coconut source)
from prelude.Text.ParserCombinators.ReadP import ReadP  #72 (line in Coconut source)
from prelude.Text.ParserCombinators.ReadP import readS_to_P  #72 (line in Coconut source)


class TimeLocale(_coconut.typing.NamedTuple("TimeLocale", [("wDays", 'T.List[(_coconut.typing.Tuple[str, str])]'), ("months", 'T.List[(_coconut.typing.Tuple[str, str])]'), ("amPm", '(_coconut.typing.Tuple[str, str])'), ("dateTimeFmt", 'str'), ("dateFmt", 'str'), ("timeFmt", 'str'), ("time12Fmt", 'str'), ("knownTimeZones", 'T.List[TimeZone]')])):  #75 (line in Coconut source)
    """
    data TimeLocale = TimeLocale {wDays :: [(String, String)], months :: [(String, String)], amPm :: (String, String),
                                  dateTimeFmt, dateFmt, timeFmt, time12Fmt :: String, knownTimeZones :: [TimeZone]}
    -- the names (full and abbreviated) of the days from Sunday and of the
    --  months, and the formats that %c, %x, %X, and %r stand for
    """  #90 (line in Coconut source)
    __slots__ = ()  #75 (line in Coconut source)
    _coconut_is_data = True  #75 (line in Coconut source)
    __match_args__ = ('wDays', 'months', 'amPm', 'dateTimeFmt', 'dateFmt', 'timeFmt', 'time12Fmt', 'knownTimeZones')  #75 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #75 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #75 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #75 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #75 (line in Coconut source)
    def __eq__(self, other):  #75 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #75 (line in Coconut source)
    def __hash__(self):  #75 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #75 (line in Coconut source)
    if not TYPE_CHECKING:  #75 (line in Coconut source)
        wDays: T.List[(_coconut.typing.Tuple[str, str])]  #75 (line in Coconut source)
        months: T.List[(_coconut.typing.Tuple[str, str])]  #75 (line in Coconut source)
        amPm: (_coconut.typing.Tuple[str, str])  #75 (line in Coconut source)
        dateTimeFmt: str  #75 (line in Coconut source)
        dateFmt: str  #75 (line in Coconut source)
        timeFmt: str  #75 (line in Coconut source)
        time12Fmt: str  #75 (line in Coconut source)
        knownTimeZones: T.List[TimeZone]  #75 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #75 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #75 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #75 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #75 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #75 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (wDays, months, amPm, dateTimeFmt, dateFmt, timeFmt, time12Fmt, knownTimeZones,) = _coconut.data_field_getters(8)  #75 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #75 (line in Coconut source)
    __record_syntax__ = True  #91 (line in Coconut source)


#: defaultTimeLocale :: TimeLocale
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('wDays', 'months', 'amPm', 'dateTimeFmt', 'dateFmt', 'timeFmt', 'time12Fmt', 'knownTimeZones'))  #91 (line in Coconut source)

defaultTimeLocale: TimeLocale = TimeLocale([  #95 (line in Coconut source)
        (d, d[:3])  #97 (line in Coconut source)
        for d in (  #98 (line in Coconut source)
            "Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday")], [  #99 (line in Coconut source)
        (m, m[:3])  #103 (line in Coconut source)
        for m in (  #104 (line in Coconut source)
            "January",  #105 (line in Coconut source)
            "February",  #106 (line in Coconut source)
            "March",  #107 (line in Coconut source)
            "April",  #108 (line in Coconut source)
            "May",  #109 (line in Coconut source)
            "June",  #110 (line in Coconut source)
            "July",  #111 (line in Coconut source)
            "August",  #112 (line in Coconut source)
            "September",  #113 (line in Coconut source)
            "October",  #114 (line in Coconut source)
            "November",  #115 (line in Coconut source)
            "December")],  #116 (line in Coconut source)
    ("AM", "PM"),  #119 (line in Coconut source)
    "%a %b %e %H:%M:%S %Z %Y",  #120 (line in Coconut source)
    "%m/%d/%y",  #121 (line in Coconut source)
    "%H:%M:%S",  #122 (line in Coconut source)
    "%I:%M:%S %p",  #123 (line in Coconut source)
    [TimeZone(-5 * 60, False, "EST"), TimeZone(-4 * 60, True, "EDT"), TimeZone(-6 * 60, False, "CST"), TimeZone(-5 * 60, True, "CDT"),  #124 (line in Coconut source)
     TimeZone(-7 * 60, False, "MST"),  #125 (line in Coconut source)
     TimeZone(-6 * 60, True, "MDT"),  #126 (line in Coconut source)
     TimeZone(-8 * 60, False, "PST"),  #127 (line in Coconut source)
     TimeZone(-7 * 60, True, "PDT"),  #128 (line in Coconut source)
     TimeZone(0, False, "UT"), TimeZone(0, False, "GMT")])  #129 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #95 (line in Coconut source)


# Formatting:


class _Parts(_coconut.typing.NamedTuple("_Parts", [("day_", '_coconut.typing.Optional[Day]'), ("tod_", '_coconut.typing.Optional[TimeOfDay]'), ("zone_", '_coconut.typing.Optional[TimeZone]'), ("posix_", '_coconut.typing.Optional[NominalDiffTime]')])):  #136 (line in Coconut source)
    """The parts of a time that the specifiers can show (a specifier for a part that's missing raises TypeError)."""  #137 (line in Coconut source)
    __slots__ = ()  #136 (line in Coconut source)
    _coconut_is_data = True  #136 (line in Coconut source)
    __match_args__ = ('day_', 'tod_', 'zone_', 'posix_')  #136 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #136 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #136 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #136 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #136 (line in Coconut source)
    def __eq__(self, other):  #136 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #136 (line in Coconut source)
    def __hash__(self):  #136 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #136 (line in Coconut source)
    if not TYPE_CHECKING:  #136 (line in Coconut source)
        day_: _coconut.typing.Optional[Day]  #136 (line in Coconut source)
        tod_: _coconut.typing.Optional[TimeOfDay]  #136 (line in Coconut source)
        zone_: _coconut.typing.Optional[TimeZone]  #136 (line in Coconut source)
        posix_: _coconut.typing.Optional[NominalDiffTime]  #136 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #136 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #136 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #136 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #136 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #136 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (day_, tod_, zone_, posix_,) = _coconut.data_field_getters(4)  #136 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #136 (line in Coconut source)

    @property  #138 (line in Coconut source)
    @_coconut_tco  #139 (line in Coconut source)
    def day(self) -> Day:  #139 (line in Coconut source)
        if self.day_ is not None:  #139 (line in Coconut source)
            return self.day_  #139 (line in Coconut source)
        return _coconut_tail_call_of(_missing)("day")  #139 (line in Coconut source)


    @property  #141 (line in Coconut source)
    @_coconut_tco  #142 (line in Coconut source)
    def tod(self) -> TimeOfDay:  #142 (line in Coconut source)
        if self.tod_ is not None:  #143 (line in Coconut source)
            return self.tod_  #143 (line in Coconut source)
        return _coconut_tail_call_of(_missing)("time of day")  #143 (line in Coconut source)


    @property  #146 (line in Coconut source)
    @_coconut_tco  #147 (line in Coconut source)
    def zone(self) -> TimeZone:  #147 (line in Coconut source)
        if self.zone_ is not None:  #148 (line in Coconut source)
            return self.zone_  #148 (line in Coconut source)
        return _coconut_tail_call_of(_missing)("time zone")  #148 (line in Coconut source)


    @property  #151 (line in Coconut source)
    @_coconut_tco  #152 (line in Coconut source)
    def posix(self) -> NominalDiffTime:  #152 (line in Coconut source)
        if self.posix_ is not None:  #153 (line in Coconut source)
            return self.posix_  #153 (line in Coconut source)
        return _coconut_tail_call_of(_missing)("POSIX time")  #153 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('day_', 'tod_', 'zone_', 'posix_'))  #152 (line in Coconut source)

def _missing(part: str) -> T.NoReturn:  #157 (line in Coconut source)
    raise TypeError(  #158 (line in Coconut source)
        f"formatTime: the format needs a {part}, which the value doesn't have")  #159 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_missing)  #157 (line in Coconut source)


@_coconut_tco  #163 (line in Coconut source)
def _tod_of(t: _coconut.typing.Union[_datetime.time, _datetime.datetime]) -> TimeOfDay:  #163 (line in Coconut source)
    return _coconut_tail_call_of(TimeOfDay)(t.hour, t.minute, t.second + _Fraction(t.microsecond, 10**6))  #164 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_tod_of)  #163 (line in Coconut source)


@_coconut_tco  #167 (line in Coconut source)
def _local(t: _datetime.datetime) -> LocalTime:  #167 (line in Coconut source)
    return _coconut_tail_call_of(LocalTime)(  #167 (line in Coconut source)
        fromGregorian(t.year, t.month, t.day), _tod_of(t))  #168 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_local)  #167 (line in Coconut source)


if TYPE_CHECKING:  #172 (line in Coconut source)
    @_coconut_tco  #172 (line in Coconut source)
    def _parts(t: T.Any) -> T.Any:  #172 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, CalendarDiffDays, 'CalendarDiffDays', 2)  # type: _coconut_matched_fields  #176 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, CalendarDiffTime, 'CalendarDiffTime', 2)  # type: _coconut_matched_fields  #177 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Month, _coconut.typing.cast(Month, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #174 (line in Coconut source)
        if _coconut.is_instance(t, _coconut_case_instance_0):  #174 (line in Coconut source)
            _coconut_case_t_0 = t  #174 (line in Coconut source)
            return _coconut_case_t_0  #174 (line in Coconut source)
        _coconut_case_item_0 = t  #175 (line in Coconut source)
        if _coconut.bool():  #175 (line in Coconut source)
            _coconut_case_t_1 = _coconut_sentinel  #175 (line in Coconut source)
            return _Duration(0, _coconut_case_t_1.picoseconds)  #175 (line in Coconut source)
        if _coconut.isinstance(t, CalendarDiffDays):  #176 (line in Coconut source)
            _coconut_case_months_0 = _coconut.fields_of(CalendarDiffDays)(t)[0]  #176 (line in Coconut source)
            days = _coconut.fields_of(CalendarDiffDays)(t)[1]  #176 (line in Coconut source)
            return _Duration(_coconut_case_months_0, days * 86400 * _PICO)  #176 (line in Coconut source)
        if _coconut.isinstance(t, CalendarDiffTime):  #177 (line in Coconut source)
            _coconut_case_months_1 = _coconut.fields_of(CalendarDiffTime)(t)[0]  #177 (line in Coconut source)
            _coconut_case_t_2 = _coconut.fields_of(CalendarDiffTime)(t)[1]  #177 (line in Coconut source)
            return _Duration(_coconut_case_months_1, _coconut_case_t_2.picoseconds)  #177 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(Day, _coconut.typing.cast(Day, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #178 (line in Coconut source)
        if _coconut.is_instance(t, _coconut_case_instance_1):  #178 (line in Coconut source)
            _coconut_case_t_3 = _coconut_sentinel  #178 (line in Coconut source)
            return _Parts(_coconut_case_t_3, None, None, None)  #178 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(TimeOfDay, _coconut.typing.cast(TimeOfDay, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #179 (line in Coconut source)
        if _coconut.is_instance(t, _coconut_case_instance_2):  #179 (line in Coconut source)
            _coconut_case_t_4 = _coconut_sentinel  #179 (line in Coconut source)
            return _Parts(None, _coconut_case_t_4, None, None)  #179 (line in Coconut source)
        _coconut_case_instance_3 = _coconut.instance_of(LocalTime, _coconut.typing.cast(LocalTime, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #180 (line in Coconut source)
        if _coconut.is_instance(t, _coconut_case_instance_3):  #180 (line in Coconut source)
            _coconut_case_t_5 = _coconut_sentinel  #180 (line in Coconut source)
            return _Parts(_coconut_case_t_5.localDay, _coconut_case_t_5.localTimeOfDay, None, None)  #180 (line in Coconut source)
        _coconut_case_instance_4 = _coconut.instance_of(TimeZone, _coconut.typing.cast(TimeZone, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #181 (line in Coconut source)
        if _coconut.is_instance(t, _coconut_case_instance_4):  #181 (line in Coconut source)
            _coconut_case_t_6 = _coconut_sentinel  #181 (line in Coconut source)
            return _Parts(None, None, _coconut_case_t_6, None)  #181 (line in Coconut source)
        _coconut_case_instance_5 = _coconut.instance_of(ZonedTime, _coconut.typing.cast(ZonedTime, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #182 (line in Coconut source)
        if _coconut.is_instance(t, _coconut_case_instance_5):  #182 (line in Coconut source)
            _coconut_case_t_7 = _coconut_sentinel  #182 (line in Coconut source)
            return _Parts(  #182 (line in Coconut source)
                _coconut_case_t_7.zonedTimeToLocalTime.localDay,  #183 (line in Coconut source)
                _coconut_case_t_7.zonedTimeToLocalTime.localTimeOfDay,  #184 (line in Coconut source)
                _coconut_case_t_7.zonedTimeZone,  #185 (line in Coconut source)
                utcTimeToPOSIXSeconds(localTimeToUTC(_coconut_case_t_7.zonedTimeZone, _coconut_case_t_7.zonedTimeToLocalTime)))  #186 (line in Coconut source)
        _coconut_case_instance_6 = _coconut.instance_of(UTCTime, _coconut.typing.cast(UTCTime, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #188 (line in Coconut source)
        if _coconut.is_instance(t, _coconut_case_instance_6):  #188 (line in Coconut source)
            _coconut_case_t_8 = _coconut_sentinel  #188 (line in Coconut source)
            return _parts(utcToZonedTime(utc, _coconut_case_t_8))  #188 (line in Coconut source)
# (Python's own times, which System.Directory's functions give)
        _coconut_case_item_1 = t  #190 (line in Coconut source)
        _coconut_case_instance_7 = _coconut.instance_of(_datetime.datetime, _coconut.typing.cast(_datetime.datetime, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #190 (line in Coconut source)
        if _coconut.bool():  #190 (line in Coconut source)
            _coconut_case_t_9 = _coconut_sentinel  #190 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_1, _coconut_case_instance_7)  #190 (line in Coconut source)
            if _coconut_case_t_9.tzinfo is None:  #190 (line in Coconut source)
                return _parts(_local(_coconut_case_t_9))  #190 (line in Coconut source)
        _coconut_case_instance_8 = _coconut.instance_of(_datetime.datetime, _coconut.typing.cast(_datetime.datetime, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #191 (line in Coconut source)
        if _coconut.is_instance(t, _coconut_case_instance_8):  #191 (line in Coconut source)
            _coconut_case_t_10 = _coconut_sentinel  #191 (line in Coconut source)
            _coconut_where_minutes_0 = round((_coconut_case_t_10.utcoffset() or _datetime.timedelta()).total_seconds() / 60)  #192 (line in Coconut source)
            return _parts(ZonedTime(_local(_coconut_case_t_10), TimeZone(_coconut_where_minutes_0, False, _coconut_case_t_10.tzname() or "")))  #191 (line in Coconut source)

        _coconut_case_instance_9 = _coconut.instance_of(_datetime.date, _coconut.typing.cast(_datetime.date, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #193 (line in Coconut source)
        if _coconut.is_instance(t, _coconut_case_instance_9):  #193 (line in Coconut source)
            _coconut_case_t_11 = _coconut_sentinel  #193 (line in Coconut source)
            return _parts(fromGregorian(_coconut_case_t_11.year, _coconut_case_t_11.month, _coconut_case_t_11.day))  #193 (line in Coconut source)
        _coconut_case_instance_10 = _coconut.instance_of(_datetime.time, _coconut.typing.cast(_datetime.time, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #194 (line in Coconut source)
        if _coconut.is_instance(t, _coconut_case_instance_10):  #194 (line in Coconut source)
            _coconut_case_t_12 = _coconut_sentinel  #194 (line in Coconut source)
            return _parts(_tod_of(_coconut_case_t_12))  #194 (line in Coconut source)
        _coconut_case_t_13 = _coconut_sentinel  #195 (line in Coconut source)
        raise TypeError(f"formatTime: can't format a {type(_coconut_case_t_13).__name__}")  #196 (line in Coconut source)


else:  #172 (line in Coconut source)
    @_coconut_tco  #172 (line in Coconut source)
    @_coconut_match_params('0 t', {"t": 'T.Any', "return": 'T.Any'})  #173 (line in Coconut source)
    def _parts(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #172 (line in Coconut source)

        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #172 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #172 (line in Coconut source)
        while True:  #172 (line in Coconut source)
            _coconut_match_check_0 = False  # type: _coconut.bool  #172 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #172 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #172 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #172 (line in Coconut source)
            if not _coconut_match_check_0:  #174 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #174 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("t" in _coconut_match_kwargs)):  #174 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("t")  #174 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_0, Month):  #174 (line in Coconut source)
                        _coconut_match_set_name_t = _coconut_match_temp_0  #174 (line in Coconut source)
                        if not _coconut_match_kwargs:  #174 (line in Coconut source)
                            _coconut_match_check_0 = True  #174 (line in Coconut source)
                if _coconut_match_check_0:  #174 (line in Coconut source)
                    t = _coconut_match_set_name_t  #174 (line in Coconut source)

                    return t  #174 (line in Coconut source)

            if not _coconut_match_check_0:  #175 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #175 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("t" in _coconut_match_kwargs)):  #175 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("t")  #175 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_1, (DiffTime, NominalDiffTime)):  #175 (line in Coconut source)
                        _coconut_match_set_name_t = _coconut_match_temp_1  #175 (line in Coconut source)
                        if not _coconut_match_kwargs:  #175 (line in Coconut source)
                            _coconut_match_check_0 = True  #175 (line in Coconut source)
                if _coconut_match_check_0:  #175 (line in Coconut source)
                    t = _coconut_match_set_name_t  #175 (line in Coconut source)

                    return _Duration(0, t.picoseconds)  #175 (line in Coconut source)

            if not _coconut_match_check_0:  #176 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #176 (line in Coconut source)
                if _coconut_match_args_len == 1:  #176 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0]  #176 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_2, CalendarDiffDays):  #176 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, CalendarDiffDays, 'CalendarDiffDays', 2)  # type: _coconut_matched_fields  #176 (line in Coconut source)
                        if _coconut_match_temp_3 is not None:  #176 (line in Coconut source)
                            _coconut_match_set_name_months = _coconut_match_temp_3[0]  #176 (line in Coconut source)
                            _coconut_match_set_name_days = _coconut_match_temp_3[1]  #176 (line in Coconut source)
                            if not _coconut_match_kwargs:  #176 (line in Coconut source)
                                _coconut_match_check_0 = True  #176 (line in Coconut source)
                if _coconut_match_check_0:  #176 (line in Coconut source)
                    months = _coconut_match_set_name_months  #176 (line in Coconut source)
                    days = _coconut_match_set_name_days  #176 (line in Coconut source)

                    return _Duration(months, days * 86400 * _PICO)  #176 (line in Coconut source)

            if not _coconut_match_check_0:  #177 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #177 (line in Coconut source)
                if _coconut_match_args_len == 1:  #177 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[0]  #177 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_4, CalendarDiffTime):  #177 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, CalendarDiffTime, 'CalendarDiffTime', 2)  # type: _coconut_matched_fields  #177 (line in Coconut source)
                        if _coconut_match_temp_5 is not None:  #177 (line in Coconut source)
                            _coconut_match_set_name_months = _coconut_match_temp_5[0]  #177 (line in Coconut source)
                            _coconut_match_set_name_t = _coconut_match_temp_5[1]  #177 (line in Coconut source)
                            if not _coconut_match_kwargs:  #177 (line in Coconut source)
                                _coconut_match_check_0 = True  #177 (line in Coconut source)
                if _coconut_match_check_0:  #177 (line in Coconut source)
                    months = _coconut_match_set_name_months  #177 (line in Coconut source)
                    t = _coconut_match_set_name_t  #177 (line in Coconut source)

                    return _Duration(months, t.picoseconds)  #177 (line in Coconut source)

            if not _coconut_match_check_0:  #178 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #178 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("t" in _coconut_match_kwargs)):  #178 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("t")  #178 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_6, Day):  #178 (line in Coconut source)
                        _coconut_match_set_name_t = _coconut_match_temp_6  #178 (line in Coconut source)
                        if not _coconut_match_kwargs:  #178 (line in Coconut source)
                            _coconut_match_check_0 = True  #178 (line in Coconut source)
                if _coconut_match_check_0:  #178 (line in Coconut source)
                    t = _coconut_match_set_name_t  #178 (line in Coconut source)

                    return _Parts(t, None, None, None)  #178 (line in Coconut source)

            if not _coconut_match_check_0:  #179 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #179 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("t" in _coconut_match_kwargs)):  #179 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("t")  #179 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_7, TimeOfDay):  #179 (line in Coconut source)
                        _coconut_match_set_name_t = _coconut_match_temp_7  #179 (line in Coconut source)
                        if not _coconut_match_kwargs:  #179 (line in Coconut source)
                            _coconut_match_check_0 = True  #179 (line in Coconut source)
                if _coconut_match_check_0:  #179 (line in Coconut source)
                    t = _coconut_match_set_name_t  #179 (line in Coconut source)

                    return _Parts(None, t, None, None)  #179 (line in Coconut source)

            if not _coconut_match_check_0:  #180 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #180 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("t" in _coconut_match_kwargs)):  #180 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("t")  #180 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_8, LocalTime):  #180 (line in Coconut source)
                        _coconut_match_set_name_t = _coconut_match_temp_8  #180 (line in Coconut source)
                        if not _coconut_match_kwargs:  #180 (line in Coconut source)
                            _coconut_match_check_0 = True  #180 (line in Coconut source)
                if _coconut_match_check_0:  #180 (line in Coconut source)
                    t = _coconut_match_set_name_t  #180 (line in Coconut source)

                    return _Parts(t.localDay, t.localTimeOfDay, None, None)  #180 (line in Coconut source)

            if not _coconut_match_check_0:  #181 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #181 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("t" in _coconut_match_kwargs)):  #181 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("t")  #181 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_9, TimeZone):  #181 (line in Coconut source)
                        _coconut_match_set_name_t = _coconut_match_temp_9  #181 (line in Coconut source)
                        if not _coconut_match_kwargs:  #181 (line in Coconut source)
                            _coconut_match_check_0 = True  #181 (line in Coconut source)
                if _coconut_match_check_0:  #181 (line in Coconut source)
                    t = _coconut_match_set_name_t  #181 (line in Coconut source)

                    return _Parts(None, None, t, None)  #181 (line in Coconut source)

            if not _coconut_match_check_0:  #182 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #182 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("t" in _coconut_match_kwargs)):  #182 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("t")  #182 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_10, ZonedTime):  #182 (line in Coconut source)
                        _coconut_match_set_name_t = _coconut_match_temp_10  #182 (line in Coconut source)
                        if not _coconut_match_kwargs:  #182 (line in Coconut source)
                            _coconut_match_check_0 = True  #182 (line in Coconut source)
                if _coconut_match_check_0:  #182 (line in Coconut source)
                    t = _coconut_match_set_name_t  #182 (line in Coconut source)

                    return _Parts(  #182 (line in Coconut source)
                        t.zonedTimeToLocalTime.localDay,  #183 (line in Coconut source)
                        t.zonedTimeToLocalTime.localTimeOfDay,  #184 (line in Coconut source)
                        t.zonedTimeZone,  #185 (line in Coconut source)
                        utcTimeToPOSIXSeconds(localTimeToUTC(t.zonedTimeZone, t.zonedTimeToLocalTime)))  #186 (line in Coconut source)

            if not _coconut_match_check_0:  #188 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #188 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("t" in _coconut_match_kwargs)):  #188 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("t")  #188 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_11, UTCTime):  #188 (line in Coconut source)
                        _coconut_match_set_name_t = _coconut_match_temp_11  #188 (line in Coconut source)
                        if not _coconut_match_kwargs:  #188 (line in Coconut source)
                            _coconut_match_check_0 = True  #188 (line in Coconut source)
                if _coconut_match_check_0:  #188 (line in Coconut source)
                    t = _coconut_match_set_name_t  #188 (line in Coconut source)

                    try:  #188 (line in Coconut source)
                        _coconut_tre_check_0 = _parts is _coconut_recursive_func_0  #188 (line in Coconut source)
                    except _coconut.NameError:  #188 (line in Coconut source)
                        _coconut_tre_check_0 = False  #188 (line in Coconut source)
                    if _coconut_tre_check_0:  #188 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(utcToZonedTime(utc, t))  #188 (line in Coconut source)
                        continue  #188 (line in Coconut source)
                    else:  #188 (line in Coconut source)
                        return _coconut_tail_call_of(_parts)(utcToZonedTime(utc, t))  #188 (line in Coconut source)



            if not _coconut_match_check_0:  #190 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #190 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("t" in _coconut_match_kwargs)):  #190 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("t")  #190 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_12, _datetime.datetime):  #190 (line in Coconut source)
                        _coconut_match_set_name_t = _coconut_match_temp_12  #190 (line in Coconut source)
                        if not _coconut_match_kwargs:  #190 (line in Coconut source)
                            _coconut_match_check_0 = True  #190 (line in Coconut source)
                if _coconut_match_check_0:  #190 (line in Coconut source)
                    t = _coconut_match_set_name_t  #190 (line in Coconut source)
                    if t.tzinfo is None:  #190 (line in Coconut source)

                        try:  #190 (line in Coconut source)
                            _coconut_tre_check_0 = _parts is _coconut_recursive_func_0  #190 (line in Coconut source)
                        except _coconut.NameError:  #190 (line in Coconut source)
                            _coconut_tre_check_0 = False  #190 (line in Coconut source)
                        if _coconut_tre_check_0:  #190 (line in Coconut source)
                            (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(_local(t))  #190 (line in Coconut source)
                            continue  #190 (line in Coconut source)
                        else:  #190 (line in Coconut source)
                            return _coconut_tail_call_of(_parts)(_local(t))  #190 (line in Coconut source)

                    else:  #190 (line in Coconut source)
                        _coconut_match_check_0 = False  #190 (line in Coconut source)

            if not _coconut_match_check_0:  #191 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #191 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("t" in _coconut_match_kwargs)):  #191 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("t")  #191 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_13, _datetime.datetime):  #191 (line in Coconut source)
                        _coconut_match_set_name_t = _coconut_match_temp_13  #191 (line in Coconut source)
                        if not _coconut_match_kwargs:  #191 (line in Coconut source)
                            _coconut_match_check_0 = True  #191 (line in Coconut source)
                if _coconut_match_check_0:  #191 (line in Coconut source)
                    t = _coconut_match_set_name_t  #191 (line in Coconut source)

                    _coconut_where_minutes_0 = round((t.utcoffset() or _datetime.timedelta()).total_seconds() / 60)  #192 (line in Coconut source)
                    try:  #191 (line in Coconut source)
                        _coconut_tre_check_0 = _parts is _coconut_recursive_func_0  #191 (line in Coconut source)
                    except _coconut.NameError:  #191 (line in Coconut source)
                        _coconut_tre_check_0 = False  #191 (line in Coconut source)
                    if _coconut_tre_check_0:  #191 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(ZonedTime(_local(t), TimeZone(_coconut_where_minutes_0, False, t.tzname() or "")))  #191 (line in Coconut source)
                        continue  #191 (line in Coconut source)
                    else:  #191 (line in Coconut source)
                        return _coconut_tail_call_of(_parts)(ZonedTime(_local(t), TimeZone(_coconut_where_minutes_0, False, t.tzname() or "")))  #191 (line in Coconut source)



            if not _coconut_match_check_0:  #193 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #193 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("t" in _coconut_match_kwargs)):  #193 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("t")  #193 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_14, _datetime.date):  #193 (line in Coconut source)
                        _coconut_match_set_name_t = _coconut_match_temp_14  #193 (line in Coconut source)
                        if not _coconut_match_kwargs:  #193 (line in Coconut source)
                            _coconut_match_check_0 = True  #193 (line in Coconut source)
                if _coconut_match_check_0:  #193 (line in Coconut source)
                    t = _coconut_match_set_name_t  #193 (line in Coconut source)

                    try:  #193 (line in Coconut source)
                        _coconut_tre_check_0 = _parts is _coconut_recursive_func_0  #193 (line in Coconut source)
                    except _coconut.NameError:  #193 (line in Coconut source)
                        _coconut_tre_check_0 = False  #193 (line in Coconut source)
                    if _coconut_tre_check_0:  #193 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(fromGregorian(t.year, t.month, t.day))  #193 (line in Coconut source)
                        continue  #193 (line in Coconut source)
                    else:  #193 (line in Coconut source)
                        return _coconut_tail_call_of(_parts)(fromGregorian(t.year, t.month, t.day))  #193 (line in Coconut source)


            if not _coconut_match_check_0:  #194 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #194 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("t" in _coconut_match_kwargs)):  #194 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("t")  #194 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_15, _datetime.time):  #194 (line in Coconut source)
                        _coconut_match_set_name_t = _coconut_match_temp_15  #194 (line in Coconut source)
                        if not _coconut_match_kwargs:  #194 (line in Coconut source)
                            _coconut_match_check_0 = True  #194 (line in Coconut source)
                if _coconut_match_check_0:  #194 (line in Coconut source)
                    t = _coconut_match_set_name_t  #194 (line in Coconut source)

                    try:  #194 (line in Coconut source)
                        _coconut_tre_check_0 = _parts is _coconut_recursive_func_0  #194 (line in Coconut source)
                    except _coconut.NameError:  #194 (line in Coconut source)
                        _coconut_tre_check_0 = False  #194 (line in Coconut source)
                    if _coconut_tre_check_0:  #194 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(_tod_of(t))  #194 (line in Coconut source)
                        continue  #194 (line in Coconut source)
                    else:  #194 (line in Coconut source)
                        return _coconut_tail_call_of(_parts)(_tod_of(t))  #194 (line in Coconut source)


            if not _coconut_match_check_0:  #195 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #195 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("t" in _coconut_match_kwargs)):  #195 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("t")  #195 (line in Coconut source)
                    _coconut_match_set_name_t = _coconut_match_temp_16  #195 (line in Coconut source)
                    if not _coconut_match_kwargs:  #195 (line in Coconut source)
                        _coconut_match_check_0 = True  #195 (line in Coconut source)
                if _coconut_match_check_0:  #195 (line in Coconut source)
                    t = _coconut_match_set_name_t  #195 (line in Coconut source)

                    raise TypeError(f"formatTime: can't format a {type(t).__name__}")  #196 (line in Coconut source)



            if _coconut_match_check_0 is False:  #172 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _parts:', _coconut_match_args, _coconut_match_kwargs)  #172 (line in Coconut source)
            return None  #172 (line in Coconut source)

    _coconut_recursive_func_0 = _parts  #172 (line in Coconut source)



class _Num(_coconut.typing.NamedTuple("_Num", [("value", 'int'), ("pad", 'str'), ("width", 'int')])):  #199 (line in Coconut source)
    """A number, padded by default with pad to width."""  #200 (line in Coconut source)


    __slots__ = ()  #199 (line in Coconut source)
    _coconut_is_data = True  #199 (line in Coconut source)
    __match_args__ = ('value', 'pad', 'width')  #199 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #199 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #199 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #199 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #199 (line in Coconut source)
    def __eq__(self, other):  #199 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #199 (line in Coconut source)
    def __hash__(self):  #199 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #199 (line in Coconut source)
    if not TYPE_CHECKING:  #199 (line in Coconut source)
        value: int  #199 (line in Coconut source)
        pad: str  #199 (line in Coconut source)
        width: int  #199 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #199 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #199 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #199 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #199 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #199 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (value, pad, width,) = _coconut.data_field_getters(3)  #199 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #199 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('value', 'pad', 'width'))  #199 (line in Coconut source)

class _Text(_coconut.typing.NamedTuple("_Text", [("text", 'str')])):  #203 (line in Coconut source)
    """Text, which the padding modifiers don't change."""  #204 (line in Coconut source)


    __slots__ = ()  #203 (line in Coconut source)
    _coconut_is_data = True  #203 (line in Coconut source)
    __match_args__ = ('text',)  #203 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #203 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #203 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #203 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #203 (line in Coconut source)
    def __eq__(self, other):  #203 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #203 (line in Coconut source)
    def __hash__(self):  #203 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #203 (line in Coconut source)
    if not TYPE_CHECKING:  #203 (line in Coconut source)
        text: str  #203 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #203 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #203 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #203 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #203 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #203 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (text,) = _coconut.data_field_getters(1)  #203 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #203 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('text',))  #203 (line in Coconut source)

class _Sub(_coconut.typing.NamedTuple("_Sub", [("fmt", 'str')])):  #207 (line in Coconut source)
    """A format that the specifier stands for."""  #208 (line in Coconut source)


    __slots__ = ()  #207 (line in Coconut source)
    _coconut_is_data = True  #207 (line in Coconut source)
    __match_args__ = ('fmt',)  #207 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #207 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #207 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #207 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #207 (line in Coconut source)
    def __eq__(self, other):  #207 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #207 (line in Coconut source)
    def __hash__(self):  #207 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #207 (line in Coconut source)
    if not TYPE_CHECKING:  #207 (line in Coconut source)
        fmt: str  #207 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #207 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #207 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #207 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #207 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #207 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (fmt,) = _coconut.data_field_getters(1)  #207 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #207 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('fmt',))  #207 (line in Coconut source)

def _hour12(tod: TimeOfDay) -> int:  #211 (line in Coconut source)
    return (tod.todHour - 1) % 12 + 1  #211 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_hour12)  #211 (line in Coconut source)


@_coconut_tco  #214 (line in Coconut source)
def _sec_fraction(tod: TimeOfDay) -> str:  #214 (line in Coconut source)
    """The 12 digits of picoseconds of the second."""  #215 (line in Coconut source)
    return _coconut_tail_call_of(str(_to_pico(tod.todSec) % _PICO).zfill)(12)  #216 (line in Coconut source)


#: the specifiers, by letter, and what each gives for a time's parts and the locale
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sec_fraction)  #214 (line in Coconut source)


_specs: T.Dict[str, _coconut.typing.Callable[[_Parts, TimeLocale], T.Any]] = {  #220 (line in Coconut source)
    "z": lambda p, _l: _Text(timeZoneOffsetString_(None, p.zone)),  #222 (line in Coconut source)
    "Z": lambda p, _l: _Text(p.zone.timeZoneName or timeZoneOffsetString_(None, p.zone)),  #223 (line in Coconut source)
    "c": lambda _p, loc: _Sub(loc.dateTimeFmt),  #225 (line in Coconut source)
    "R": lambda _p, _l: _Sub("%H:%M"),  #226 (line in Coconut source)
    "T": lambda _p, _l: _Sub("%H:%M:%S"),  #227 (line in Coconut source)
    "X": lambda _p, loc: _Sub(loc.timeFmt),  #228 (line in Coconut source)
    "r": lambda _p, loc: _Sub(loc.time12Fmt),  #229 (line in Coconut source)
    "P": lambda p, loc: _Text(loc.amPm[p.tod.todHour >= 12].lower()),  #230 (line in Coconut source)
    "p": lambda p, loc: _Text(loc.amPm[p.tod.todHour >= 12]),  #231 (line in Coconut source)
    "H": lambda p, _l: _Num(p.tod.todHour, "0", 2),  #232 (line in Coconut source)
    "k": lambda p, _l: _Num(p.tod.todHour, " ", 2),  #233 (line in Coconut source)
    "I": lambda p, _l: _Num(_hour12(p.tod), "0", 2),  #234 (line in Coconut source)
    "l": lambda p, _l: _Num(_hour12(p.tod), " ", 2),  #235 (line in Coconut source)
    "M": lambda p, _l: _Num(p.tod.todMin, "0", 2),  #236 (line in Coconut source)
    "S": lambda p, _l: _Num(_to_pico(p.tod.todSec) // _PICO, "0", 2),  #237 (line in Coconut source)
    "q": lambda p, _l: _Text(_sec_fraction(p.tod)),  #238 (line in Coconut source)
    "Q": lambda p, _l: _Text(("." + _sec_fraction(p.tod)).rstrip("0").rstrip(".")),  #239 (line in Coconut source)
    "s": lambda p, _l: _Num(_to_pico(p.posix) // _PICO, "0", 1),  #240 (line in Coconut source)
    "D": lambda _p, _l: _Sub("%m/%d/%y"),  #242 (line in Coconut source)
    "F": lambda _p, _l: _Sub("%Y-%m-%d"),  #243 (line in Coconut source)
    "x": lambda _p, loc: _Sub(loc.dateFmt),  #244 (line in Coconut source)
    "Y": lambda p, _l: _Num(toGregorian(p.day)[0], "0", 4),  #245 (line in Coconut source)
    "y": lambda p, _l: _Num(toGregorian(p.day)[0] % 100, "0", 2),  #246 (line in Coconut source)
    "C": lambda p, _l: _Num(toGregorian(p.day)[0] // 100, "0", 2),  #247 (line in Coconut source)
    "B": lambda p, loc: _Text(loc.months[toGregorian(p.day)[1] - 1][0]),  #248 (line in Coconut source)
    "b": lambda p, loc: _Text(loc.months[toGregorian(p.day)[1] - 1][1]),  #249 (line in Coconut source)
    "h": lambda p, loc: _Text(loc.months[toGregorian(p.day)[1] - 1][1]),  #250 (line in Coconut source)
    "m": lambda p, _l: _Num(toGregorian(p.day)[1], "0", 2),  #251 (line in Coconut source)
    "d": lambda p, _l: _Num(toGregorian(p.day)[2], "0", 2),  #252 (line in Coconut source)
    "e": lambda p, _l: _Num(toGregorian(p.day)[2], " ", 2),  #253 (line in Coconut source)
    "j": lambda p, _l: _Num(toOrdinalDate(p.day)[1], "0", 3),  #254 (line in Coconut source)
    "G": lambda p, _l: _Num(toWeekDate(p.day)[0], "0", 4),  #255 (line in Coconut source)
    "g": lambda p, _l: _Num(toWeekDate(p.day)[0] % 100, "0", 2),  #256 (line in Coconut source)
    "f": lambda p, _l: _Num(toWeekDate(p.day)[0] // 100, "0", 2),  #257 (line in Coconut source)
    "V": lambda p, _l: _Num(toWeekDate(p.day)[1], "0", 2),  #258 (line in Coconut source)
    "u": lambda p, _l: _Num(toWeekDate(p.day)[2], "0", 1),  #259 (line in Coconut source)
    "a": lambda p, loc: _Text(loc.wDays[sundayStartWeek(p.day)[1]][1]),  #260 (line in Coconut source)
    "A": lambda p, loc: _Text(loc.wDays[sundayStartWeek(p.day)[1]][0]),  #261 (line in Coconut source)
    "U": lambda p, _l: _Num(sundayStartWeek(p.day)[0], "0", 2),  #262 (line in Coconut source)
    "w": lambda p, _l: _Num(sundayStartWeek(p.day)[1], "0", 1),  #263 (line in Coconut source)
    "W": lambda p, _l: _Num(mondayStartWeek(p.day)[0], "0", 2)}  #264 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #220 (line in Coconut source)


class _Duration(_coconut.typing.NamedTuple("_Duration", [("months", 'int'), ("pico", 'int')])):  #268 (line in Coconut source)
    """A length of time to show, in months and picoseconds."""  #269 (line in Coconut source)


    __slots__ = ()  #268 (line in Coconut source)
    _coconut_is_data = True  #268 (line in Coconut source)
    __match_args__ = ('months', 'pico')  #268 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #268 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #268 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #268 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #268 (line in Coconut source)
    def __eq__(self, other):  #268 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #268 (line in Coconut source)
    def __hash__(self):  #268 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #268 (line in Coconut source)
    if not TYPE_CHECKING:  #268 (line in Coconut source)
        months: int  #268 (line in Coconut source)
        pico: int  #268 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #268 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #268 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #268 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #268 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #268 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (months, pico,) = _coconut.data_field_getters(2)  #268 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #268 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('months', 'pico'))  #268 (line in Coconut source)

def _count(t: _Duration, unit: int, per: _coconut.typing.Optional[int]) -> _Num:  #272 (line in Coconut source)
    """How many whole units of that many seconds are in t, or are left after taking out groups of per of them."""  #273 (line in Coconut source)
    _coconut_where_whole_0 = quot(t.pico, unit * _PICO)  #275 (line in Coconut source)


    return _Num(_coconut_where_whole_0 if per is None else quotRem(_coconut_where_whole_0, per)[1], "0", 1)  #274 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_count)  #272 (line in Coconut source)


def _decimal_seconds(pico: int) -> _Text:  #278 (line in Coconut source)
    _coconut_where_seconds_0, _coconut_where_rest_0 = divmod(abs(pico), _PICO)  #280 (line in Coconut source)


#: the specifiers for lengths of time
    return _Text(("-" if pico < 0 else "") + f"{_coconut_where_seconds_0}.{_coconut_where_rest_0:012d}".rstrip("0").rstrip("."))  #279 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_decimal_seconds)  #278 (line in Coconut source)


_duration_specs: T.Dict[str, _coconut.typing.Callable[[_Duration], T.Any]] = {  #284 (line in Coconut source)
    "y": lambda t: _Num(quot(t.months, 12), "0", 1),  #285 (line in Coconut source)
    "b": lambda t: _Num(t.months, "0", 1),  #286 (line in Coconut source)
    "B": lambda t: _Num(quotRem(t.months, 12)[1], "0", 2),  #287 (line in Coconut source)
    "w": lambda t: _count(t, 7 * 86400, None),  #288 (line in Coconut source)
    "d": lambda t: _count(t, 86400, None),  #289 (line in Coconut source)
    "D": lambda t: _count(t, 86400, 7),  #290 (line in Coconut source)
    "h": lambda t: _count(t, 3600, None),  #291 (line in Coconut source)
    "H": lambda t: _count(t, 3600, 24)._replace(width=2),  #292 (line in Coconut source)
    "m": lambda t: _count(t, 60, None),  #293 (line in Coconut source)
    "M": lambda t: _count(t, 60, 60)._replace(width=2),  #294 (line in Coconut source)
    "s": lambda t: _count(t, 1, None),  #295 (line in Coconut source)
    "S": lambda t: _count(t, 1, 60)._replace(width=2),  #296 (line in Coconut source)
    "Es": lambda t: _decimal_seconds(t.pico),  #297 (line in Coconut source)
    "ES": lambda t: _decimal_seconds(quotRem(t.pico, 60 * _PICO)[1])}  #298 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #284 (line in Coconut source)

#: the specifiers for months
_month_specs = frozenset("YyCBbhm")  #302 (line in Coconut source)

_spec_re = _re.compile(r"%([-_0^#]?)(\d*)(E?)(.)", _re.DOTALL)  #304 (line in Coconut source)


if TYPE_CHECKING:  #307 (line in Coconut source)
    @_coconut_tco  #307 (line in Coconut source)
    def _render(value: _coconut.typing.Union[_Num, _Text, _Sub], modifier: str, width: str, locale: TimeLocale, parts: T.Any) -> str:  #307 (line in Coconut source)
        """The text of a specifier's value, with the modifier and width applied."""  #307 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #307 (line in Coconut source)
            if _coconut.isinstance(value, _Sub) or _coconut.isinstance(value, _Text) or _coconut.isinstance(value, _Num):  #307 (line in Coconut source)
                pass  #307 (line in Coconut source)
            else:  #307 (line in Coconut source)
                _coconut.match_must_be_total(value)  #307 (line in Coconut source)
        if _coconut.isinstance(value, _Sub):  #316 (line in Coconut source)
            fmt = value.fmt  #316 (line in Coconut source)
            return _format(locale, fmt, parts)  #316 (line in Coconut source)
        if _coconut.isinstance(value, _Text) and modifier == "^":  #317 (line in Coconut source)
            _coconut_case_text_0 = value.text  #317 (line in Coconut source)
            return _coconut_case_text_0.upper().rjust(int(width or 0))  #317 (line in Coconut source)
        if _coconut.isinstance(value, _Text) and modifier == "#":  #318 (line in Coconut source)
            _coconut_case_text_1 = value.text  #318 (line in Coconut source)
            return _coconut_case_text_1.lower().rjust(int(width or 0))  #318 (line in Coconut source)
        if _coconut.isinstance(value, _Text):  #319 (line in Coconut source)
            _coconut_case_text_2 = value.text  #319 (line in Coconut source)
            return _coconut_case_text_2.rjust(int(width or 0))  #319 (line in Coconut source)
        if _coconut.isinstance(value, _Num):  #320 (line in Coconut source)
            n = value.value  #320 (line in Coconut source)
            pad = value.pad  #320 (line in Coconut source)
            default_width = value.width  #320 (line in Coconut source)
            digits = str(abs(n))  #321 (line in Coconut source)
            padded = (  #322 (line in Coconut source)
                digits  #323 (line in Coconut source)
                if modifier == "-"  #324 (line in Coconut source)
                else digits.rjust(  #325 (line in Coconut source)
                    int(width or default_width),  #326 (line in Coconut source)
                    " " if modifier == "_" else "0" if modifier == "0" else pad))  #327 (line in Coconut source)
            return ("-" if n < 0 else "") + padded  #330 (line in Coconut source)


        raise _coconut.NotImplementedError  #307 (line in Coconut source)
else:  #307 (line in Coconut source)
    @_coconut_tco  #307 (line in Coconut source)
    @_coconut_match_params('1 value, modifier, width, locale, parts', {"value": '_coconut.typing.Union[_Num, _Text, _Sub]', "modifier": 'str', "width": 'str', "locale": 'TimeLocale', "parts": 'T.Any', "return": 'str'})  #308 (line in Coconut source)
    def _render(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #307 (line in Coconut source)
        """The text of a specifier's value, with the modifier and width applied."""  #307 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #307 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #307 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #307 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #307 (line in Coconut source)
        if not _coconut_match_check_1:  #316 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #316 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 5) and ((_coconut_match_args_len > 3) != ("locale" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 4) != ("parts" in _coconut_match_kwargs)):  #316 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[0]  #316 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("locale")  #316 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("parts")  #316 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_17, _Sub):  #316 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_temp_17 if _coconut_type(_coconut_match_temp_17) is _Sub and _coconut.len(_coconut_match_temp_17) == 1 else _coconut_match_data_fields(_coconut_match_temp_17, _Sub, '_Sub', 1)  #316 (line in Coconut source)
                    _coconut_match_set_name_locale = _coconut_match_temp_18  #316 (line in Coconut source)
                    _coconut_match_set_name_parts = _coconut_match_temp_19  #316 (line in Coconut source)
                    if _coconut_match_temp_20 is not None:  #316 (line in Coconut source)
                        _coconut_match_set_name_fmt = _coconut_match_temp_20[0]  #316 (line in Coconut source)
                        if not _coconut_match_kwargs:  #316 (line in Coconut source)
                            _coconut_match_check_1 = True  #316 (line in Coconut source)
            if _coconut_match_check_1:  #316 (line in Coconut source)
                fmt = _coconut_match_set_name_fmt  #316 (line in Coconut source)
                locale = _coconut_match_set_name_locale  #316 (line in Coconut source)
                parts = _coconut_match_set_name_parts  #316 (line in Coconut source)

                return _coconut_tail_call_of(_format)(locale, fmt, parts)  #316 (line in Coconut source)

        if not _coconut_match_check_1:  #317 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #317 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len == 5) and ("width" not in _coconut_match_kwargs):  #317 (line in Coconut source)
                if _coconut_match_args[1] == "^":  #317 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_args[0]  #317 (line in Coconut source)
                    _coconut_match_set_name_width = _coconut_match_args[2]  #317 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_21, _Text):  #317 (line in Coconut source)
                        _coconut_match_temp_22 = _coconut_match_temp_21 if _coconut_type(_coconut_match_temp_21) is _Text and _coconut.len(_coconut_match_temp_21) == 1 else _coconut_match_data_fields(_coconut_match_temp_21, _Text, '_Text', 1)  #317 (line in Coconut source)
                        if _coconut_match_temp_22 is not None:  #317 (line in Coconut source)
                            _coconut_match_set_name_text = _coconut_match_temp_22[0]  #317 (line in Coconut source)
                            if not _coconut_match_kwargs:  #317 (line in Coconut source)
                                _coconut_match_check_1 = True  #317 (line in Coconut source)
            if _coconut_match_check_1:  #317 (line in Coconut source)
                text = _coconut_match_set_name_text  #317 (line in Coconut source)
                width = _coconut_match_set_name_width  #317 (line in Coconut source)

                return _coconut_tail_call_of(text.upper().rjust)(int(width or 0))  #317 (line in Coconut source)

        if not _coconut_match_check_1:  #318 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #318 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len == 5) and ("width" not in _coconut_match_kwargs):  #318 (line in Coconut source)
                if _coconut_match_args[1] == "#":  #318 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_args[0]  #318 (line in Coconut source)
                    _coconut_match_set_name_width = _coconut_match_args[2]  #318 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_23, _Text):  #318 (line in Coconut source)
                        _coconut_match_temp_24 = _coconut_match_temp_23 if _coconut_type(_coconut_match_temp_23) is _Text and _coconut.len(_coconut_match_temp_23) == 1 else _coconut_match_data_fields(_coconut_match_temp_23, _Text, '_Text', 1)  #318 (line in Coconut source)
                        if _coconut_match_temp_24 is not None:  #318 (line in Coconut source)
                            _coconut_match_set_name_text = _coconut_match_temp_24[0]  #318 (line in Coconut source)
                            if not _coconut_match_kwargs:  #318 (line in Coconut source)
                                _coconut_match_check_1 = True  #318 (line in Coconut source)
            if _coconut_match_check_1:  #318 (line in Coconut source)
                text = _coconut_match_set_name_text  #318 (line in Coconut source)
                width = _coconut_match_set_name_width  #318 (line in Coconut source)

                return _coconut_tail_call_of(text.lower().rjust)(int(width or 0))  #318 (line in Coconut source)

        if not _coconut_match_check_1:  #319 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #319 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len == 5) and ("width" not in _coconut_match_kwargs):  #319 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[0]  #319 (line in Coconut source)
                _coconut_match_set_name_width = _coconut_match_args[2]  #319 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_25, _Text):  #319 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_temp_25 if _coconut_type(_coconut_match_temp_25) is _Text and _coconut.len(_coconut_match_temp_25) == 1 else _coconut_match_data_fields(_coconut_match_temp_25, _Text, '_Text', 1)  #319 (line in Coconut source)
                    if _coconut_match_temp_26 is not None:  #319 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_match_temp_26[0]  #319 (line in Coconut source)
                        if not _coconut_match_kwargs:  #319 (line in Coconut source)
                            _coconut_match_check_1 = True  #319 (line in Coconut source)
            if _coconut_match_check_1:  #319 (line in Coconut source)
                text = _coconut_match_set_name_text  #319 (line in Coconut source)
                width = _coconut_match_set_name_width  #319 (line in Coconut source)

                return _coconut_tail_call_of(text.rjust)(int(width or 0))  #319 (line in Coconut source)

        if not _coconut_match_check_1:  #320 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #320 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len == 5) and ("modifier" not in _coconut_match_kwargs) and ("width" not in _coconut_match_kwargs):  #320 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[0]  #320 (line in Coconut source)
                _coconut_match_set_name_modifier = _coconut_match_args[1]  #320 (line in Coconut source)
                _coconut_match_set_name_width = _coconut_match_args[2]  #320 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_27, _Num):  #320 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_temp_27 if _coconut_type(_coconut_match_temp_27) is _Num and _coconut.len(_coconut_match_temp_27) == 3 else _coconut_match_data_fields(_coconut_match_temp_27, _Num, '_Num', 3)  #320 (line in Coconut source)
                    if _coconut_match_temp_28 is not None:  #320 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_28[0]  #320 (line in Coconut source)
                        _coconut_match_set_name_pad = _coconut_match_temp_28[1]  #320 (line in Coconut source)
                        _coconut_match_set_name_default_width = _coconut_match_temp_28[2]  #320 (line in Coconut source)
                        if not _coconut_match_kwargs:  #320 (line in Coconut source)
                            _coconut_match_check_1 = True  #320 (line in Coconut source)
            if _coconut_match_check_1:  #320 (line in Coconut source)
                n = _coconut_match_set_name_n  #320 (line in Coconut source)
                pad = _coconut_match_set_name_pad  #320 (line in Coconut source)
                default_width = _coconut_match_set_name_default_width  #320 (line in Coconut source)
                modifier = _coconut_match_set_name_modifier  #320 (line in Coconut source)
                width = _coconut_match_set_name_width  #320 (line in Coconut source)

                digits = str(abs(n))  #321 (line in Coconut source)
                padded = (  #322 (line in Coconut source)
                    digits  #323 (line in Coconut source)
                    if modifier == "-"  #324 (line in Coconut source)
                    else digits.rjust(  #325 (line in Coconut source)
                        int(width or default_width),  #326 (line in Coconut source)
                        " " if modifier == "_" else "0" if modifier == "0" else pad))  #327 (line in Coconut source)
                return ("-" if n < 0 else "") + padded  #330 (line in Coconut source)



        if _coconut_match_check_1 is False:  #307 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _render:', _coconut_match_args, _coconut_match_kwargs)  #307 (line in Coconut source)




if TYPE_CHECKING:  #333 (line in Coconut source)
    @_coconut_tco  #333 (line in Coconut source)
    def _expand(m: _re.Match[str], locale: TimeLocale, parts: T.Any) -> str:  #333 (line in Coconut source)
        """The text that a match of _spec_re stands for."""  #333 (line in Coconut source)

        _coconut_case_fields_2 = _coconut_match_fields(None, Month, 'Month', 1)  # type: _coconut_matched_fields  #342 (line in Coconut source)
        if m.group(4) == "%":  #336 (line in Coconut source)
            return "%"  #336 (line in Coconut source)
        if m.group(4) == "t":  #337 (line in Coconut source)
            return "\t"  #337 (line in Coconut source)
        if m.group(4) == "n":  #338 (line in Coconut source)
            return "\n"  #338 (line in Coconut source)
        _coconut_case_item_2 = parts  #339 (line in Coconut source)
        if _coconut.bool():  #339 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_2, _Duration)  #339 (line in Coconut source)
            _coconut_case_t_14 = _coconut_case_item_2  #339 (line in Coconut source)
            if m.group(3) + m.group(4) in _duration_specs:  #339 (line in Coconut source)
                return _render(  #339 (line in Coconut source)
                    _duration_specs[m.group(3) + m.group(4)](_coconut_case_t_14), m.group(1), m.group(2), locale, _coconut_case_t_14)  #340 (line in Coconut source)
        _coconut_case_item_3 = parts  #342 (line in Coconut source)
        if _coconut.bool():  #342 (line in Coconut source)
            month = _coconut_sentinel  #342 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_3, Month)  #342 (line in Coconut source)
            if m.group(4) in _month_specs:  #342 (line in Coconut source)
                return _render(  #342 (line in Coconut source)
                    _specs[m.group(4)](_parts(fromGregorian(*toYearMonth(month), 1)), locale),  #343 (line in Coconut source)
                    m.group(1),  #344 (line in Coconut source)
                    m.group(2),  #345 (line in Coconut source)
                    locale,  #346 (line in Coconut source)
                    month)  #347 (line in Coconut source)
        _coconut_case_t_15 = _coconut_sentinel  #349 (line in Coconut source)
        if (isinstance)(_coconut_case_t_15, (_Duration, Month)):  #349 (line in Coconut source)
            raise ValueError(  #350 (line in Coconut source)
                f"formatTime: {m.group(0)!r} doesn't format a {type(_coconut_case_t_15).__name__.lstrip('_')}")  #351 (line in Coconut source)
        _coconut_case_parts_0 = _coconut_sentinel  #353 (line in Coconut source)
        if m.group(3) == "E" and m.group(4) == "z":  #356 (line in Coconut source)
            return timeZoneOffsetString_(":", _coconut_case_parts_0.zone)  #357 (line in Coconut source)
        _coconut_case_parts_1 = _coconut_sentinel  #358 (line in Coconut source)
        if m.group(4) in _specs:  #358 (line in Coconut source)
            return _render(  #358 (line in Coconut source)
                _specs[m.group(4)](_coconut_case_parts_1, locale), m.group(1), m.group(2), locale, _coconut_case_parts_1)  #359 (line in Coconut source)
        raise ValueError(f"formatTime: unknown specifier {m.group(0)!r}")  #362 (line in Coconut source)


else:  #333 (line in Coconut source)
    @_coconut_tco  #333 (line in Coconut source)
    @_coconut_match_params('0 m, locale, parts', {"m": '_re.Match[str]', "locale": 'TimeLocale', "parts": 'T.Any', "return": 'str'})  #334 (line in Coconut source)
    def _expand(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #333 (line in Coconut source)
        """The text that a match of _spec_re stands for."""  #333 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #333 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #333 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #333 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #333 (line in Coconut source)
        if not _coconut_match_check_2:  #336 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("m" not in _coconut_match_kwargs):  #336 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_args[0]  #336 (line in Coconut source)
                if not _coconut_match_kwargs:  #336 (line in Coconut source)
                    _coconut_match_check_2 = True  #336 (line in Coconut source)
            if _coconut_match_check_2:  #336 (line in Coconut source)
                m = _coconut_match_set_name_m  #336 (line in Coconut source)
                if m.group(4) == "%":  #336 (line in Coconut source)

                    return "%"  #336 (line in Coconut source)
                else:  #336 (line in Coconut source)
                    _coconut_match_check_2 = False  #336 (line in Coconut source)

        if not _coconut_match_check_2:  #337 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("m" not in _coconut_match_kwargs):  #337 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_args[0]  #337 (line in Coconut source)
                if not _coconut_match_kwargs:  #337 (line in Coconut source)
                    _coconut_match_check_2 = True  #337 (line in Coconut source)
            if _coconut_match_check_2:  #337 (line in Coconut source)
                m = _coconut_match_set_name_m  #337 (line in Coconut source)
                if m.group(4) == "t":  #337 (line in Coconut source)

                    return "\t"  #337 (line in Coconut source)
                else:  #337 (line in Coconut source)
                    _coconut_match_check_2 = False  #337 (line in Coconut source)

        if not _coconut_match_check_2:  #338 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("m" not in _coconut_match_kwargs):  #338 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_args[0]  #338 (line in Coconut source)
                if not _coconut_match_kwargs:  #338 (line in Coconut source)
                    _coconut_match_check_2 = True  #338 (line in Coconut source)
            if _coconut_match_check_2:  #338 (line in Coconut source)
                m = _coconut_match_set_name_m  #338 (line in Coconut source)
                if m.group(4) == "n":  #338 (line in Coconut source)

                    return "\n"  #338 (line in Coconut source)
                else:  #338 (line in Coconut source)
                    _coconut_match_check_2 = False  #338 (line in Coconut source)

        if not _coconut_match_check_2:  #339 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #339 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("locale" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("t" in _coconut_match_kwargs)):  #339 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #339 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("locale")  #339 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("t")  #339 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_temp_29  #339 (line in Coconut source)
                _coconut_match_set_name_locale = _coconut_match_temp_30  #339 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_31, _Duration):  #339 (line in Coconut source)
                    _coconut_match_set_name_t = _coconut_match_temp_31  #339 (line in Coconut source)
                    if not _coconut_match_kwargs:  #339 (line in Coconut source)
                        _coconut_match_check_2 = True  #339 (line in Coconut source)
            if _coconut_match_check_2:  #339 (line in Coconut source)
                m = _coconut_match_set_name_m  #339 (line in Coconut source)
                locale = _coconut_match_set_name_locale  #339 (line in Coconut source)
                t = _coconut_match_set_name_t  #339 (line in Coconut source)
                if m.group(3) + m.group(4) in _duration_specs:  #339 (line in Coconut source)

                    return _coconut_tail_call_of(_render)(  #339 (line in Coconut source)
                        _duration_specs[m.group(3) + m.group(4)](t), m.group(1), m.group(2), locale, t)  #340 (line in Coconut source)
                else:  #339 (line in Coconut source)
                    _coconut_match_check_2 = False  #339 (line in Coconut source)

        if not _coconut_match_check_2:  #342 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #342 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("locale" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("month" in _coconut_match_kwargs)):  #342 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #342 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("locale")  #342 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("month")  #342 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_34, Month):  #342 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_32  #342 (line in Coconut source)
                    _coconut_match_set_name_locale = _coconut_match_temp_33  #342 (line in Coconut source)
                    _coconut_match_set_name_month = _coconut_match_temp_34  #342 (line in Coconut source)
                    _coconut_match_temp_35 = _coconut_match_fields(_coconut_match_temp_34, Month, 'Month', 1)  # type: _coconut_matched_fields  #342 (line in Coconut source)
                    if _coconut_match_temp_35 is not None:  #342 (line in Coconut source)
                        if not _coconut_match_kwargs:  #342 (line in Coconut source)
                            _coconut_match_check_2 = True  #342 (line in Coconut source)
            if _coconut_match_check_2:  #342 (line in Coconut source)
                m = _coconut_match_set_name_m  #342 (line in Coconut source)
                locale = _coconut_match_set_name_locale  #342 (line in Coconut source)
                month = _coconut_match_set_name_month  #342 (line in Coconut source)
                if m.group(4) in _month_specs:  #342 (line in Coconut source)

                    return _coconut_tail_call_of(_render)(  #342 (line in Coconut source)
                        _specs[m.group(4)](_parts(fromGregorian(*toYearMonth(month), 1)), locale),  #343 (line in Coconut source)
                        m.group(1),  #344 (line in Coconut source)
                        m.group(2),  #345 (line in Coconut source)
                        locale,  #346 (line in Coconut source)
                        month)  #347 (line in Coconut source)
                else:  #342 (line in Coconut source)
                    _coconut_match_check_2 = False  #342 (line in Coconut source)

        if not _coconut_match_check_2:  #349 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #349 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("m" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("t" in _coconut_match_kwargs)):  #349 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_args[0]  #349 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("t")  #349 (line in Coconut source)
                _coconut_match_set_name_t = _coconut_match_temp_36  #349 (line in Coconut source)
                if not _coconut_match_kwargs:  #349 (line in Coconut source)
                    _coconut_match_check_2 = True  #349 (line in Coconut source)
            if _coconut_match_check_2:  #349 (line in Coconut source)
                m = _coconut_match_set_name_m  #349 (line in Coconut source)
                t = _coconut_match_set_name_t  #349 (line in Coconut source)
                if (isinstance)(t, (_Duration, Month)):  #349 (line in Coconut source)

                    raise ValueError(  #350 (line in Coconut source)
                        f"formatTime: {m.group(0)!r} doesn't format a {type(t).__name__.lstrip('_')}")  #351 (line in Coconut source)
                else:  #349 (line in Coconut source)
                    _coconut_match_check_2 = False  #349 (line in Coconut source)

        if not _coconut_match_check_2:  #353 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #353 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("m" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("parts" in _coconut_match_kwargs)):  #353 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_args[0]  #353 (line in Coconut source)
                _coconut_match_temp_37 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("parts")  #353 (line in Coconut source)
                _coconut_match_set_name_parts = _coconut_match_temp_37  #353 (line in Coconut source)
                if not _coconut_match_kwargs:  #353 (line in Coconut source)
                    _coconut_match_check_2 = True  #353 (line in Coconut source)
            if _coconut_match_check_2:  #353 (line in Coconut source)
                m = _coconut_match_set_name_m  #353 (line in Coconut source)
                parts = _coconut_match_set_name_parts  #353 (line in Coconut source)
                if m.group(3) == "E" and m.group(4) == "z":  #356 (line in Coconut source)

                    return _coconut_tail_call_of(timeZoneOffsetString_)(":", parts.zone)  #357 (line in Coconut source)
                else:  #356 (line in Coconut source)
                    _coconut_match_check_2 = False  #353 (line in Coconut source)

        if not _coconut_match_check_2:  #358 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #358 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("locale" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("parts" in _coconut_match_kwargs)):  #358 (line in Coconut source)
                _coconut_match_temp_38 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #358 (line in Coconut source)
                _coconut_match_temp_39 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("locale")  #358 (line in Coconut source)
                _coconut_match_temp_40 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("parts")  #358 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_temp_38  #358 (line in Coconut source)
                _coconut_match_set_name_locale = _coconut_match_temp_39  #358 (line in Coconut source)
                _coconut_match_set_name_parts = _coconut_match_temp_40  #358 (line in Coconut source)
                if not _coconut_match_kwargs:  #358 (line in Coconut source)
                    _coconut_match_check_2 = True  #358 (line in Coconut source)
            if _coconut_match_check_2:  #358 (line in Coconut source)
                m = _coconut_match_set_name_m  #358 (line in Coconut source)
                locale = _coconut_match_set_name_locale  #358 (line in Coconut source)
                parts = _coconut_match_set_name_parts  #358 (line in Coconut source)
                if m.group(4) in _specs:  #358 (line in Coconut source)

                    return _coconut_tail_call_of(_render)(  #358 (line in Coconut source)
                        _specs[m.group(4)](parts, locale), m.group(1), m.group(2), locale, parts)  #359 (line in Coconut source)
                else:  #358 (line in Coconut source)
                    _coconut_match_check_2 = False  #358 (line in Coconut source)

        if not _coconut_match_check_2:  #361 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #361 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("m" not in _coconut_match_kwargs):  #361 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_args[0]  #361 (line in Coconut source)
                if not _coconut_match_kwargs:  #361 (line in Coconut source)
                    _coconut_match_check_2 = True  #361 (line in Coconut source)
            if _coconut_match_check_2:  #361 (line in Coconut source)
                m = _coconut_match_set_name_m  #361 (line in Coconut source)

                raise ValueError(f"formatTime: unknown specifier {m.group(0)!r}")  #362 (line in Coconut source)



        if _coconut_match_check_2 is False:  #333 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _expand:', _coconut_match_args, _coconut_match_kwargs)  #333 (line in Coconut source)




@_coconut_tco  #365 (line in Coconut source)
def _format(locale: TimeLocale, fmt: str, parts: T.Any) -> str:  #365 (line in Coconut source)
    return _coconut_tail_call_of(_spec_re.sub)(lambda m: _expand(m, locale, parts), fmt)  #366 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_format)  #365 (line in Coconut source)


@_coconut_tco  #369 (line in Coconut source)
def formatTime(locale: TimeLocale, fmt: str, t: T.Any) -> str:  #369 (line in Coconut source)
    """
    formatTime :: FormatTime t => TimeLocale -> String -> t -> String
    -- formats a Day, TimeOfDay, LocalTime, TimeZone, ZonedTime, or UTCTime
    --  (a UTCTime is in the UTC zone), a Month, or a DiffTime,
    --  NominalDiffTime, CalendarDiffDays, or CalendarDiffTime (with its own
    --  specifiers; see the top of this module), or a datetime, date, or time
    """  #376 (line in Coconut source)
    return _coconut_tail_call_of(_format)(locale, fmt, _parts(t))  #377 (line in Coconut source)


# Parsing:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(formatTime)  #369 (line in Coconut source)


def _names_re(names: _coconut.typing.Iterable[str]) -> str:  #383 (line in Coconut source)
    return ("(" + "|".join((_re.escape(n) for n in sorted(names, key=len, reverse=True))) + ")")  #384 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_names_re)  #383 (line in Coconut source)


def _parse_res(locale: TimeLocale) -> T.Dict[str, str]:  #388 (line in Coconut source)
    """The regular expression each specifier matches."""  #389 (line in Coconut source)
    return {  #390 (line in Coconut source)
        "z": r"([+-]\d\d:?\d\d)",  #391 (line in Coconut source)
        "Z": r"([+-]\d\d:?\d\d|[A-Za-z]+)",  #392 (line in Coconut source)
        "P": _names_re((n.lower() for n in locale.amPm)),  #393 (line in Coconut source)
        "p": _names_re(locale.amPm),  #394 (line in Coconut source)
        "H": r"(\d\d?)",  #395 (line in Coconut source)
        "k": r"( ?\d\d?)",  #396 (line in Coconut source)
        "I": r"(\d\d?)",  #397 (line in Coconut source)
        "l": r"( ?\d\d?)",  #398 (line in Coconut source)
        "M": r"(\d\d?)",  #399 (line in Coconut source)
        "S": r"(\d\d?)",  #400 (line in Coconut source)
        "q": r"(\d{1,12})", "Q": r"((?:\.\d*)?)", "s": r"(-?\d+)",  #401 (line in Coconut source)
        "Y": r"(-?\d{1,})",  #402 (line in Coconut source)
        "y": r"(\d\d)",  #403 (line in Coconut source)
        "C": r"(-?\d{1,2})",  #404 (line in Coconut source)
        "G": r"(-?\d{1,})",  #405 (line in Coconut source)
        "g": r"(\d\d)",  #406 (line in Coconut source)
        "f": r"(-?\d{1,2})",  #407 (line in Coconut source)
        "B": _names_re((n for n, _ in locale.months)),  #408 (line in Coconut source)
        "b": _names_re((a for _, a in locale.months)),  #409 (line in Coconut source)
        "h": _names_re((a for _, a in locale.months)),  #410 (line in Coconut source)
        "m": r"(\d\d?)",  #411 (line in Coconut source)
        "d": r"(\d\d?)",  #412 (line in Coconut source)
        "e": r"( ?\d\d?)",  #413 (line in Coconut source)
        "j": r"(\d{1,3})",  #414 (line in Coconut source)
        "V": r"(\d\d?)",  #415 (line in Coconut source)
        "u": r"([1-7])",  #416 (line in Coconut source)
        "a": _names_re((a for _, a in locale.wDays)),  #417 (line in Coconut source)
        "A": _names_re((n for n, _ in locale.wDays)),  #418 (line in Coconut source)
        "U": r"(\d\d?)",  #419 (line in Coconut source)
        "w": r"([0-6])",  #420 (line in Coconut source)
        "W": r"(\d\d?)"}  #421 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_res)  #388 (line in Coconut source)


@_coconut_tco  #425 (line in Coconut source)
def _expand_subs(locale: TimeLocale, fmt: str) -> str:  #425 (line in Coconut source)
    """fmt with %c, %R, %T, %X, %r, %D, %F, and %x replaced by what they stand for."""  #426 (line in Coconut source)
    expanded = _re.sub(  #427 (line in Coconut source)
        r"%([-_0^#]?)(\d*)([cRTXrDFx])",  #428 (line in Coconut source)
        lambda m: _specs[m.group(3)](_Parts(None, None, None, None), locale).fmt,  #429 (line in Coconut source)
        fmt)  #430 (line in Coconut source)
    if expanded == fmt:  #432 (line in Coconut source)
        return expanded  #432 (line in Coconut source)
    return _coconut_tail_call_of(_expand_subs)(locale, expanded)  #432 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_expand_subs)  #425 (line in Coconut source)


def _format_re(locale: TimeLocale, fmt: str) -> (_coconut.typing.Tuple[str, T.List[str]]):  #435 (line in Coconut source)
    """A regular expression for fmt, and the specifier letter of each of its groups."""  #436 (line in Coconut source)
    res = _parse_res(locale)  #437 (line in Coconut source)
    pieces: T.List[(_coconut.typing.Tuple[str, _coconut.typing.Optional[str]])] = [_piece(m, res) for m in _re.finditer(r"%[-_0^#]?\d*E?.|\s+|[^%\s]+", _expand_subs(locale, fmt), _re.DOTALL)]  #438 (line in Coconut source)
    return ("".join((r for r, _ in pieces)), [c for _, c in pieces if c is not None])  #439 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_format_re)  #435 (line in Coconut source)


if TYPE_CHECKING:  #442 (line in Coconut source)
    def _piece(m: _re.Match[str], res: T.Dict[str, str]) -> (_coconut.typing.Tuple[str, _coconut.typing.Optional[str]]):  #442 (line in Coconut source)

        if m.group(0).isspace() or m.group(0) in ("%t", "%n"):  #444 (line in Coconut source)
            return (r"\s*", None)  #444 (line in Coconut source)
        if m.group(0) == "%%":  #445 (line in Coconut source)
            return ("%", None)  #445 (line in Coconut source)
        if m.group(0).startswith("%") and m.group(0)[-1] in res:  #448 (line in Coconut source)
            return (res[m.group(0)[-1]], m.group(0)[-1])  #449 (line in Coconut source)
        if m.group(0).startswith("%"):  #450 (line in Coconut source)
            raise ValueError(f"parseTimeM: unknown specifier {m.group(0)!r}")  #451 (line in Coconut source)
        return (_re.escape(m.group(0)), None)  #452 (line in Coconut source)


else:  #442 (line in Coconut source)
    @_coconut_match_params('0 m, res', {"m": '_re.Match[str]', "res": 'T.Dict[str, str]', "return": '(_coconut.typing.Tuple[str, _coconut.typing.Optional[str]])'})  #442 (line in Coconut source)
    def _piece(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #442 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #442 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #442 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #442 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #442 (line in Coconut source)
        if not _coconut_match_check_3:  #444 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("m" not in _coconut_match_kwargs):  #444 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_args[0]  #444 (line in Coconut source)
                if not _coconut_match_kwargs:  #444 (line in Coconut source)
                    _coconut_match_check_3 = True  #444 (line in Coconut source)
            if _coconut_match_check_3:  #444 (line in Coconut source)
                m = _coconut_match_set_name_m  #444 (line in Coconut source)
                if m.group(0).isspace() or m.group(0) in ("%t", "%n"):  #444 (line in Coconut source)

                    return (r"\s*", None)  #444 (line in Coconut source)
                else:  #444 (line in Coconut source)
                    _coconut_match_check_3 = False  #444 (line in Coconut source)

        if not _coconut_match_check_3:  #445 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("m" not in _coconut_match_kwargs):  #445 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_args[0]  #445 (line in Coconut source)
                if not _coconut_match_kwargs:  #445 (line in Coconut source)
                    _coconut_match_check_3 = True  #445 (line in Coconut source)
            if _coconut_match_check_3:  #445 (line in Coconut source)
                m = _coconut_match_set_name_m  #445 (line in Coconut source)
                if m.group(0) == "%%":  #445 (line in Coconut source)

                    return ("%", None)  #445 (line in Coconut source)
                else:  #445 (line in Coconut source)
                    _coconut_match_check_3 = False  #445 (line in Coconut source)

        if not _coconut_match_check_3:  #446 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #446 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("res" in _coconut_match_kwargs)):  #446 (line in Coconut source)
                _coconut_match_temp_41 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #446 (line in Coconut source)
                _coconut_match_temp_42 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("res")  #446 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_temp_41  #446 (line in Coconut source)
                _coconut_match_set_name_res = _coconut_match_temp_42  #446 (line in Coconut source)
                if not _coconut_match_kwargs:  #446 (line in Coconut source)
                    _coconut_match_check_3 = True  #446 (line in Coconut source)
            if _coconut_match_check_3:  #446 (line in Coconut source)
                m = _coconut_match_set_name_m  #446 (line in Coconut source)
                res = _coconut_match_set_name_res  #446 (line in Coconut source)
                if m.group(0).startswith("%") and m.group(0)[-1] in res:  #448 (line in Coconut source)

                    return (res[m.group(0)[-1]], m.group(0)[-1])  #449 (line in Coconut source)
                else:  #448 (line in Coconut source)
                    _coconut_match_check_3 = False  #446 (line in Coconut source)

        if not _coconut_match_check_3:  #450 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #450 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("m" not in _coconut_match_kwargs):  #450 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_args[0]  #450 (line in Coconut source)
                if not _coconut_match_kwargs:  #450 (line in Coconut source)
                    _coconut_match_check_3 = True  #450 (line in Coconut source)
            if _coconut_match_check_3:  #450 (line in Coconut source)
                m = _coconut_match_set_name_m  #450 (line in Coconut source)
                if m.group(0).startswith("%"):  #450 (line in Coconut source)

                    raise ValueError(f"parseTimeM: unknown specifier {m.group(0)!r}")  #451 (line in Coconut source)
                else:  #450 (line in Coconut source)
                    _coconut_match_check_3 = False  #450 (line in Coconut source)

        if not _coconut_match_check_3:  #452 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #452 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("m" not in _coconut_match_kwargs):  #452 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_args[0]  #452 (line in Coconut source)
                if not _coconut_match_kwargs:  #452 (line in Coconut source)
                    _coconut_match_check_3 = True  #452 (line in Coconut source)
            if _coconut_match_check_3:  #452 (line in Coconut source)
                m = _coconut_match_set_name_m  #452 (line in Coconut source)

                return (_re.escape(m.group(0)), None)  #452 (line in Coconut source)



        if _coconut_match_check_3 is False:  #442 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _piece:', _coconut_match_args, _coconut_match_kwargs)  #442 (line in Coconut source)




def _lookup(fields: T.Dict[str, str], *letters: str) -> _coconut.typing.Optional[str]:  #455 (line in Coconut source)
    """The text parsed for the first of letters that was parsed."""  #456 (line in Coconut source)
    return next((fields[c] for c in letters if c in fields), None)  #457 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_lookup)  #455 (line in Coconut source)


@_coconut_tco  #460 (line in Coconut source)
def _index_of(name: str, names: _coconut.typing.Iterable[str]) -> int:  #460 (line in Coconut source)
    return _coconut_tail_call_of([n.lower() for n in names].index)(  #460 (line in Coconut source)
        name.lower())  #461 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_index_of)  #460 (line in Coconut source)


if TYPE_CHECKING:  #465 (line in Coconut source)
    @_coconut_tco  #465 (line in Coconut source)
    def _zone(fields: T.Dict[str, str], locale: TimeLocale) -> _coconut.typing.Optional[TimeZone]:  #465 (line in Coconut source)

        if "z" in fields or ("Z" in fields and fields["Z"][0] in "+-"):  #467 (line in Coconut source)
            text = (fields.get("z") or fields["Z"]).replace(":", "")  #468 (line in Coconut source)
            return minutesToTimeZone(  #469 (line in Coconut source)
                (-1 if text[0] == "-" else 1) * (int(text[1:3]) * 60 + int(text[3:5])))  #470 (line in Coconut source)
        if "Z" in fields:  #472 (line in Coconut source)
            name = fields["Z"]  #473 (line in Coconut source)
            return utc if name.upper() in ("UTC", "Z") else next(  #474 (line in Coconut source)
                (tz for tz in locale.knownTimeZones if tz.timeZoneName == name), None)  #475 (line in Coconut source)
        return None  #477 (line in Coconut source)


else:  #465 (line in Coconut source)
    @_coconut_tco  #465 (line in Coconut source)
    @_coconut_match_params('0 fields, locale', {"fields": 'T.Dict[str, str]', "locale": 'TimeLocale', "return": '_coconut.typing.Optional[TimeZone]'})  #466 (line in Coconut source)
    def _zone(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #465 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #465 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #465 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #465 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #465 (line in Coconut source)
        if not _coconut_match_check_4:  #467 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("fields" not in _coconut_match_kwargs):  #467 (line in Coconut source)
                _coconut_match_set_name_fields = _coconut_match_args[0]  #467 (line in Coconut source)
                if not _coconut_match_kwargs:  #467 (line in Coconut source)
                    _coconut_match_check_4 = True  #467 (line in Coconut source)
            if _coconut_match_check_4:  #467 (line in Coconut source)
                fields = _coconut_match_set_name_fields  #467 (line in Coconut source)
                if "z" in fields or ("Z" in fields and fields["Z"][0] in "+-"):  #467 (line in Coconut source)

                    text = (fields.get("z") or fields["Z"]).replace(":", "")  #468 (line in Coconut source)
                    return _coconut_tail_call_of(minutesToTimeZone)(  #469 (line in Coconut source)
                        (-1 if text[0] == "-" else 1) * (int(text[1:3]) * 60 + int(text[3:5])))  #470 (line in Coconut source)
                else:  #467 (line in Coconut source)
                    _coconut_match_check_4 = False  #467 (line in Coconut source)

        if not _coconut_match_check_4:  #472 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #472 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("fields" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("locale" in _coconut_match_kwargs)):  #472 (line in Coconut source)
                _coconut_match_temp_43 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("fields")  #472 (line in Coconut source)
                _coconut_match_temp_44 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("locale")  #472 (line in Coconut source)
                _coconut_match_set_name_fields = _coconut_match_temp_43  #472 (line in Coconut source)
                _coconut_match_set_name_locale = _coconut_match_temp_44  #472 (line in Coconut source)
                if not _coconut_match_kwargs:  #472 (line in Coconut source)
                    _coconut_match_check_4 = True  #472 (line in Coconut source)
            if _coconut_match_check_4:  #472 (line in Coconut source)
                fields = _coconut_match_set_name_fields  #472 (line in Coconut source)
                locale = _coconut_match_set_name_locale  #472 (line in Coconut source)
                if "Z" in fields:  #472 (line in Coconut source)

                    name = fields["Z"]  #473 (line in Coconut source)
                    return utc if name.upper() in ("UTC", "Z") else next(  #474 (line in Coconut source)
                        (tz for tz in locale.knownTimeZones if tz.timeZoneName == name), None)  #475 (line in Coconut source)
                else:  #472 (line in Coconut source)
                    _coconut_match_check_4 = False  #472 (line in Coconut source)

        if not _coconut_match_check_4:  #477 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #477 (line in Coconut source)
            if _coconut_match_args_len == 2:  #477 (line in Coconut source)
                if not _coconut_match_kwargs:  #477 (line in Coconut source)
                    _coconut_match_check_4 = True  #477 (line in Coconut source)
            if _coconut_match_check_4:  #477 (line in Coconut source)

                return None  #477 (line in Coconut source)



        if _coconut_match_check_4 is False:  #465 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _zone:', _coconut_match_args, _coconut_match_kwargs)  #465 (line in Coconut source)




if TYPE_CHECKING:  #480 (line in Coconut source)
    def _year(fields: T.Dict[str, str]) -> int:  #480 (line in Coconut source)

        if "Y" in fields:  #482 (line in Coconut source)
            return int(fields["Y"])  #482 (line in Coconut source)
        if "y" in fields:  #483 (line in Coconut source)
            return int(fields.get("C", "19" if int(fields["y"]) >= 69 else "20")) * 100 + int(  #483 (line in Coconut source)
                fields["y"])  #484 (line in Coconut source)
        if "C" in fields:  #486 (line in Coconut source)
            return int(fields["C"]) * 100  #486 (line in Coconut source)
        return 1970  #487 (line in Coconut source)


else:  #480 (line in Coconut source)
    @_coconut_match_params('0 fields', {"fields": 'T.Dict[str, str]', "return": 'int'})  #480 (line in Coconut source)
    def _year(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #480 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #480 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #480 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #480 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #480 (line in Coconut source)
        if not _coconut_match_check_5:  #482 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #482 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("fields" in _coconut_match_kwargs)):  #482 (line in Coconut source)
                _coconut_match_temp_45 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("fields")  #482 (line in Coconut source)
                _coconut_match_set_name_fields = _coconut_match_temp_45  #482 (line in Coconut source)
                if not _coconut_match_kwargs:  #482 (line in Coconut source)
                    _coconut_match_check_5 = True  #482 (line in Coconut source)
            if _coconut_match_check_5:  #482 (line in Coconut source)
                fields = _coconut_match_set_name_fields  #482 (line in Coconut source)
                if "Y" in fields:  #482 (line in Coconut source)

                    return int(fields["Y"])  #482 (line in Coconut source)
                else:  #482 (line in Coconut source)
                    _coconut_match_check_5 = False  #482 (line in Coconut source)

        if not _coconut_match_check_5:  #483 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #483 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("fields" in _coconut_match_kwargs)):  #483 (line in Coconut source)
                _coconut_match_temp_46 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("fields")  #483 (line in Coconut source)
                _coconut_match_set_name_fields = _coconut_match_temp_46  #483 (line in Coconut source)
                if not _coconut_match_kwargs:  #483 (line in Coconut source)
                    _coconut_match_check_5 = True  #483 (line in Coconut source)
            if _coconut_match_check_5:  #483 (line in Coconut source)
                fields = _coconut_match_set_name_fields  #483 (line in Coconut source)
                if "y" in fields:  #483 (line in Coconut source)

                    return int(fields.get("C", "19" if int(fields["y"]) >= 69 else "20")) * 100 + int(  #483 (line in Coconut source)
                        fields["y"])  #484 (line in Coconut source)
                else:  #483 (line in Coconut source)
                    _coconut_match_check_5 = False  #483 (line in Coconut source)

        if not _coconut_match_check_5:  #486 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #486 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("fields" in _coconut_match_kwargs)):  #486 (line in Coconut source)
                _coconut_match_temp_47 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("fields")  #486 (line in Coconut source)
                _coconut_match_set_name_fields = _coconut_match_temp_47  #486 (line in Coconut source)
                if not _coconut_match_kwargs:  #486 (line in Coconut source)
                    _coconut_match_check_5 = True  #486 (line in Coconut source)
            if _coconut_match_check_5:  #486 (line in Coconut source)
                fields = _coconut_match_set_name_fields  #486 (line in Coconut source)
                if "C" in fields:  #486 (line in Coconut source)

                    return int(fields["C"]) * 100  #486 (line in Coconut source)
                else:  #486 (line in Coconut source)
                    _coconut_match_check_5 = False  #486 (line in Coconut source)

        if not _coconut_match_check_5:  #487 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #487 (line in Coconut source)
            if _coconut_match_args_len == 1:  #487 (line in Coconut source)
                if not _coconut_match_kwargs:  #487 (line in Coconut source)
                    _coconut_match_check_5 = True  #487 (line in Coconut source)
            if _coconut_match_check_5:  #487 (line in Coconut source)

                return 1970  #487 (line in Coconut source)



        if _coconut_match_check_5 is False:  #480 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _year:', _coconut_match_args, _coconut_match_kwargs)  #480 (line in Coconut source)




if TYPE_CHECKING:  #490 (line in Coconut source)
    @_coconut_tco  #490 (line in Coconut source)
    def _day(fields: T.Dict[str, str], locale: TimeLocale) -> Maybe:  #490 (line in Coconut source)

        if "G" in fields or "V" in fields:  #492 (line in Coconut source)
            year = (  #493 (line in Coconut source)
                int(fields["G"])  #494 (line in Coconut source)
                if "G" in fields  #495 (line in Coconut source)
                else int(  #496 (line in Coconut source)
                    fields.get("f", "19" if int(fields.get("g", "70")) >= 69 else "20")  #497 (line in Coconut source)
                ) * 100  #498 (line in Coconut source)
                + int(fields.get("g", "70")))  #499 (line in Coconut source)
            return Just(fromWeekDate(year, int(fields.get("V", "1")), int(fields.get("u", "1"))))  #501 (line in Coconut source)
        if "j" in fields:  #502 (line in Coconut source)
            return fromOrdinalDateValid(  #502 (line in Coconut source)
                _year(fields), int(fields["j"]))  #503 (line in Coconut source)
        month = (  #506 (line in Coconut source)
            _index_of(fields["B"], [n for n, _ in locale.months]) + 1 if "B" in fields  #507 (line in Coconut source)
            else _index_of(  #508 (line in Coconut source)
                _lookup(fields, "b", "h") or "", [a for _, a in locale.months]  #509 (line in Coconut source)
            ) + 1 if "b" in fields or "h" in fields  #510 (line in Coconut source)
            else int(fields.get("m", "1")))  #511 (line in Coconut source)
        return fromGregorianValid(_year(fields), month, int(_lookup(fields, "d", "e") or "1"))  #513 (line in Coconut source)


else:  #490 (line in Coconut source)
    @_coconut_tco  #490 (line in Coconut source)
    @_coconut_match_params('0 fields, locale', {"fields": 'T.Dict[str, str]', "locale": 'TimeLocale', "return": 'Maybe'})  #491 (line in Coconut source)
    def _day(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #490 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #490 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #490 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #490 (line in Coconut source)
        if not _coconut_match_check_6:  #492 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("fields" not in _coconut_match_kwargs):  #492 (line in Coconut source)
                _coconut_match_set_name_fields = _coconut_match_args[0]  #492 (line in Coconut source)
                if not _coconut_match_kwargs:  #492 (line in Coconut source)
                    _coconut_match_check_6 = True  #492 (line in Coconut source)
            if _coconut_match_check_6:  #492 (line in Coconut source)
                fields = _coconut_match_set_name_fields  #492 (line in Coconut source)
                if "G" in fields or "V" in fields:  #492 (line in Coconut source)

                    year = (  #493 (line in Coconut source)
                        int(fields["G"])  #494 (line in Coconut source)
                        if "G" in fields  #495 (line in Coconut source)
                        else int(  #496 (line in Coconut source)
                            fields.get("f", "19" if int(fields.get("g", "70")) >= 69 else "20")  #497 (line in Coconut source)
                        ) * 100  #498 (line in Coconut source)
                        + int(fields.get("g", "70")))  #499 (line in Coconut source)
                    return _coconut_tail_call_of(Just)(fromWeekDate(year, int(fields.get("V", "1")), int(fields.get("u", "1"))))  #501 (line in Coconut source)
                else:  #492 (line in Coconut source)
                    _coconut_match_check_6 = False  #492 (line in Coconut source)

        if not _coconut_match_check_6:  #502 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("fields" not in _coconut_match_kwargs):  #502 (line in Coconut source)
                _coconut_match_set_name_fields = _coconut_match_args[0]  #502 (line in Coconut source)
                if not _coconut_match_kwargs:  #502 (line in Coconut source)
                    _coconut_match_check_6 = True  #502 (line in Coconut source)
            if _coconut_match_check_6:  #502 (line in Coconut source)
                fields = _coconut_match_set_name_fields  #502 (line in Coconut source)
                if "j" in fields:  #502 (line in Coconut source)

                    return _coconut_tail_call_of(fromOrdinalDateValid)(  #502 (line in Coconut source)
                        _year(fields), int(fields["j"]))  #503 (line in Coconut source)
                else:  #502 (line in Coconut source)
                    _coconut_match_check_6 = False  #502 (line in Coconut source)

        if not _coconut_match_check_6:  #505 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("fields" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("locale" in _coconut_match_kwargs)):  #505 (line in Coconut source)
                _coconut_match_temp_48 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("fields")  #505 (line in Coconut source)
                _coconut_match_temp_49 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("locale")  #505 (line in Coconut source)
                _coconut_match_set_name_fields = _coconut_match_temp_48  #505 (line in Coconut source)
                _coconut_match_set_name_locale = _coconut_match_temp_49  #505 (line in Coconut source)
                if not _coconut_match_kwargs:  #505 (line in Coconut source)
                    _coconut_match_check_6 = True  #505 (line in Coconut source)
            if _coconut_match_check_6:  #505 (line in Coconut source)
                fields = _coconut_match_set_name_fields  #505 (line in Coconut source)
                locale = _coconut_match_set_name_locale  #505 (line in Coconut source)

                month = (  #506 (line in Coconut source)
                    _index_of(fields["B"], [n for n, _ in locale.months]) + 1 if "B" in fields  #507 (line in Coconut source)
                    else _index_of(  #508 (line in Coconut source)
                        _lookup(fields, "b", "h") or "", [a for _, a in locale.months]  #509 (line in Coconut source)
                    ) + 1 if "b" in fields or "h" in fields  #510 (line in Coconut source)
                    else int(fields.get("m", "1")))  #511 (line in Coconut source)
                return _coconut_tail_call_of(fromGregorianValid)(_year(fields), month, int(_lookup(fields, "d", "e") or "1"))  #513 (line in Coconut source)



        if _coconut_match_check_6 is False:  #490 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _day:', _coconut_match_args, _coconut_match_kwargs)  #490 (line in Coconut source)




def _seconds(fields: T.Dict[str, str]) -> _Fraction:  #516 (line in Coconut source)
    _coconut_where_digits_0 = fields["q"] if "q" in fields else fields.get("Q", "").lstrip(".")  #518 (line in Coconut source)
    _coconut_where_fraction_0 = (  #519 (line in Coconut source)
        _Fraction(int(_coconut_where_digits_0[:12].ljust(12, "0")), _PICO) if _coconut_where_digits_0 else _Fraction(0))  #520 (line in Coconut source)


    return _Fraction(int(fields.get("S", "0"))) + _coconut_where_fraction_0  #517 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_seconds)  #516 (line in Coconut source)


if TYPE_CHECKING:  #524 (line in Coconut source)
    @_coconut_tco  #524 (line in Coconut source)
    def _time_of_day(fields: T.Dict[str, str], locale: TimeLocale) -> Maybe:  #524 (line in Coconut source)

        if "p" in fields or "P" in fields:  #526 (line in Coconut source)
            pm = _index_of(_lookup(fields, "p", "P") or "", locale.amPm) == 1  #527 (line in Coconut source)
            hour12 = int(_lookup(fields, "I", "l", "H", "k") or "12")  #528 (line in Coconut source)
            return _valid_time_of_day(  #529 (line in Coconut source)
                hour12 % 12 + (12 if pm else 0), int(fields.get("M", "0")), _seconds(fields)  #530 (line in Coconut source)
                ) if 1 <= hour12 <= 12 else nothing  #531 (line in Coconut source)
        return _valid_time_of_day(  #532 (line in Coconut source)
            int(_lookup(fields, "H", "k", "I", "l") or "0"),  #533 (line in Coconut source)
            int(fields.get("M", "0")),  #534 (line in Coconut source)
            _seconds(fields))  #535 (line in Coconut source)


else:  #524 (line in Coconut source)
    @_coconut_tco  #524 (line in Coconut source)
    @_coconut_match_params('0 fields, locale', {"fields": 'T.Dict[str, str]', "locale": 'TimeLocale', "return": 'Maybe'})  #525 (line in Coconut source)
    def _time_of_day(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #524 (line in Coconut source)

        _coconut_match_check_7 = False  # type: _coconut.bool  #524 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #524 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #524 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #524 (line in Coconut source)
        if not _coconut_match_check_7:  #526 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #526 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("fields" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("locale" in _coconut_match_kwargs)):  #526 (line in Coconut source)
                _coconut_match_temp_50 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("fields")  #526 (line in Coconut source)
                _coconut_match_temp_51 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("locale")  #526 (line in Coconut source)
                _coconut_match_set_name_fields = _coconut_match_temp_50  #526 (line in Coconut source)
                _coconut_match_set_name_locale = _coconut_match_temp_51  #526 (line in Coconut source)
                if not _coconut_match_kwargs:  #526 (line in Coconut source)
                    _coconut_match_check_7 = True  #526 (line in Coconut source)
            if _coconut_match_check_7:  #526 (line in Coconut source)
                fields = _coconut_match_set_name_fields  #526 (line in Coconut source)
                locale = _coconut_match_set_name_locale  #526 (line in Coconut source)
                if "p" in fields or "P" in fields:  #526 (line in Coconut source)

                    pm = _index_of(_lookup(fields, "p", "P") or "", locale.amPm) == 1  #527 (line in Coconut source)
                    hour12 = int(_lookup(fields, "I", "l", "H", "k") or "12")  #528 (line in Coconut source)
                    if 1 <= hour12 <= 12:  #531 (line in Coconut source)
                        return _coconut_tail_call_of(_valid_time_of_day)(  #529 (line in Coconut source)
                            hour12 % 12 + (12 if pm else 0), int(fields.get("M", "0")), _seconds(fields))  #530 (line in Coconut source)
                    return nothing  #531 (line in Coconut source)
                else:  #526 (line in Coconut source)
                    _coconut_match_check_7 = False  #526 (line in Coconut source)

        if not _coconut_match_check_7:  #532 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #532 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("fields" not in _coconut_match_kwargs):  #532 (line in Coconut source)
                _coconut_match_set_name_fields = _coconut_match_args[0]  #532 (line in Coconut source)
                if not _coconut_match_kwargs:  #532 (line in Coconut source)
                    _coconut_match_check_7 = True  #532 (line in Coconut source)
            if _coconut_match_check_7:  #532 (line in Coconut source)
                fields = _coconut_match_set_name_fields  #532 (line in Coconut source)

                return _coconut_tail_call_of(_valid_time_of_day)(  #532 (line in Coconut source)
                    int(_lookup(fields, "H", "k", "I", "l") or "0"),  #533 (line in Coconut source)
                    int(fields.get("M", "0")),  #534 (line in Coconut source)
                    _seconds(fields))  #535 (line in Coconut source)



        if _coconut_match_check_7 is False:  #524 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _time_of_day:', _coconut_match_args, _coconut_match_kwargs)  #524 (line in Coconut source)




@_coconut_tco  #539 (line in Coconut source)
def _valid_time_of_day(h: int, m: int, s: _Fraction) -> Maybe:  #539 (line in Coconut source)
    if 0 <= h <= 23 and 0 <= m <= 59 and 0 <= s < 61:  #542 (line in Coconut source)
        return _coconut_tail_call_of(Just)(  #540 (line in Coconut source)
            TimeOfDay(h, m, s if s.denominator != 1 else int(s)))  #541 (line in Coconut source)
    return nothing  #542 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_valid_time_of_day)  #539 (line in Coconut source)


@_coconut_tco  #545 (line in Coconut source)
def _local_time(fields: T.Dict[str, str], locale: TimeLocale) -> Maybe:  #545 (line in Coconut source)
    return _coconut_tail_call_of((bind))(_day(fields, locale),  #546 (line in Coconut source)
        (lambda day: (fmap)(_coconut_partial(LocalTime, day), _time_of_day(fields, locale))))  #547 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_local_time)  #545 (line in Coconut source)


if TYPE_CHECKING:  #551 (line in Coconut source)
    @_coconut_tco  #551 (line in Coconut source)
    def _build(tp: T.Any, fields: T.Dict[str, str], locale: TimeLocale) -> Maybe:  #551 (line in Coconut source)
        """The value of type tp that the parsed fields describe, or Nothing."""  #551 (line in Coconut source)

        _coconut_case_item_4 = tp  #554 (line in Coconut source)
        if _coconut.bool():  #554 (line in Coconut source)
            return _day(fields, locale)  #554 (line in Coconut source)
        _coconut_case_item_5 = tp  #555 (line in Coconut source)
        if _coconut.bool():  #555 (line in Coconut source)
            return _time_of_day(fields, locale)  #555 (line in Coconut source)
        _coconut_case_item_6 = tp  #556 (line in Coconut source)
        if _coconut.bool():  #556 (line in Coconut source)
            return _local_time(fields, locale)  #556 (line in Coconut source)
        _coconut_case_item_7 = tp  #557 (line in Coconut source)
        if _coconut.bool():  #557 (line in Coconut source)
            _coconut_case_zone_0 = _zone(fields, locale)  #558 (line in Coconut source)
            return Just(_coconut_case_zone_0) if _coconut_case_zone_0 is not None else nothing  #559 (line in Coconut source)
        _coconut_case_item_8 = tp  # type: ignore  #560 (line in Coconut source)
        if _coconut.bool():  # type: ignore  #560 (line in Coconut source)
            return (Just(posixSecondsToUTCTime(int(fields["s"]) + _seconds({"Q": fields["Q"]} if "Q" in fields else {}))) if "s" in fields else (fmap)(lambda zt: localTimeToUTC(zt.zonedTimeZone, zt.zonedTimeToLocalTime), _build(ZonedTime, fields, locale)))  # type: ignore  #560 (line in Coconut source)
        _coconut_case_item_9 = tp  #568 (line in Coconut source)
        if _coconut.bool():  #568 (line in Coconut source)
            _coconut_case_zone_1 = _zone(fields, locale)  #569 (line in Coconut source)
            return nothing if _coconut_case_zone_1 is None and ("Z" in fields or "z" in fields) else (fmap)(  #570 (line in Coconut source)
                lambda lt: ZonedTime(lt, _coconut_case_zone_1 or utc),  #571 (line in Coconut source)
                _local_time(fields, locale))  #570 (line in Coconut source)
        raise TypeError(f"parseTimeM: can't parse a {tp!r}")  #574 (line in Coconut source)


else:  #551 (line in Coconut source)
    @_coconut_tco  #551 (line in Coconut source)
    @_coconut_match_params('0 tp, fields, locale', {"tp": 'T.Any', "fields": 'T.Dict[str, str]', "locale": 'TimeLocale', "return": 'Maybe'})  #552 (line in Coconut source)
    def _build(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #551 (line in Coconut source)
        """The value of type tp that the parsed fields describe, or Nothing."""  #551 (line in Coconut source)

        _coconut_match_check_8 = False  # type: _coconut.bool  #551 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #551 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #551 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #551 (line in Coconut source)
        if not _coconut_match_check_8:  #554 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #554 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("fields" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("locale" in _coconut_match_kwargs)):  #554 (line in Coconut source)
                if _coconut_match_args[0] == Day:  #554 (line in Coconut source)
                    _coconut_match_temp_52 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("fields")  #554 (line in Coconut source)
                    _coconut_match_temp_53 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("locale")  #554 (line in Coconut source)
                    _coconut_match_set_name_fields = _coconut_match_temp_52  #554 (line in Coconut source)
                    _coconut_match_set_name_locale = _coconut_match_temp_53  #554 (line in Coconut source)
                    if not _coconut_match_kwargs:  #554 (line in Coconut source)
                        _coconut_match_check_8 = True  #554 (line in Coconut source)
            if _coconut_match_check_8:  #554 (line in Coconut source)
                fields = _coconut_match_set_name_fields  #554 (line in Coconut source)
                locale = _coconut_match_set_name_locale  #554 (line in Coconut source)

                return _coconut_tail_call_of(_day)(fields, locale)  #554 (line in Coconut source)

        if not _coconut_match_check_8:  #555 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #555 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("fields" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("locale" in _coconut_match_kwargs)):  #555 (line in Coconut source)
                if _coconut_match_args[0] == TimeOfDay:  #555 (line in Coconut source)
                    _coconut_match_temp_54 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("fields")  #555 (line in Coconut source)
                    _coconut_match_temp_55 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("locale")  #555 (line in Coconut source)
                    _coconut_match_set_name_fields = _coconut_match_temp_54  #555 (line in Coconut source)
                    _coconut_match_set_name_locale = _coconut_match_temp_55  #555 (line in Coconut source)
                    if not _coconut_match_kwargs:  #555 (line in Coconut source)
                        _coconut_match_check_8 = True  #555 (line in Coconut source)
            if _coconut_match_check_8:  #555 (line in Coconut source)
                fields = _coconut_match_set_name_fields  #555 (line in Coconut source)
                locale = _coconut_match_set_name_locale  #555 (line in Coconut source)

                return _coconut_tail_call_of(_time_of_day)(fields, locale)  #555 (line in Coconut source)

        if not _coconut_match_check_8:  #556 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #556 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("fields" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("locale" in _coconut_match_kwargs)):  #556 (line in Coconut source)
                if _coconut_match_args[0] == LocalTime:  #556 (line in Coconut source)
                    _coconut_match_temp_56 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("fields")  #556 (line in Coconut source)
                    _coconut_match_temp_57 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("locale")  #556 (line in Coconut source)
                    _coconut_match_set_name_fields = _coconut_match_temp_56  #556 (line in Coconut source)
                    _coconut_match_set_name_locale = _coconut_match_temp_57  #556 (line in Coconut source)
                    if not _coconut_match_kwargs:  #556 (line in Coconut source)
                        _coconut_match_check_8 = True  #556 (line in Coconut source)
            if _coconut_match_check_8:  #556 (line in Coconut source)
                fields = _coconut_match_set_name_fields  #556 (line in Coconut source)
                locale = _coconut_match_set_name_locale  #556 (line in Coconut source)

                return _coconut_tail_call_of(_local_time)(fields, locale)  #556 (line in Coconut source)

        if not _coconut_match_check_8:  #557 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #557 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("fields" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("locale" in _coconut_match_kwargs)):  #557 (line in Coconut source)
                if _coconut_match_args[0] == TimeZone:  #557 (line in Coconut source)
                    _coconut_match_temp_58 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("fields")  #557 (line in Coconut source)
                    _coconut_match_temp_59 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("locale")  #557 (line in Coconut source)
                    _coconut_match_set_name_fields = _coconut_match_temp_58  #557 (line in Coconut source)
                    _coconut_match_set_name_locale = _coconut_match_temp_59  #557 (line in Coconut source)
                    if not _coconut_match_kwargs:  #557 (line in Coconut source)
                        _coconut_match_check_8 = True  #557 (line in Coconut source)
            if _coconut_match_check_8:  #557 (line in Coconut source)
                fields = _coconut_match_set_name_fields  #557 (line in Coconut source)
                locale = _coconut_match_set_name_locale  #557 (line in Coconut source)

                zone = _zone(fields, locale)  #558 (line in Coconut source)
                if zone is not None:  #559 (line in Coconut source)
                    return _coconut_tail_call_of(Just)(zone)  #559 (line in Coconut source)
                return nothing  #559 (line in Coconut source)

        if not _coconut_match_check_8:  # type: ignore  #560 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  # type: ignore  #560 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("fields" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("locale" in _coconut_match_kwargs)):  # type: ignore  #560 (line in Coconut source)
                if _coconut_match_args[0] == UTCTime:  # type: ignore  #560 (line in Coconut source)
                    _coconut_match_temp_60 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("fields")  # type: ignore  #560 (line in Coconut source)
                    _coconut_match_temp_61 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("locale")  # type: ignore  #560 (line in Coconut source)
                    _coconut_match_set_name_fields = _coconut_match_temp_60  # type: ignore  #560 (line in Coconut source)
                    _coconut_match_set_name_locale = _coconut_match_temp_61  # type: ignore  #560 (line in Coconut source)
                    if not _coconut_match_kwargs:  # type: ignore  #560 (line in Coconut source)
                        _coconut_match_check_8 = True  # type: ignore  #560 (line in Coconut source)
            if _coconut_match_check_8:  # type: ignore  #560 (line in Coconut source)
                fields = _coconut_match_set_name_fields  # type: ignore  #560 (line in Coconut source)
                locale = _coconut_match_set_name_locale  # type: ignore  #560 (line in Coconut source)

                if "s" in fields:  # type: ignore  #560 (line in Coconut source)
                    return _coconut_tail_call_of(Just)(posixSecondsToUTCTime(int(fields["s"]) + _seconds({"Q": fields["Q"]} if "Q" in fields else {})))  # type: ignore  #560 (line in Coconut source)
                return (fmap)(lambda zt: localTimeToUTC(zt.zonedTimeZone, zt.zonedTimeToLocalTime), _build(ZonedTime, fields, locale))  # type: ignore  #560 (line in Coconut source)

        if not _coconut_match_check_8:  #568 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #568 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("fields" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("locale" in _coconut_match_kwargs)):  #568 (line in Coconut source)
                if _coconut_match_args[0] == ZonedTime:  #568 (line in Coconut source)
                    _coconut_match_temp_62 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("fields")  #568 (line in Coconut source)
                    _coconut_match_temp_63 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("locale")  #568 (line in Coconut source)
                    _coconut_match_set_name_fields = _coconut_match_temp_62  #568 (line in Coconut source)
                    _coconut_match_set_name_locale = _coconut_match_temp_63  #568 (line in Coconut source)
                    if not _coconut_match_kwargs:  #568 (line in Coconut source)
                        _coconut_match_check_8 = True  #568 (line in Coconut source)
            if _coconut_match_check_8:  #568 (line in Coconut source)
                fields = _coconut_match_set_name_fields  #568 (line in Coconut source)
                locale = _coconut_match_set_name_locale  #568 (line in Coconut source)

                zone = _zone(fields, locale)  #569 (line in Coconut source)
                return nothing if zone is None and ("Z" in fields or "z" in fields) else (fmap)(  #570 (line in Coconut source)
                    lambda lt: ZonedTime(lt, zone or utc),  #571 (line in Coconut source)
                    _local_time(fields, locale))  #570 (line in Coconut source)

        if not _coconut_match_check_8:  #573 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #573 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("tp" not in _coconut_match_kwargs):  #573 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_args[0]  #573 (line in Coconut source)
                if not _coconut_match_kwargs:  #573 (line in Coconut source)
                    _coconut_match_check_8 = True  #573 (line in Coconut source)
            if _coconut_match_check_8:  #573 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #573 (line in Coconut source)

                raise TypeError(f"parseTimeM: can't parse a {tp!r}")  #574 (line in Coconut source)



        if _coconut_match_check_8 is False:  #551 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _build:', _coconut_match_args, _coconut_match_kwargs)  #551 (line in Coconut source)




@_coconut_tco  #577 (line in Coconut source)
def _fields(  #577 (line in Coconut source)
    accept_ws: bool,  #578 (line in Coconut source)
    locale: TimeLocale,  #579 (line in Coconut source)
    fmt: str,  #580 (line in Coconut source)
    s: str  #581 (line in Coconut source)
    ) -> Maybe[T.Dict[str, str]]:  #582 (line in Coconut source)
    """The text that each specifier in fmt parsed."""  #583 (line in Coconut source)
    regex, letters = _format_re(locale, fmt)  #584 (line in Coconut source)
    found = _re.fullmatch(  #585 (line in Coconut source)
        (r"\s*" if accept_ws else "") + regex + (r"\s*" if accept_ws else ""),  #586 (line in Coconut source)
        s,  #587 (line in Coconut source)
        _re.IGNORECASE)  #588 (line in Coconut source)
    if found is not None:  #592 (line in Coconut source)
        return _coconut_tail_call_of(Just)({c: text.strip() for c, text in zip(letters, found.groups())})  #591 (line in Coconut source)
    return nothing  #593 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fields)  #577 (line in Coconut source)


@_coconut_tco  #597 (line in Coconut source)
def _parse(tp: T.Any, accept_ws: bool, locale: TimeLocale, pairs: _coconut.typing.Iterable[(_coconut.typing.Tuple[str, str])]) -> Maybe:  #597 (line in Coconut source)
    """What all the formats and the strings they parse describe together."""  #598 (line in Coconut source)
    return _coconut_tail_call_of((bind))(_coconut_lambda_partial(traverse, lambda pair: _fields(accept_ws, locale, *pair))(list(pairs)),  #599 (line in Coconut source)
        (lambda found: _build(  #600 (line in Coconut source)
            unalias(tp), dict(flatten((fields.items() for fields in found))), locale)))  #601 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse)  #597 (line in Coconut source)


@_coconut_tco  #606 (line in Coconut source)
def parseTimeM(  #606 (line in Coconut source)
    tp: T.Any,  #607 (line in Coconut source)
    accept_ws: bool,  #608 (line in Coconut source)
    locale: TimeLocale,  #609 (line in Coconut source)
    fmt: str,  #610 (line in Coconut source)
    s: str  #611 (line in Coconut source)
    ) -> T.Any:  #612 (line in Coconut source)
    """
    parseTimeM :: (MonadFail m, ParseTime t) => Bool -> TimeLocale -> String -> String -> m t
    -- parses s with fmt as a tp (Day, TimeOfDay, LocalTime, TimeZone,
    --  ZonedTime, or UTCTime), giving pure(value) or fail(message); with
    --  accept_ws, s can have leading and trailing whitespace
    """  #618 (line in Coconut source)
    result = _parse(tp, accept_ws, locale, [(fmt, s),])  #619 (line in Coconut source)
    if (isinstance)(result, Just):  #622 (line in Coconut source)
        return _coconut_tail_call_of(pure)(result.x)  #621 (line in Coconut source)
    return _coconut_tail_call_of(fail)(f"parseTimeM: no parse of {s!r}")  #623 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseTimeM)  #606 (line in Coconut source)


@_coconut_tco  #627 (line in Coconut source)
def parseTimeOrError(  #627 (line in Coconut source)
    tp: T.Any,  #628 (line in Coconut source)
    accept_ws: bool,  #629 (line in Coconut source)
    locale: TimeLocale,  #630 (line in Coconut source)
    fmt: str,  #631 (line in Coconut source)
    s: str  #632 (line in Coconut source)
    ) -> T.Any:  #633 (line in Coconut source)
    """
    parseTimeOrError :: ParseTime t => Bool -> TimeLocale -> String -> String -> t
    -- parseTimeM, raising ValueError when s doesn't parse
    """  #637 (line in Coconut source)
    result = _parse(tp, accept_ws, locale, [(fmt, s),])  #638 (line in Coconut source)
    if (isinstance)(result, Just):  #639 (line in Coconut source)
        return result.x  #639 (line in Coconut source)
    return _coconut_tail_call_of(_no_parse)(s)  #639 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseTimeOrError)  #627 (line in Coconut source)


def _no_parse(s: str) -> T.NoReturn:  #642 (line in Coconut source)
    raise ValueError(f"parseTimeOrError: no parse of {s!r}")  #643 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_no_parse)  #642 (line in Coconut source)


@_coconut_tco  #646 (line in Coconut source)
def parseTimeMultipleM(tp: T.Any, accept_ws: bool, locale: TimeLocale, pairs: _coconut.typing.Iterable[(_coconut.typing.Tuple[str, str])]) -> T.Any:  #646 (line in Coconut source)
    """
    parseTimeMultipleM :: (MonadFail m, ParseTime t) => Bool -> TimeLocale -> [(String, String)] -> m t
    -- parses several (format, input) pairs that each give part of the time
    """  #650 (line in Coconut source)
    result = _parse(tp, accept_ws, locale, pairs)  #651 (line in Coconut source)
    if (isinstance)(result, Just):  #652 (line in Coconut source)
        return _coconut_tail_call_of(pure)(result.x)  #652 (line in Coconut source)
    return _coconut_tail_call_of(fail)("parseTimeMultipleM: no parse")  #652 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseTimeMultipleM)  #646 (line in Coconut source)


def readSTime(tp: T.Any, accept_ws: bool, locale: TimeLocale, fmt: str, s: str) -> T.List[(_coconut.typing.Tuple[T.Any, str])]:  #655 (line in Coconut source)
    """
    readSTime :: ParseTime t => Bool -> TimeLocale -> String -> ReadS t
    -- parses the start of s (with leading whitespace, if accept_ws), giving
    --  each result with what's left
    """  #660 (line in Coconut source)
    start = len(s) - len(s.lstrip()) if accept_ws else 0  #661 (line in Coconut source)
    results = [  #662 (line in Coconut source)
        (_parse(tp, False, locale, [(fmt, s[start:end]),]), s[end:])  #663 (line in Coconut source)
        for end in range(start, len(s) + 1)]  #664 (line in Coconut source)
    return [(r.x, rest) for r, rest in results if (isinstance)(r, Just)]  #666 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readSTime)  #655 (line in Coconut source)


@_coconut_tco  #669 (line in Coconut source)
def readPTime(tp: T.Any, accept_ws: bool, locale: TimeLocale, fmt: str) -> ReadP:  #669 (line in Coconut source)
    """
    readPTime :: ParseTime t => Bool -> TimeLocale -> String -> ReadP t
    """  #672 (line in Coconut source)
    return _coconut_tail_call_of(readS_to_P)(_coconut_partial(readSTime, tp, accept_ws, locale, fmt))  #673 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readPTime)  #669 (line in Coconut source)


def iso8601DateFormat(time_format: Maybe[str]) -> str:  #676 (line in Coconut source)
    """
    iso8601DateFormat :: Maybe String -> String
    -- %Y-%m-%d, and T and time_format if there is one
    """  #680 (line in Coconut source)
    return "%Y-%m-%d" + maybe("", (_coconut_left_section(_coconut.operator.add, "T")), time_format)  #681 (line in Coconut source)


#: rfc822DateFormat :: String
if not TYPE_CHECKING: _coconut_lazy_annotate_def(iso8601DateFormat)  #676 (line in Coconut source)


rfc822DateFormat: str = "%a, %_d %b %Y %H:%M:%S %Z"  #685 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #685 (line in Coconut source)


__all__ = [  #688 (line in Coconut source)
    "TimeLocale",  #689 (line in Coconut source)
    "defaultTimeLocale",  #690 (line in Coconut source)
    "formatTime",  #691 (line in Coconut source)
    "parseTimeM",  #692 (line in Coconut source)
    "parseTimeOrError",  #693 (line in Coconut source)
    "parseTimeMultipleM",  #694 (line in Coconut source)
    "readSTime",  #695 (line in Coconut source)
    "readPTime",  #696 (line in Coconut source)
    "iso8601DateFormat",  #697 (line in Coconut source)
    "rfc822DateFormat"]  #698 (line in Coconut source)
