#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x3cd3f7fa

# Compiled with Coconut version 3.4.0-post_dev34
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
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev34', '39', True)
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

defaultTimeLocale: TimeLocale = TimeLocale(  #95 (line in Coconut source)
    [(d, d[:3]) for d in ("Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday")], [  #96 (line in Coconut source)
        (m, m[:3])  #98 (line in Coconut source)
        for m in (  #99 (line in Coconut source)
            "January",  #100 (line in Coconut source)
            "February",  #101 (line in Coconut source)
            "March",  #102 (line in Coconut source)
            "April",  #103 (line in Coconut source)
            "May",  #104 (line in Coconut source)
            "June",  #105 (line in Coconut source)
            "July",  #106 (line in Coconut source)
            "August",  #107 (line in Coconut source)
            "September",  #108 (line in Coconut source)
            "October",  #109 (line in Coconut source)
            "November",  #110 (line in Coconut source)
            "December")],  #111 (line in Coconut source)
    ("AM", "PM"),  #114 (line in Coconut source)
    "%a %b %e %H:%M:%S %Z %Y",  #115 (line in Coconut source)
    "%m/%d/%y",  #116 (line in Coconut source)
    "%H:%M:%S",  #117 (line in Coconut source)
    "%I:%M:%S %p",  #118 (line in Coconut source)
    [TimeZone(-5 * 60, False, "EST"), TimeZone(-4 * 60, True, "EDT"), TimeZone(-6 * 60, False, "CST"), TimeZone(-5 * 60, True, "CDT"),  #119 (line in Coconut source)
     TimeZone(-7 * 60, False, "MST"),  #120 (line in Coconut source)
     TimeZone(-6 * 60, True, "MDT"),  #121 (line in Coconut source)
     TimeZone(-8 * 60, False, "PST"),  #122 (line in Coconut source)
     TimeZone(-7 * 60, True, "PDT"),  #123 (line in Coconut source)
     TimeZone(0, False, "UT"), TimeZone(0, False, "GMT")])  #124 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #95 (line in Coconut source)


# Formatting:


class _Parts(_coconut.typing.NamedTuple("_Parts", [("day_", '_coconut.typing.Optional[Day]'), ("tod_", '_coconut.typing.Optional[TimeOfDay]'), ("zone_", '_coconut.typing.Optional[TimeZone]'), ("posix_", '_coconut.typing.Optional[NominalDiffTime]')])):  #131 (line in Coconut source)
    """The parts of a time that the specifiers can show (a specifier for a part that's missing raises TypeError)."""  #132 (line in Coconut source)
    __slots__ = ()  #131 (line in Coconut source)
    _coconut_is_data = True  #131 (line in Coconut source)
    __match_args__ = ('day_', 'tod_', 'zone_', 'posix_')  #131 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #131 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #131 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #131 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #131 (line in Coconut source)
    def __eq__(self, other):  #131 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #131 (line in Coconut source)
    def __hash__(self):  #131 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #131 (line in Coconut source)
    if not TYPE_CHECKING:  #131 (line in Coconut source)
        day_: _coconut.typing.Optional[Day]  #131 (line in Coconut source)
        tod_: _coconut.typing.Optional[TimeOfDay]  #131 (line in Coconut source)
        zone_: _coconut.typing.Optional[TimeZone]  #131 (line in Coconut source)
        posix_: _coconut.typing.Optional[NominalDiffTime]  #131 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #131 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #131 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #131 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #131 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #131 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (day_, tod_, zone_, posix_,) = _coconut.data_field_getters(4)  #131 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #131 (line in Coconut source)

    @property  #133 (line in Coconut source)
    @_coconut_tco  #134 (line in Coconut source)
    def day(self) -> Day:  #134 (line in Coconut source)
        if self.day_ is not None:  #134 (line in Coconut source)
            return self.day_  #134 (line in Coconut source)
        return _coconut_tail_call_of(_missing)("day")  #134 (line in Coconut source)


    @property  #136 (line in Coconut source)
    @_coconut_tco  #137 (line in Coconut source)
    def tod(self) -> TimeOfDay:  #137 (line in Coconut source)
        if self.tod_ is not None:  #137 (line in Coconut source)
            return self.tod_  #137 (line in Coconut source)
        return _coconut_tail_call_of(_missing)("time of day")  #137 (line in Coconut source)


    @property  #139 (line in Coconut source)
    @_coconut_tco  #140 (line in Coconut source)
    def zone(self) -> TimeZone:  #140 (line in Coconut source)
        if self.zone_ is not None:  #140 (line in Coconut source)
            return self.zone_  #140 (line in Coconut source)
        return _coconut_tail_call_of(_missing)("time zone")  #140 (line in Coconut source)


    @property  #142 (line in Coconut source)
    @_coconut_tco  #143 (line in Coconut source)
    def posix(self) -> NominalDiffTime:  #143 (line in Coconut source)
        if self.posix_ is not None:  #143 (line in Coconut source)
            return self.posix_  #143 (line in Coconut source)
        return _coconut_tail_call_of(_missing)("POSIX time")  #143 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('day_', 'tod_', 'zone_', 'posix_'))  #143 (line in Coconut source)

def _missing(part: str) -> T.NoReturn:  #146 (line in Coconut source)
    raise TypeError(f"formatTime: the format needs a {part}, which the value doesn't have")  #147 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_missing)  #146 (line in Coconut source)


@_coconut_tco  #150 (line in Coconut source)
def _tod_of(t: _coconut.typing.Union[_datetime.time, _datetime.datetime]) -> TimeOfDay:  #150 (line in Coconut source)
    return _coconut_tail_call_of(TimeOfDay)(t.hour, t.minute, t.second + _Fraction(t.microsecond, 10**6))  #151 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_tod_of)  #150 (line in Coconut source)


@_coconut_tco  #154 (line in Coconut source)
def _local(t: _datetime.datetime) -> LocalTime:  #154 (line in Coconut source)
    return _coconut_tail_call_of(LocalTime)(fromGregorian(t.year, t.month, t.day), _tod_of(t))  #154 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_local)  #154 (line in Coconut source)


if TYPE_CHECKING:  #157 (line in Coconut source)
    @_coconut_tco  #157 (line in Coconut source)
    def _parts(t: T.Any) -> T.Any:  #157 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #157 (line in Coconut source)
else:  #157 (line in Coconut source)
    @_coconut_tco  #157 (line in Coconut source)
    @_coconut_match_params('0 t', {"t": 'T.Any', "return": 'T.Any'})  #158 (line in Coconut source)
    def _parts(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #157 (line in Coconut source)

        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #157 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #157 (line in Coconut source)
        while True:  #157 (line in Coconut source)
            _coconut_match_check_0 = False  # type: _coconut.bool  #157 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #157 (line in Coconut source)

            if TYPE_CHECKING:  #157 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #157 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #157 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #157 (line in Coconut source)
            if not _coconut_match_check_0:  #159 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #159 (line in Coconut source)
                if TYPE_CHECKING:  #159 (line in Coconut source)
                    _coconut_match_set_name_t = _coconut_sentinel  #159 (line in Coconut source)
                    t = _coconut_sentinel  #159 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("t" in _coconut_match_kwargs)):  #159 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("t")  #159 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_0, Month):  #159 (line in Coconut source)
                        _coconut_match_set_name_t = _coconut_match_temp_0  #159 (line in Coconut source)
                        if not _coconut_match_kwargs:  #159 (line in Coconut source)
                            _coconut_match_check_0 = True  #159 (line in Coconut source)
                if _coconut_match_check_0:  #159 (line in Coconut source)
                    t = _coconut_match_set_name_t  #159 (line in Coconut source)

                    return t  #159 (line in Coconut source)

            if not _coconut_match_check_0:  #160 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #160 (line in Coconut source)
                if TYPE_CHECKING:  #160 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #160 (line in Coconut source)
                    _coconut_match_set_name_t = _coconut_sentinel  #160 (line in Coconut source)
                    t = _coconut_sentinel  #160 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("t" in _coconut_match_kwargs)):  #160 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("t")  #160 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_1, (DiffTime, NominalDiffTime)):  #160 (line in Coconut source)
                        _coconut_match_set_name_t = _coconut_match_temp_1  #160 (line in Coconut source)
                        if not _coconut_match_kwargs:  #160 (line in Coconut source)
                            _coconut_match_check_0 = True  #160 (line in Coconut source)
                if _coconut_match_check_0:  #160 (line in Coconut source)
                    t = _coconut_match_set_name_t  #160 (line in Coconut source)

                    return _Duration(0, t.picoseconds)  #160 (line in Coconut source)

            if not _coconut_match_check_0:  #161 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #161 (line in Coconut source)
                if TYPE_CHECKING:  #161 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #161 (line in Coconut source)
                    _coconut_match_set_name_months = _coconut_sentinel  #161 (line in Coconut source)
                    _coconut_match_set_name_days = _coconut_sentinel  #161 (line in Coconut source)
                    months = _coconut_sentinel  #161 (line in Coconut source)
                    days = _coconut_sentinel  #161 (line in Coconut source)
                if _coconut_match_args_len == 1:  #161 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0]  #161 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_2, CalendarDiffDays):  #161 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, CalendarDiffDays, 'CalendarDiffDays', 2)  # type: _coconut_matched_fields  #161 (line in Coconut source)
                        if _coconut_match_temp_3 is not None:  #161 (line in Coconut source)
                            _coconut_match_set_name_months = _coconut_match_temp_3[0]  #161 (line in Coconut source)
                            _coconut_match_set_name_days = _coconut_match_temp_3[1]  #161 (line in Coconut source)
                            if not _coconut_match_kwargs:  #161 (line in Coconut source)
                                _coconut_match_check_0 = True  #161 (line in Coconut source)
                if _coconut_match_check_0:  #161 (line in Coconut source)
                    months = _coconut_match_set_name_months  #161 (line in Coconut source)
                    days = _coconut_match_set_name_days  #161 (line in Coconut source)

                    return _Duration(months, days * 86400 * _PICO)  #161 (line in Coconut source)

            if not _coconut_match_check_0:  #162 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #162 (line in Coconut source)
                if TYPE_CHECKING:  #162 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #162 (line in Coconut source)
                    _coconut_match_set_name_months = _coconut_sentinel  #162 (line in Coconut source)
                    _coconut_match_set_name_t = _coconut_sentinel  #162 (line in Coconut source)
                    months = _coconut_sentinel  #162 (line in Coconut source)
                    t = _coconut_sentinel  #162 (line in Coconut source)
                if _coconut_match_args_len == 1:  #162 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[0]  #162 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_4, CalendarDiffTime):  #162 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, CalendarDiffTime, 'CalendarDiffTime', 2)  # type: _coconut_matched_fields  #162 (line in Coconut source)
                        if _coconut_match_temp_5 is not None:  #162 (line in Coconut source)
                            _coconut_match_set_name_months = _coconut_match_temp_5[0]  #162 (line in Coconut source)
                            _coconut_match_set_name_t = _coconut_match_temp_5[1]  #162 (line in Coconut source)
                            if not _coconut_match_kwargs:  #162 (line in Coconut source)
                                _coconut_match_check_0 = True  #162 (line in Coconut source)
                if _coconut_match_check_0:  #162 (line in Coconut source)
                    months = _coconut_match_set_name_months  #162 (line in Coconut source)
                    t = _coconut_match_set_name_t  #162 (line in Coconut source)

                    return _Duration(months, t.picoseconds)  #162 (line in Coconut source)

            if not _coconut_match_check_0:  #163 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #163 (line in Coconut source)
                if TYPE_CHECKING:  #163 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #163 (line in Coconut source)
                    _coconut_match_set_name_t = _coconut_sentinel  #163 (line in Coconut source)
                    t = _coconut_sentinel  #163 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("t" in _coconut_match_kwargs)):  #163 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("t")  #163 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_6, Day):  #163 (line in Coconut source)
                        _coconut_match_set_name_t = _coconut_match_temp_6  #163 (line in Coconut source)
                        if not _coconut_match_kwargs:  #163 (line in Coconut source)
                            _coconut_match_check_0 = True  #163 (line in Coconut source)
                if _coconut_match_check_0:  #163 (line in Coconut source)
                    t = _coconut_match_set_name_t  #163 (line in Coconut source)

                    return _Parts(t, None, None, None)  #163 (line in Coconut source)

            if not _coconut_match_check_0:  #164 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #164 (line in Coconut source)
                if TYPE_CHECKING:  #164 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #164 (line in Coconut source)
                    _coconut_match_set_name_t = _coconut_sentinel  #164 (line in Coconut source)
                    t = _coconut_sentinel  #164 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("t" in _coconut_match_kwargs)):  #164 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("t")  #164 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_7, TimeOfDay):  #164 (line in Coconut source)
                        _coconut_match_set_name_t = _coconut_match_temp_7  #164 (line in Coconut source)
                        if not _coconut_match_kwargs:  #164 (line in Coconut source)
                            _coconut_match_check_0 = True  #164 (line in Coconut source)
                if _coconut_match_check_0:  #164 (line in Coconut source)
                    t = _coconut_match_set_name_t  #164 (line in Coconut source)

                    return _Parts(None, t, None, None)  #164 (line in Coconut source)

            if not _coconut_match_check_0:  #165 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #165 (line in Coconut source)
                if TYPE_CHECKING:  #165 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #165 (line in Coconut source)
                    _coconut_match_set_name_t = _coconut_sentinel  #165 (line in Coconut source)
                    t = _coconut_sentinel  #165 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("t" in _coconut_match_kwargs)):  #165 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("t")  #165 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_8, LocalTime):  #165 (line in Coconut source)
                        _coconut_match_set_name_t = _coconut_match_temp_8  #165 (line in Coconut source)
                        if not _coconut_match_kwargs:  #165 (line in Coconut source)
                            _coconut_match_check_0 = True  #165 (line in Coconut source)
                if _coconut_match_check_0:  #165 (line in Coconut source)
                    t = _coconut_match_set_name_t  #165 (line in Coconut source)

                    return _Parts(t.localDay, t.localTimeOfDay, None, None)  #165 (line in Coconut source)

            if not _coconut_match_check_0:  #166 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #166 (line in Coconut source)
                if TYPE_CHECKING:  #166 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #166 (line in Coconut source)
                    _coconut_match_set_name_t = _coconut_sentinel  #166 (line in Coconut source)
                    t = _coconut_sentinel  #166 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("t" in _coconut_match_kwargs)):  #166 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("t")  #166 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_9, TimeZone):  #166 (line in Coconut source)
                        _coconut_match_set_name_t = _coconut_match_temp_9  #166 (line in Coconut source)
                        if not _coconut_match_kwargs:  #166 (line in Coconut source)
                            _coconut_match_check_0 = True  #166 (line in Coconut source)
                if _coconut_match_check_0:  #166 (line in Coconut source)
                    t = _coconut_match_set_name_t  #166 (line in Coconut source)

                    return _Parts(None, None, t, None)  #166 (line in Coconut source)

            if not _coconut_match_check_0:  #167 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #167 (line in Coconut source)
                if TYPE_CHECKING:  #167 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #167 (line in Coconut source)
                    _coconut_match_set_name_t = _coconut_sentinel  #167 (line in Coconut source)
                    t = _coconut_sentinel  #167 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("t" in _coconut_match_kwargs)):  #167 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("t")  #167 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_10, ZonedTime):  #167 (line in Coconut source)
                        _coconut_match_set_name_t = _coconut_match_temp_10  #167 (line in Coconut source)
                        if not _coconut_match_kwargs:  #167 (line in Coconut source)
                            _coconut_match_check_0 = True  #167 (line in Coconut source)
                if _coconut_match_check_0:  #167 (line in Coconut source)
                    t = _coconut_match_set_name_t  #167 (line in Coconut source)

                    return _Parts(  #167 (line in Coconut source)
                        t.zonedTimeToLocalTime.localDay,  #168 (line in Coconut source)
                        t.zonedTimeToLocalTime.localTimeOfDay,  #169 (line in Coconut source)
                        t.zonedTimeZone,  #170 (line in Coconut source)
                        utcTimeToPOSIXSeconds(localTimeToUTC(t.zonedTimeZone, t.zonedTimeToLocalTime)))  #171 (line in Coconut source)

            if not _coconut_match_check_0:  #173 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #173 (line in Coconut source)
                if TYPE_CHECKING:  #173 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #173 (line in Coconut source)
                    _coconut_match_set_name_t = _coconut_sentinel  #173 (line in Coconut source)
                    t = _coconut_sentinel  #173 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("t" in _coconut_match_kwargs)):  #173 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("t")  #173 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_11, UTCTime):  #173 (line in Coconut source)
                        _coconut_match_set_name_t = _coconut_match_temp_11  #173 (line in Coconut source)
                        if not _coconut_match_kwargs:  #173 (line in Coconut source)
                            _coconut_match_check_0 = True  #173 (line in Coconut source)
                if _coconut_match_check_0:  #173 (line in Coconut source)
                    t = _coconut_match_set_name_t  #173 (line in Coconut source)
# (Python's own times, which System.Directory's functions give)
                    try:  #173 (line in Coconut source)
                        _coconut_tre_check_0 = _parts is _coconut_recursive_func_0  #173 (line in Coconut source)
                    except _coconut.NameError:  #173 (line in Coconut source)
                        _coconut_tre_check_0 = False  #173 (line in Coconut source)
                    if _coconut_tre_check_0:  #173 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(utcToZonedTime(utc, t))  #173 (line in Coconut source)
                        continue  #173 (line in Coconut source)
                    else:  #173 (line in Coconut source)
                        return _coconut_tail_call_of(_parts)(utcToZonedTime(utc, t))  #173 (line in Coconut source)



            if not _coconut_match_check_0:  #175 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #175 (line in Coconut source)
                if TYPE_CHECKING:  #175 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #175 (line in Coconut source)
                    _coconut_match_set_name_t = _coconut_sentinel  #175 (line in Coconut source)
                    t = _coconut_sentinel  #175 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("t" in _coconut_match_kwargs)):  #175 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("t")  #175 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_12, _datetime.datetime):  #175 (line in Coconut source)
                        _coconut_match_set_name_t = _coconut_match_temp_12  #175 (line in Coconut source)
                        if not _coconut_match_kwargs:  #175 (line in Coconut source)
                            _coconut_match_check_0 = True  #175 (line in Coconut source)
                if _coconut_match_check_0:  #175 (line in Coconut source)
                    t = _coconut_match_set_name_t  #175 (line in Coconut source)
                    if t.tzinfo is None:  #175 (line in Coconut source)

                        try:  #175 (line in Coconut source)
                            _coconut_tre_check_0 = _parts is _coconut_recursive_func_0  #175 (line in Coconut source)
                        except _coconut.NameError:  #175 (line in Coconut source)
                            _coconut_tre_check_0 = False  #175 (line in Coconut source)
                        if _coconut_tre_check_0:  #175 (line in Coconut source)
                            (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(_local(t))  #175 (line in Coconut source)
                            continue  #175 (line in Coconut source)
                        else:  #175 (line in Coconut source)
                            return _coconut_tail_call_of(_parts)(_local(t))  #175 (line in Coconut source)

                    else:  #175 (line in Coconut source)
                        _coconut_match_check_0 = False  #175 (line in Coconut source)

            if not _coconut_match_check_0:  #176 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #176 (line in Coconut source)
                if TYPE_CHECKING:  #176 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #176 (line in Coconut source)
                    _coconut_match_set_name_t = _coconut_sentinel  #176 (line in Coconut source)
                    t = _coconut_sentinel  #176 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("t" in _coconut_match_kwargs)):  #176 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("t")  #176 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_13, _datetime.datetime):  #176 (line in Coconut source)
                        _coconut_match_set_name_t = _coconut_match_temp_13  #176 (line in Coconut source)
                        if not _coconut_match_kwargs:  #176 (line in Coconut source)
                            _coconut_match_check_0 = True  #176 (line in Coconut source)
                if _coconut_match_check_0:  #176 (line in Coconut source)
                    t = _coconut_match_set_name_t  #176 (line in Coconut source)

                    _coconut_where_minutes_0 = round((t.utcoffset() or _datetime.timedelta()).total_seconds() / 60)  #177 (line in Coconut source)
                    try:  #176 (line in Coconut source)
                        _coconut_tre_check_0 = _parts is _coconut_recursive_func_0  #176 (line in Coconut source)
                    except _coconut.NameError:  #176 (line in Coconut source)
                        _coconut_tre_check_0 = False  #176 (line in Coconut source)
                    if _coconut_tre_check_0:  #176 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(ZonedTime(_local(t), TimeZone(_coconut_where_minutes_0, False, t.tzname() or "")))  #176 (line in Coconut source)
                        continue  #176 (line in Coconut source)
                    else:  #176 (line in Coconut source)
                        return _coconut_tail_call_of(_parts)(ZonedTime(_local(t), TimeZone(_coconut_where_minutes_0, False, t.tzname() or "")))  #176 (line in Coconut source)



            if not _coconut_match_check_0:  #178 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #178 (line in Coconut source)
                if TYPE_CHECKING:  #178 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #178 (line in Coconut source)
                    _coconut_match_set_name_t = _coconut_sentinel  #178 (line in Coconut source)
                    t = _coconut_sentinel  #178 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("t" in _coconut_match_kwargs)):  #178 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("t")  #178 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_14, _datetime.date):  #178 (line in Coconut source)
                        _coconut_match_set_name_t = _coconut_match_temp_14  #178 (line in Coconut source)
                        if not _coconut_match_kwargs:  #178 (line in Coconut source)
                            _coconut_match_check_0 = True  #178 (line in Coconut source)
                if _coconut_match_check_0:  #178 (line in Coconut source)
                    t = _coconut_match_set_name_t  #178 (line in Coconut source)

                    try:  #178 (line in Coconut source)
                        _coconut_tre_check_0 = _parts is _coconut_recursive_func_0  #178 (line in Coconut source)
                    except _coconut.NameError:  #178 (line in Coconut source)
                        _coconut_tre_check_0 = False  #178 (line in Coconut source)
                    if _coconut_tre_check_0:  #178 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(fromGregorian(t.year, t.month, t.day))  #178 (line in Coconut source)
                        continue  #178 (line in Coconut source)
                    else:  #178 (line in Coconut source)
                        return _coconut_tail_call_of(_parts)(fromGregorian(t.year, t.month, t.day))  #178 (line in Coconut source)


            if not _coconut_match_check_0:  #179 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #179 (line in Coconut source)
                if TYPE_CHECKING:  #179 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #179 (line in Coconut source)
                    _coconut_match_set_name_t = _coconut_sentinel  #179 (line in Coconut source)
                    t = _coconut_sentinel  #179 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("t" in _coconut_match_kwargs)):  #179 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("t")  #179 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_15, _datetime.time):  #179 (line in Coconut source)
                        _coconut_match_set_name_t = _coconut_match_temp_15  #179 (line in Coconut source)
                        if not _coconut_match_kwargs:  #179 (line in Coconut source)
                            _coconut_match_check_0 = True  #179 (line in Coconut source)
                if _coconut_match_check_0:  #179 (line in Coconut source)
                    t = _coconut_match_set_name_t  #179 (line in Coconut source)

                    try:  #179 (line in Coconut source)
                        _coconut_tre_check_0 = _parts is _coconut_recursive_func_0  #179 (line in Coconut source)
                    except _coconut.NameError:  #179 (line in Coconut source)
                        _coconut_tre_check_0 = False  #179 (line in Coconut source)
                    if _coconut_tre_check_0:  #179 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(_tod_of(t))  #179 (line in Coconut source)
                        continue  #179 (line in Coconut source)
                    else:  #179 (line in Coconut source)
                        return _coconut_tail_call_of(_parts)(_tod_of(t))  #179 (line in Coconut source)


            if not _coconut_match_check_0:  #180 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #180 (line in Coconut source)
                if TYPE_CHECKING:  #180 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #180 (line in Coconut source)
                    _coconut_match_set_name_t = _coconut_sentinel  #180 (line in Coconut source)
                    t = _coconut_sentinel  #180 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("t" in _coconut_match_kwargs)):  #180 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("t")  #180 (line in Coconut source)
                    _coconut_match_set_name_t = _coconut_match_temp_16  #180 (line in Coconut source)
                    if not _coconut_match_kwargs:  #180 (line in Coconut source)
                        _coconut_match_check_0 = True  #180 (line in Coconut source)
                if _coconut_match_check_0:  #180 (line in Coconut source)
                    t = _coconut_match_set_name_t  #180 (line in Coconut source)

                    raise TypeError(f"formatTime: can't format a {type(t).__name__}")  #181 (line in Coconut source)



            if _coconut_match_check_0 is False:  #157 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _parts:', _coconut_match_args, _coconut_match_kwargs)  #157 (line in Coconut source)
            return None  #157 (line in Coconut source)

    _coconut_recursive_func_0 = _parts  #157 (line in Coconut source)



class _Num(_coconut.typing.NamedTuple("_Num", [("value", 'int'), ("pad", 'str'), ("width", 'int')])):  #184 (line in Coconut source)
    """A number, padded by default with pad to width."""  #185 (line in Coconut source)


    __slots__ = ()  #184 (line in Coconut source)
    _coconut_is_data = True  #184 (line in Coconut source)
    __match_args__ = ('value', 'pad', 'width')  #184 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #184 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #184 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #184 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #184 (line in Coconut source)
    def __eq__(self, other):  #184 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #184 (line in Coconut source)
    def __hash__(self):  #184 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #184 (line in Coconut source)
    if not TYPE_CHECKING:  #184 (line in Coconut source)
        value: int  #184 (line in Coconut source)
        pad: str  #184 (line in Coconut source)
        width: int  #184 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #184 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #184 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #184 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #184 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #184 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (value, pad, width,) = _coconut.data_field_getters(3)  #184 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #184 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('value', 'pad', 'width'))  #184 (line in Coconut source)

class _Text(_coconut.typing.NamedTuple("_Text", [("text", 'str')])):  #188 (line in Coconut source)
    """Text, which the padding modifiers don't change."""  #189 (line in Coconut source)


    __slots__ = ()  #188 (line in Coconut source)
    _coconut_is_data = True  #188 (line in Coconut source)
    __match_args__ = ('text',)  #188 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #188 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #188 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #188 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #188 (line in Coconut source)
    def __eq__(self, other):  #188 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #188 (line in Coconut source)
    def __hash__(self):  #188 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #188 (line in Coconut source)
    if not TYPE_CHECKING:  #188 (line in Coconut source)
        text: str  #188 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #188 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #188 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #188 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #188 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #188 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (text,) = _coconut.data_field_getters(1)  #188 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #188 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('text',))  #188 (line in Coconut source)

class _Sub(_coconut.typing.NamedTuple("_Sub", [("fmt", 'str')])):  #192 (line in Coconut source)
    """A format that the specifier stands for."""  #193 (line in Coconut source)


    __slots__ = ()  #192 (line in Coconut source)
    _coconut_is_data = True  #192 (line in Coconut source)
    __match_args__ = ('fmt',)  #192 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #192 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #192 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #192 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #192 (line in Coconut source)
    def __eq__(self, other):  #192 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #192 (line in Coconut source)
    def __hash__(self):  #192 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #192 (line in Coconut source)
    if not TYPE_CHECKING:  #192 (line in Coconut source)
        fmt: str  #192 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #192 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #192 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #192 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #192 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #192 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (fmt,) = _coconut.data_field_getters(1)  #192 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #192 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('fmt',))  #192 (line in Coconut source)

def _hour12(tod: TimeOfDay) -> int:  #196 (line in Coconut source)
    return (tod.todHour - 1) % 12 + 1  #196 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_hour12)  #196 (line in Coconut source)


@_coconut_tco  #199 (line in Coconut source)
def _sec_fraction(tod: TimeOfDay) -> str:  #199 (line in Coconut source)
    """The 12 digits of picoseconds of the second."""  #200 (line in Coconut source)
    return _coconut_tail_call_of(str(_to_pico(tod.todSec) % _PICO).zfill)(12)  #201 (line in Coconut source)


#: the specifiers, by letter, and what each gives for a time's parts and the locale
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sec_fraction)  #199 (line in Coconut source)


_specs: T.Dict[str, _coconut.typing.Callable[[_Parts, TimeLocale], T.Any]] = {  #205 (line in Coconut source)
    "z": lambda p, _l: _Text(timeZoneOffsetString_(None, p.zone)),  #207 (line in Coconut source)
    "Z": lambda p, _l: _Text(p.zone.timeZoneName or timeZoneOffsetString_(None, p.zone)),  #208 (line in Coconut source)
    "c": lambda _p, loc: _Sub(loc.dateTimeFmt),  #210 (line in Coconut source)
    "R": lambda _p, _l: _Sub("%H:%M"),  #211 (line in Coconut source)
    "T": lambda _p, _l: _Sub("%H:%M:%S"),  #212 (line in Coconut source)
    "X": lambda _p, loc: _Sub(loc.timeFmt),  #213 (line in Coconut source)
    "r": lambda _p, loc: _Sub(loc.time12Fmt),  #214 (line in Coconut source)
    "P": lambda p, loc: _Text(loc.amPm[p.tod.todHour >= 12].lower()),  #215 (line in Coconut source)
    "p": lambda p, loc: _Text(loc.amPm[p.tod.todHour >= 12]),  #216 (line in Coconut source)
    "H": lambda p, _l: _Num(p.tod.todHour, "0", 2),  #217 (line in Coconut source)
    "k": lambda p, _l: _Num(p.tod.todHour, " ", 2),  #218 (line in Coconut source)
    "I": lambda p, _l: _Num(_hour12(p.tod), "0", 2),  #219 (line in Coconut source)
    "l": lambda p, _l: _Num(_hour12(p.tod), " ", 2),  #220 (line in Coconut source)
    "M": lambda p, _l: _Num(p.tod.todMin, "0", 2),  #221 (line in Coconut source)
    "S": lambda p, _l: _Num(_to_pico(p.tod.todSec) // _PICO, "0", 2),  #222 (line in Coconut source)
    "q": lambda p, _l: _Text(_sec_fraction(p.tod)),  #223 (line in Coconut source)
    "Q": lambda p, _l: _Text(("." + _sec_fraction(p.tod)).rstrip("0").rstrip(".")),  #224 (line in Coconut source)
    "s": lambda p, _l: _Num(_to_pico(p.posix) // _PICO, "0", 1),  #225 (line in Coconut source)
    "D": lambda _p, _l: _Sub("%m/%d/%y"),  #227 (line in Coconut source)
    "F": lambda _p, _l: _Sub("%Y-%m-%d"),  #228 (line in Coconut source)
    "x": lambda _p, loc: _Sub(loc.dateFmt),  #229 (line in Coconut source)
    "Y": lambda p, _l: _Num(toGregorian(p.day)[0], "0", 4),  #230 (line in Coconut source)
    "y": lambda p, _l: _Num(toGregorian(p.day)[0] % 100, "0", 2),  #231 (line in Coconut source)
    "C": lambda p, _l: _Num(toGregorian(p.day)[0] // 100, "0", 2),  #232 (line in Coconut source)
    "B": lambda p, loc: _Text(loc.months[toGregorian(p.day)[1] - 1][0]),  #233 (line in Coconut source)
    "b": lambda p, loc: _Text(loc.months[toGregorian(p.day)[1] - 1][1]),  #234 (line in Coconut source)
    "h": lambda p, loc: _Text(loc.months[toGregorian(p.day)[1] - 1][1]),  #235 (line in Coconut source)
    "m": lambda p, _l: _Num(toGregorian(p.day)[1], "0", 2),  #236 (line in Coconut source)
    "d": lambda p, _l: _Num(toGregorian(p.day)[2], "0", 2),  #237 (line in Coconut source)
    "e": lambda p, _l: _Num(toGregorian(p.day)[2], " ", 2),  #238 (line in Coconut source)
    "j": lambda p, _l: _Num(toOrdinalDate(p.day)[1], "0", 3),  #239 (line in Coconut source)
    "G": lambda p, _l: _Num(toWeekDate(p.day)[0], "0", 4),  #240 (line in Coconut source)
    "g": lambda p, _l: _Num(toWeekDate(p.day)[0] % 100, "0", 2),  #241 (line in Coconut source)
    "f": lambda p, _l: _Num(toWeekDate(p.day)[0] // 100, "0", 2),  #242 (line in Coconut source)
    "V": lambda p, _l: _Num(toWeekDate(p.day)[1], "0", 2),  #243 (line in Coconut source)
    "u": lambda p, _l: _Num(toWeekDate(p.day)[2], "0", 1),  #244 (line in Coconut source)
    "a": lambda p, loc: _Text(loc.wDays[sundayStartWeek(p.day)[1]][1]),  #245 (line in Coconut source)
    "A": lambda p, loc: _Text(loc.wDays[sundayStartWeek(p.day)[1]][0]),  #246 (line in Coconut source)
    "U": lambda p, _l: _Num(sundayStartWeek(p.day)[0], "0", 2),  #247 (line in Coconut source)
    "w": lambda p, _l: _Num(sundayStartWeek(p.day)[1], "0", 1),  #248 (line in Coconut source)
    "W": lambda p, _l: _Num(mondayStartWeek(p.day)[0], "0", 2)}  #249 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #205 (line in Coconut source)


class _Duration(_coconut.typing.NamedTuple("_Duration", [("months", 'int'), ("pico", 'int')])):  #253 (line in Coconut source)
    """A length of time to show, in months and picoseconds."""  #254 (line in Coconut source)


    __slots__ = ()  #253 (line in Coconut source)
    _coconut_is_data = True  #253 (line in Coconut source)
    __match_args__ = ('months', 'pico')  #253 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #253 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #253 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #253 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #253 (line in Coconut source)
    def __eq__(self, other):  #253 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #253 (line in Coconut source)
    def __hash__(self):  #253 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #253 (line in Coconut source)
    if not TYPE_CHECKING:  #253 (line in Coconut source)
        months: int  #253 (line in Coconut source)
        pico: int  #253 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #253 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #253 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #253 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #253 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #253 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (months, pico,) = _coconut.data_field_getters(2)  #253 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #253 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('months', 'pico'))  #253 (line in Coconut source)

def _count(t: _Duration, unit: int, per: _coconut.typing.Optional[int]) -> _Num:  #257 (line in Coconut source)
    """How many whole units of that many seconds are in t, or are left after taking out groups of per of them."""  #258 (line in Coconut source)
    _coconut_where_whole_0 = quot(t.pico, unit * _PICO)  #260 (line in Coconut source)


    return _Num(_coconut_where_whole_0 if per is None else quotRem(_coconut_where_whole_0, per)[1], "0", 1)  #259 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_count)  #257 (line in Coconut source)


def _decimal_seconds(pico: int) -> _Text:  #263 (line in Coconut source)
    _coconut_where_seconds_0, _coconut_where_rest_0 = divmod(abs(pico), _PICO)  #265 (line in Coconut source)


#: the specifiers for lengths of time
    return _Text(("-" if pico < 0 else "") + f"{_coconut_where_seconds_0}.{_coconut_where_rest_0:012d}".rstrip("0").rstrip("."))  #264 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_decimal_seconds)  #263 (line in Coconut source)


_duration_specs: T.Dict[str, _coconut.typing.Callable[[_Duration], T.Any]] = {  #269 (line in Coconut source)
    "y": lambda t: _Num(quot(t.months, 12), "0", 1),  #270 (line in Coconut source)
    "b": lambda t: _Num(t.months, "0", 1),  #271 (line in Coconut source)
    "B": lambda t: _Num(quotRem(t.months, 12)[1], "0", 2),  #272 (line in Coconut source)
    "w": lambda t: _count(t, 7 * 86400, None),  #273 (line in Coconut source)
    "d": lambda t: _count(t, 86400, None),  #274 (line in Coconut source)
    "D": lambda t: _count(t, 86400, 7),  #275 (line in Coconut source)
    "h": lambda t: _count(t, 3600, None),  #276 (line in Coconut source)
    "H": lambda t: _count(t, 3600, 24)._replace(width=2),  #277 (line in Coconut source)
    "m": lambda t: _count(t, 60, None),  #278 (line in Coconut source)
    "M": lambda t: _count(t, 60, 60)._replace(width=2),  #279 (line in Coconut source)
    "s": lambda t: _count(t, 1, None),  #280 (line in Coconut source)
    "S": lambda t: _count(t, 1, 60)._replace(width=2),  #281 (line in Coconut source)
    "Es": lambda t: _decimal_seconds(t.pico),  #282 (line in Coconut source)
    "ES": lambda t: _decimal_seconds(quotRem(t.pico, 60 * _PICO)[1])}  #283 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #269 (line in Coconut source)

#: the specifiers for months
_month_specs = frozenset("YyCBbhm")  #287 (line in Coconut source)

_spec_re = _re.compile(r"%([-_0^#]?)(\d*)(E?)(.)", _re.DOTALL)  #289 (line in Coconut source)


if TYPE_CHECKING:  #292 (line in Coconut source)
    @_coconut_tco  #292 (line in Coconut source)
    def _render(value: _coconut.typing.Union[_Num, _Text, _Sub], modifier: str, width: str, locale: TimeLocale, parts: T.Any) -> str:  #292 (line in Coconut source)
        """The text of a specifier's value, with the modifier and width applied."""  #292 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #292 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_0(value: _coconut.typing.Union[_Num, _Text, _Sub], modifier: str, width: str, locale: TimeLocale, parts: T.Any) -> None:  #292 (line in Coconut source)
        if _coconut.isinstance(value, _Sub) or _coconut.isinstance(value, _Text) or _coconut.isinstance(value, _Num):  #292 (line in Coconut source)
            pass  #292 (line in Coconut source)
        else:  #292 (line in Coconut source)
            _coconut.match_must_be_total(value)  #292 (line in Coconut source)

else:  #292 (line in Coconut source)
    @_coconut_tco  #292 (line in Coconut source)
    @_coconut_match_params('1 value, modifier, width, locale, parts', {"value": '_coconut.typing.Union[_Num, _Text, _Sub]', "modifier": 'str', "width": 'str', "locale": 'TimeLocale', "parts": 'T.Any', "return": 'str'})  #293 (line in Coconut source)
    def _render(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #292 (line in Coconut source)
        """The text of a specifier's value, with the modifier and width applied."""  #292 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #292 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #292 (line in Coconut source)

        if TYPE_CHECKING:  #292 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #292 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #292 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #292 (line in Coconut source)
        if not _coconut_match_check_1:  #295 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #295 (line in Coconut source)
            if TYPE_CHECKING:  #295 (line in Coconut source)
                _coconut_match_set_name_fmt = _coconut_sentinel  #295 (line in Coconut source)
                _coconut_match_set_name_locale = _coconut_sentinel  #295 (line in Coconut source)
                _coconut_match_set_name_parts = _coconut_sentinel  #295 (line in Coconut source)
                fmt = _coconut_sentinel  #295 (line in Coconut source)
                locale = _coconut_sentinel  #295 (line in Coconut source)
                parts = _coconut_sentinel  #295 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 5) and ((_coconut_match_args_len > 3) != ("locale" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 4) != ("parts" in _coconut_match_kwargs)):  #295 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[0]  #295 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("locale")  #295 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("parts")  #295 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_17, _Sub):  #295 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_temp_17 if _coconut_type(_coconut_match_temp_17) is _Sub and _coconut.len(_coconut_match_temp_17) == 1 else _coconut_match_data_fields(_coconut_match_temp_17, _Sub, '_Sub', 1)  #295 (line in Coconut source)
                    _coconut_match_set_name_locale = _coconut_match_temp_18  #295 (line in Coconut source)
                    _coconut_match_set_name_parts = _coconut_match_temp_19  #295 (line in Coconut source)
                    if _coconut_match_temp_20 is not None:  #295 (line in Coconut source)
                        _coconut_match_set_name_fmt = _coconut_match_temp_20[0]  #295 (line in Coconut source)
                        if not _coconut_match_kwargs:  #295 (line in Coconut source)
                            _coconut_match_check_1 = True  #295 (line in Coconut source)
            if _coconut_match_check_1:  #295 (line in Coconut source)
                fmt = _coconut_match_set_name_fmt  #295 (line in Coconut source)
                locale = _coconut_match_set_name_locale  #295 (line in Coconut source)
                parts = _coconut_match_set_name_parts  #295 (line in Coconut source)

                return _coconut_tail_call_of(_format)(locale, fmt, parts)  #295 (line in Coconut source)

        if not _coconut_match_check_1:  #296 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #296 (line in Coconut source)
            if TYPE_CHECKING:  #296 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #296 (line in Coconut source)
                _coconut_match_set_name_text = _coconut_sentinel  #296 (line in Coconut source)
                _coconut_match_set_name_width = _coconut_sentinel  #296 (line in Coconut source)
                text = _coconut_sentinel  #296 (line in Coconut source)
                width = _coconut_sentinel  #296 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len == 5) and ("width" not in _coconut_match_kwargs):  #296 (line in Coconut source)
                if _coconut_match_args[1] == "^":  #296 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_args[0]  #296 (line in Coconut source)
                    _coconut_match_set_name_width = _coconut_match_args[2]  #296 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_21, _Text):  #296 (line in Coconut source)
                        _coconut_match_temp_22 = _coconut_match_temp_21 if _coconut_type(_coconut_match_temp_21) is _Text and _coconut.len(_coconut_match_temp_21) == 1 else _coconut_match_data_fields(_coconut_match_temp_21, _Text, '_Text', 1)  #296 (line in Coconut source)
                        if _coconut_match_temp_22 is not None:  #296 (line in Coconut source)
                            _coconut_match_set_name_text = _coconut_match_temp_22[0]  #296 (line in Coconut source)
                            if not _coconut_match_kwargs:  #296 (line in Coconut source)
                                _coconut_match_check_1 = True  #296 (line in Coconut source)
            if _coconut_match_check_1:  #296 (line in Coconut source)
                text = _coconut_match_set_name_text  #296 (line in Coconut source)
                width = _coconut_match_set_name_width  #296 (line in Coconut source)

                return _coconut_tail_call_of(text.upper().rjust)(int(width or 0))  #296 (line in Coconut source)

        if not _coconut_match_check_1:  #297 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #297 (line in Coconut source)
            if TYPE_CHECKING:  #297 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #297 (line in Coconut source)
                _coconut_match_set_name_text = _coconut_sentinel  #297 (line in Coconut source)
                _coconut_match_set_name_width = _coconut_sentinel  #297 (line in Coconut source)
                text = _coconut_sentinel  #297 (line in Coconut source)
                width = _coconut_sentinel  #297 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len == 5) and ("width" not in _coconut_match_kwargs):  #297 (line in Coconut source)
                if _coconut_match_args[1] == "#":  #297 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_args[0]  #297 (line in Coconut source)
                    _coconut_match_set_name_width = _coconut_match_args[2]  #297 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_23, _Text):  #297 (line in Coconut source)
                        _coconut_match_temp_24 = _coconut_match_temp_23 if _coconut_type(_coconut_match_temp_23) is _Text and _coconut.len(_coconut_match_temp_23) == 1 else _coconut_match_data_fields(_coconut_match_temp_23, _Text, '_Text', 1)  #297 (line in Coconut source)
                        if _coconut_match_temp_24 is not None:  #297 (line in Coconut source)
                            _coconut_match_set_name_text = _coconut_match_temp_24[0]  #297 (line in Coconut source)
                            if not _coconut_match_kwargs:  #297 (line in Coconut source)
                                _coconut_match_check_1 = True  #297 (line in Coconut source)
            if _coconut_match_check_1:  #297 (line in Coconut source)
                text = _coconut_match_set_name_text  #297 (line in Coconut source)
                width = _coconut_match_set_name_width  #297 (line in Coconut source)

                return _coconut_tail_call_of(text.lower().rjust)(int(width or 0))  #297 (line in Coconut source)

        if not _coconut_match_check_1:  #298 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #298 (line in Coconut source)
            if TYPE_CHECKING:  #298 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #298 (line in Coconut source)
                _coconut_match_set_name_text = _coconut_sentinel  #298 (line in Coconut source)
                _coconut_match_set_name_width = _coconut_sentinel  #298 (line in Coconut source)
                text = _coconut_sentinel  #298 (line in Coconut source)
                width = _coconut_sentinel  #298 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len == 5) and ("width" not in _coconut_match_kwargs):  #298 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[0]  #298 (line in Coconut source)
                _coconut_match_set_name_width = _coconut_match_args[2]  #298 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_25, _Text):  #298 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_temp_25 if _coconut_type(_coconut_match_temp_25) is _Text and _coconut.len(_coconut_match_temp_25) == 1 else _coconut_match_data_fields(_coconut_match_temp_25, _Text, '_Text', 1)  #298 (line in Coconut source)
                    if _coconut_match_temp_26 is not None:  #298 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_match_temp_26[0]  #298 (line in Coconut source)
                        if not _coconut_match_kwargs:  #298 (line in Coconut source)
                            _coconut_match_check_1 = True  #298 (line in Coconut source)
            if _coconut_match_check_1:  #298 (line in Coconut source)
                text = _coconut_match_set_name_text  #298 (line in Coconut source)
                width = _coconut_match_set_name_width  #298 (line in Coconut source)

                return _coconut_tail_call_of(text.rjust)(int(width or 0))  #298 (line in Coconut source)

        if not _coconut_match_check_1:  #299 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #299 (line in Coconut source)
            if TYPE_CHECKING:  #299 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #299 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_sentinel  #299 (line in Coconut source)
                _coconut_match_set_name_pad = _coconut_sentinel  #299 (line in Coconut source)
                _coconut_match_set_name_default_width = _coconut_sentinel  #299 (line in Coconut source)
                _coconut_match_set_name_modifier = _coconut_sentinel  #299 (line in Coconut source)
                _coconut_match_set_name_width = _coconut_sentinel  #299 (line in Coconut source)
                n = _coconut_sentinel  #299 (line in Coconut source)
                pad = _coconut_sentinel  #299 (line in Coconut source)
                default_width = _coconut_sentinel  #299 (line in Coconut source)
                modifier = _coconut_sentinel  #299 (line in Coconut source)
                width = _coconut_sentinel  #299 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len == 5) and ("modifier" not in _coconut_match_kwargs) and ("width" not in _coconut_match_kwargs):  #299 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[0]  #299 (line in Coconut source)
                _coconut_match_set_name_modifier = _coconut_match_args[1]  #299 (line in Coconut source)
                _coconut_match_set_name_width = _coconut_match_args[2]  #299 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_27, _Num):  #299 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_temp_27 if _coconut_type(_coconut_match_temp_27) is _Num and _coconut.len(_coconut_match_temp_27) == 3 else _coconut_match_data_fields(_coconut_match_temp_27, _Num, '_Num', 3)  #299 (line in Coconut source)
                    if _coconut_match_temp_28 is not None:  #299 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_28[0]  #299 (line in Coconut source)
                        _coconut_match_set_name_pad = _coconut_match_temp_28[1]  #299 (line in Coconut source)
                        _coconut_match_set_name_default_width = _coconut_match_temp_28[2]  #299 (line in Coconut source)
                        if not _coconut_match_kwargs:  #299 (line in Coconut source)
                            _coconut_match_check_1 = True  #299 (line in Coconut source)
            if _coconut_match_check_1:  #299 (line in Coconut source)
                n = _coconut_match_set_name_n  #299 (line in Coconut source)
                pad = _coconut_match_set_name_pad  #299 (line in Coconut source)
                default_width = _coconut_match_set_name_default_width  #299 (line in Coconut source)
                modifier = _coconut_match_set_name_modifier  #299 (line in Coconut source)
                width = _coconut_match_set_name_width  #299 (line in Coconut source)

                digits = str(abs(n))  #300 (line in Coconut source)
                padded = (  #301 (line in Coconut source)
                    digits  #302 (line in Coconut source)
                    if modifier == "-"  #303 (line in Coconut source)
                    else digits.rjust(int(width or default_width), " " if modifier == "_" else "0" if modifier == "0" else pad))  #304 (line in Coconut source)
                return ("-" if n < 0 else "") + padded  #306 (line in Coconut source)



        if _coconut_match_check_1 is False:  #292 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _render:', _coconut_match_args, _coconut_match_kwargs)  #292 (line in Coconut source)




if TYPE_CHECKING:  #309 (line in Coconut source)
    @_coconut_tco  #309 (line in Coconut source)
    def _expand(m: _re.Match[str], locale: TimeLocale, parts: T.Any) -> str:  #309 (line in Coconut source)
        """The text that a match of _spec_re stands for."""  #309 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #309 (line in Coconut source)
else:  #309 (line in Coconut source)
    @_coconut_tco  #309 (line in Coconut source)
    @_coconut_match_params('0 m, locale, parts', {"m": '_re.Match[str]', "locale": 'TimeLocale', "parts": 'T.Any', "return": 'str'})  #310 (line in Coconut source)
    def _expand(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #309 (line in Coconut source)
        """The text that a match of _spec_re stands for."""  #309 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #309 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #309 (line in Coconut source)

        if TYPE_CHECKING:  #309 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #309 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #309 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #309 (line in Coconut source)
        if not _coconut_match_check_2:  #312 (line in Coconut source)
            if TYPE_CHECKING:  #312 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_sentinel  #312 (line in Coconut source)
                m = _coconut_sentinel  #312 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("m" not in _coconut_match_kwargs):  #312 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_args[0]  #312 (line in Coconut source)
                if not _coconut_match_kwargs:  #312 (line in Coconut source)
                    _coconut_match_check_2 = True  #312 (line in Coconut source)
            if _coconut_match_check_2:  #312 (line in Coconut source)
                m = _coconut_match_set_name_m  #312 (line in Coconut source)
                if m.group(4) == "%":  #312 (line in Coconut source)

                    return "%"  #312 (line in Coconut source)
                else:  #312 (line in Coconut source)
                    _coconut_match_check_2 = False  #312 (line in Coconut source)

        if not _coconut_match_check_2:  #313 (line in Coconut source)
            if TYPE_CHECKING:  #313 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #313 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_sentinel  #313 (line in Coconut source)
                m = _coconut_sentinel  #313 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("m" not in _coconut_match_kwargs):  #313 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_args[0]  #313 (line in Coconut source)
                if not _coconut_match_kwargs:  #313 (line in Coconut source)
                    _coconut_match_check_2 = True  #313 (line in Coconut source)
            if _coconut_match_check_2:  #313 (line in Coconut source)
                m = _coconut_match_set_name_m  #313 (line in Coconut source)
                if m.group(4) == "t":  #313 (line in Coconut source)

                    return "\t"  #313 (line in Coconut source)
                else:  #313 (line in Coconut source)
                    _coconut_match_check_2 = False  #313 (line in Coconut source)

        if not _coconut_match_check_2:  #314 (line in Coconut source)
            if TYPE_CHECKING:  #314 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #314 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_sentinel  #314 (line in Coconut source)
                m = _coconut_sentinel  #314 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("m" not in _coconut_match_kwargs):  #314 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_args[0]  #314 (line in Coconut source)
                if not _coconut_match_kwargs:  #314 (line in Coconut source)
                    _coconut_match_check_2 = True  #314 (line in Coconut source)
            if _coconut_match_check_2:  #314 (line in Coconut source)
                m = _coconut_match_set_name_m  #314 (line in Coconut source)
                if m.group(4) == "n":  #314 (line in Coconut source)

                    return "\n"  #314 (line in Coconut source)
                else:  #314 (line in Coconut source)
                    _coconut_match_check_2 = False  #314 (line in Coconut source)

        if not _coconut_match_check_2:  #315 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #315 (line in Coconut source)
            if TYPE_CHECKING:  #315 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #315 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_sentinel  #315 (line in Coconut source)
                _coconut_match_set_name_locale = _coconut_sentinel  #315 (line in Coconut source)
                _coconut_match_set_name_t = _coconut_sentinel  #315 (line in Coconut source)
                m = _coconut_sentinel  #315 (line in Coconut source)
                locale = _coconut_sentinel  #315 (line in Coconut source)
                t = _coconut_sentinel  #315 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("locale" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("t" in _coconut_match_kwargs)):  #315 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #315 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("locale")  #315 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("t")  #315 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_temp_29  #315 (line in Coconut source)
                _coconut_match_set_name_locale = _coconut_match_temp_30  #315 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_31, _Duration):  #315 (line in Coconut source)
                    _coconut_match_set_name_t = _coconut_match_temp_31  #315 (line in Coconut source)
                    if not _coconut_match_kwargs:  #315 (line in Coconut source)
                        _coconut_match_check_2 = True  #315 (line in Coconut source)
            if _coconut_match_check_2:  #315 (line in Coconut source)
                m = _coconut_match_set_name_m  #315 (line in Coconut source)
                locale = _coconut_match_set_name_locale  #315 (line in Coconut source)
                t = _coconut_match_set_name_t  #315 (line in Coconut source)
                if m.group(3) + m.group(4) in _duration_specs:  #315 (line in Coconut source)

                    return _coconut_tail_call_of(_render)(  #315 (line in Coconut source)
                        _duration_specs[m.group(3) + m.group(4)](t), m.group(1), m.group(2), locale, t)  #316 (line in Coconut source)
                else:  #315 (line in Coconut source)
                    _coconut_match_check_2 = False  #315 (line in Coconut source)

        if not _coconut_match_check_2:  #318 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #318 (line in Coconut source)
            if TYPE_CHECKING:  #318 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #318 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_sentinel  #318 (line in Coconut source)
                _coconut_match_set_name_locale = _coconut_sentinel  #318 (line in Coconut source)
                _coconut_match_set_name_month = _coconut_sentinel  #318 (line in Coconut source)
                m = _coconut_sentinel  #318 (line in Coconut source)
                locale = _coconut_sentinel  #318 (line in Coconut source)
                month = _coconut_sentinel  #318 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("locale" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("month" in _coconut_match_kwargs)):  #318 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #318 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("locale")  #318 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("month")  #318 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_34, Month):  #318 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_32  #318 (line in Coconut source)
                    _coconut_match_set_name_locale = _coconut_match_temp_33  #318 (line in Coconut source)
                    _coconut_match_set_name_month = _coconut_match_temp_34  #318 (line in Coconut source)
                    _coconut_match_temp_35 = _coconut_match_fields(_coconut_match_temp_34, Month, 'Month', 1)  # type: _coconut_matched_fields  #318 (line in Coconut source)
                    if _coconut_match_temp_35 is not None:  #318 (line in Coconut source)
                        if not _coconut_match_kwargs:  #318 (line in Coconut source)
                            _coconut_match_check_2 = True  #318 (line in Coconut source)
            if _coconut_match_check_2:  #318 (line in Coconut source)
                m = _coconut_match_set_name_m  #318 (line in Coconut source)
                locale = _coconut_match_set_name_locale  #318 (line in Coconut source)
                month = _coconut_match_set_name_month  #318 (line in Coconut source)
                if m.group(4) in _month_specs:  #318 (line in Coconut source)

                    return _coconut_tail_call_of(_render)(  #318 (line in Coconut source)
                        _specs[m.group(4)](_parts(fromGregorian(*toYearMonth(month), 1)), locale),  #319 (line in Coconut source)
                        m.group(1),  #320 (line in Coconut source)
                        m.group(2),  #321 (line in Coconut source)
                        locale,  #322 (line in Coconut source)
                        month)  #323 (line in Coconut source)
                else:  #318 (line in Coconut source)
                    _coconut_match_check_2 = False  #318 (line in Coconut source)

        if not _coconut_match_check_2:  #325 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #325 (line in Coconut source)
            if TYPE_CHECKING:  #325 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #325 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_sentinel  #325 (line in Coconut source)
                _coconut_match_set_name_t = _coconut_sentinel  #325 (line in Coconut source)
                m = _coconut_sentinel  #325 (line in Coconut source)
                t = _coconut_sentinel  #325 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("m" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("t" in _coconut_match_kwargs)):  #325 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_args[0]  #325 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("t")  #325 (line in Coconut source)
                _coconut_match_set_name_t = _coconut_match_temp_36  #325 (line in Coconut source)
                if not _coconut_match_kwargs:  #325 (line in Coconut source)
                    _coconut_match_check_2 = True  #325 (line in Coconut source)
            if _coconut_match_check_2:  #325 (line in Coconut source)
                m = _coconut_match_set_name_m  #325 (line in Coconut source)
                t = _coconut_match_set_name_t  #325 (line in Coconut source)
                if (isinstance)(t, (_Duration, Month)):  #325 (line in Coconut source)

                    raise ValueError(f"formatTime: {m.group(0)!r} doesn't format a {type(t).__name__.lstrip('_')}")  #326 (line in Coconut source)
                else:  #325 (line in Coconut source)
                    _coconut_match_check_2 = False  #325 (line in Coconut source)

        if not _coconut_match_check_2:  #327 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #327 (line in Coconut source)
            if TYPE_CHECKING:  #327 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #327 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_sentinel  #327 (line in Coconut source)
                _coconut_match_set_name_parts = _coconut_sentinel  #327 (line in Coconut source)
                m = _coconut_sentinel  #327 (line in Coconut source)
                parts = _coconut_sentinel  #327 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("m" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("parts" in _coconut_match_kwargs)):  #327 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_args[0]  #327 (line in Coconut source)
                _coconut_match_temp_37 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("parts")  #327 (line in Coconut source)
                _coconut_match_set_name_parts = _coconut_match_temp_37  #327 (line in Coconut source)
                if not _coconut_match_kwargs:  #327 (line in Coconut source)
                    _coconut_match_check_2 = True  #327 (line in Coconut source)
            if _coconut_match_check_2:  #327 (line in Coconut source)
                m = _coconut_match_set_name_m  #327 (line in Coconut source)
                parts = _coconut_match_set_name_parts  #327 (line in Coconut source)
                if m.group(3) == "E" and m.group(4) == "z":  #327 (line in Coconut source)

                    return _coconut_tail_call_of(timeZoneOffsetString_)(":", parts.zone)  #327 (line in Coconut source)
                else:  #327 (line in Coconut source)
                    _coconut_match_check_2 = False  #327 (line in Coconut source)

        if not _coconut_match_check_2:  #328 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #328 (line in Coconut source)
            if TYPE_CHECKING:  #328 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #328 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_sentinel  #328 (line in Coconut source)
                _coconut_match_set_name_locale = _coconut_sentinel  #328 (line in Coconut source)
                _coconut_match_set_name_parts = _coconut_sentinel  #328 (line in Coconut source)
                m = _coconut_sentinel  #328 (line in Coconut source)
                locale = _coconut_sentinel  #328 (line in Coconut source)
                parts = _coconut_sentinel  #328 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("locale" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("parts" in _coconut_match_kwargs)):  #328 (line in Coconut source)
                _coconut_match_temp_38 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #328 (line in Coconut source)
                _coconut_match_temp_39 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("locale")  #328 (line in Coconut source)
                _coconut_match_temp_40 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("parts")  #328 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_temp_38  #328 (line in Coconut source)
                _coconut_match_set_name_locale = _coconut_match_temp_39  #328 (line in Coconut source)
                _coconut_match_set_name_parts = _coconut_match_temp_40  #328 (line in Coconut source)
                if not _coconut_match_kwargs:  #328 (line in Coconut source)
                    _coconut_match_check_2 = True  #328 (line in Coconut source)
            if _coconut_match_check_2:  #328 (line in Coconut source)
                m = _coconut_match_set_name_m  #328 (line in Coconut source)
                locale = _coconut_match_set_name_locale  #328 (line in Coconut source)
                parts = _coconut_match_set_name_parts  #328 (line in Coconut source)
                if m.group(4) in _specs:  #328 (line in Coconut source)

                    return _coconut_tail_call_of(_render)(  #328 (line in Coconut source)
                        _specs[m.group(4)](parts, locale), m.group(1), m.group(2), locale, parts)  #329 (line in Coconut source)
                else:  #328 (line in Coconut source)
                    _coconut_match_check_2 = False  #328 (line in Coconut source)

        if not _coconut_match_check_2:  #331 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #331 (line in Coconut source)
            if TYPE_CHECKING:  #331 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #331 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_sentinel  #331 (line in Coconut source)
                m = _coconut_sentinel  #331 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("m" not in _coconut_match_kwargs):  #331 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_args[0]  #331 (line in Coconut source)
                if not _coconut_match_kwargs:  #331 (line in Coconut source)
                    _coconut_match_check_2 = True  #331 (line in Coconut source)
            if _coconut_match_check_2:  #331 (line in Coconut source)
                m = _coconut_match_set_name_m  #331 (line in Coconut source)

                raise ValueError(f"formatTime: unknown specifier {m.group(0)!r}")  #332 (line in Coconut source)



        if _coconut_match_check_2 is False:  #309 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _expand:', _coconut_match_args, _coconut_match_kwargs)  #309 (line in Coconut source)




@_coconut_tco  #335 (line in Coconut source)
def _format(locale: TimeLocale, fmt: str, parts: T.Any) -> str:  #335 (line in Coconut source)
    return _coconut_tail_call_of(_spec_re.sub)(lambda m: _expand(m, locale, parts), fmt)  #336 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_format)  #335 (line in Coconut source)


@_coconut_tco  #339 (line in Coconut source)
def formatTime(locale: TimeLocale, fmt: str, t: T.Any) -> str:  #339 (line in Coconut source)
    """
    formatTime :: FormatTime t => TimeLocale -> String -> t -> String
    -- formats a Day, TimeOfDay, LocalTime, TimeZone, ZonedTime, or UTCTime
    --  (a UTCTime is in the UTC zone), a Month, or a DiffTime,
    --  NominalDiffTime, CalendarDiffDays, or CalendarDiffTime (with its own
    --  specifiers; see the top of this module), or a datetime, date, or time
    """  #346 (line in Coconut source)
    return _coconut_tail_call_of(_format)(locale, fmt, _parts(t))  #347 (line in Coconut source)


# Parsing:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(formatTime)  #339 (line in Coconut source)


def _names_re(names: _coconut.typing.Iterable[str]) -> str:  #353 (line in Coconut source)
    return "(" + "|".join((_re.escape(n) for n in sorted(names, key=len, reverse=True))) + ")"  #353 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_names_re)  #353 (line in Coconut source)


def _parse_res(locale: TimeLocale) -> T.Dict[str, str]:  #356 (line in Coconut source)
    """The regular expression each specifier matches."""  #357 (line in Coconut source)
    return {  #358 (line in Coconut source)
        "z": r"([+-]\d\d:?\d\d)",  #359 (line in Coconut source)
        "Z": r"([+-]\d\d:?\d\d|[A-Za-z]+)",  #360 (line in Coconut source)
        "P": _names_re((n.lower() for n in locale.amPm)),  #361 (line in Coconut source)
        "p": _names_re(locale.amPm),  #362 (line in Coconut source)
        "H": r"(\d\d?)", "k": r"( ?\d\d?)", "I": r"(\d\d?)", "l": r"( ?\d\d?)", "M": r"(\d\d?)", "S": r"(\d\d?)",  #363 (line in Coconut source)
        "q": r"(\d{1,12})", "Q": r"((?:\.\d*)?)", "s": r"(-?\d+)",  #364 (line in Coconut source)
        "Y": r"(-?\d{1,})",  #365 (line in Coconut source)
        "y": r"(\d\d)",  #366 (line in Coconut source)
        "C": r"(-?\d{1,2})",  #367 (line in Coconut source)
        "G": r"(-?\d{1,})",  #368 (line in Coconut source)
        "g": r"(\d\d)",  #369 (line in Coconut source)
        "f": r"(-?\d{1,2})",  #370 (line in Coconut source)
        "B": _names_re((n for n, _ in locale.months)),  #371 (line in Coconut source)
        "b": _names_re((a for _, a in locale.months)),  #372 (line in Coconut source)
        "h": _names_re((a for _, a in locale.months)),  #373 (line in Coconut source)
        "m": r"(\d\d?)", "d": r"(\d\d?)", "e": r"( ?\d\d?)", "j": r"(\d{1,3})", "V": r"(\d\d?)", "u": r"([1-7])",  #374 (line in Coconut source)
        "a": _names_re((a for _, a in locale.wDays)),  #375 (line in Coconut source)
        "A": _names_re((n for n, _ in locale.wDays)),  #376 (line in Coconut source)
        "U": r"(\d\d?)",  #377 (line in Coconut source)
        "w": r"([0-6])",  #378 (line in Coconut source)
        "W": r"(\d\d?)"}  #379 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_res)  #356 (line in Coconut source)


@_coconut_tco  #383 (line in Coconut source)
def _expand_subs(locale: TimeLocale, fmt: str) -> str:  #383 (line in Coconut source)
    """fmt with %c, %R, %T, %X, %r, %D, %F, and %x replaced by what they stand for."""  #384 (line in Coconut source)
    expanded = _re.sub(  #385 (line in Coconut source)
        r"%([-_0^#]?)(\d*)([cRTXrDFx])", lambda m: _specs[m.group(3)](_Parts(None, None, None, None), locale).fmt, fmt)  #386 (line in Coconut source)
    if expanded == fmt:  #388 (line in Coconut source)
        return expanded  #388 (line in Coconut source)
    return _coconut_tail_call_of(_expand_subs)(locale, expanded)  #388 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_expand_subs)  #383 (line in Coconut source)


def _format_re(locale: TimeLocale, fmt: str) -> (_coconut.typing.Tuple[str, T.List[str]]):  #391 (line in Coconut source)
    """A regular expression for fmt, and the specifier letter of each of its groups."""  #392 (line in Coconut source)
    res = _parse_res(locale)  #393 (line in Coconut source)
    pieces: T.List[(_coconut.typing.Tuple[str, _coconut.typing.Optional[str]])] = [_piece(m, res) for m in _re.finditer(r"%[-_0^#]?\d*E?.|\s+|[^%\s]+", _expand_subs(locale, fmt), _re.DOTALL)]  #394 (line in Coconut source)
    return ("".join((r for r, _ in pieces)), [c for _, c in pieces if c is not None])  #395 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_format_re)  #391 (line in Coconut source)


if TYPE_CHECKING:  #398 (line in Coconut source)
    def _piece(m: _re.Match[str], res: T.Dict[str, str]) -> (_coconut.typing.Tuple[str, _coconut.typing.Optional[str]]):  #398 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #398 (line in Coconut source)
else:  #398 (line in Coconut source)
    @_coconut_match_params('0 m, res', {"m": '_re.Match[str]', "res": 'T.Dict[str, str]', "return": '(_coconut.typing.Tuple[str, _coconut.typing.Optional[str]])'})  #398 (line in Coconut source)
    def _piece(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #398 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #398 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #398 (line in Coconut source)

        if TYPE_CHECKING:  #398 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #398 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #398 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #398 (line in Coconut source)
        if not _coconut_match_check_3:  #400 (line in Coconut source)
            if TYPE_CHECKING:  #400 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_sentinel  #400 (line in Coconut source)
                m = _coconut_sentinel  #400 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("m" not in _coconut_match_kwargs):  #400 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_args[0]  #400 (line in Coconut source)
                if not _coconut_match_kwargs:  #400 (line in Coconut source)
                    _coconut_match_check_3 = True  #400 (line in Coconut source)
            if _coconut_match_check_3:  #400 (line in Coconut source)
                m = _coconut_match_set_name_m  #400 (line in Coconut source)
                if m.group(0).isspace() or m.group(0) in ("%t", "%n"):  #400 (line in Coconut source)

                    return (r"\s*", None)  #400 (line in Coconut source)
                else:  #400 (line in Coconut source)
                    _coconut_match_check_3 = False  #400 (line in Coconut source)

        if not _coconut_match_check_3:  #401 (line in Coconut source)
            if TYPE_CHECKING:  #401 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #401 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_sentinel  #401 (line in Coconut source)
                m = _coconut_sentinel  #401 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("m" not in _coconut_match_kwargs):  #401 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_args[0]  #401 (line in Coconut source)
                if not _coconut_match_kwargs:  #401 (line in Coconut source)
                    _coconut_match_check_3 = True  #401 (line in Coconut source)
            if _coconut_match_check_3:  #401 (line in Coconut source)
                m = _coconut_match_set_name_m  #401 (line in Coconut source)
                if m.group(0) == "%%":  #401 (line in Coconut source)

                    return ("%", None)  #401 (line in Coconut source)
                else:  #401 (line in Coconut source)
                    _coconut_match_check_3 = False  #401 (line in Coconut source)

        if not _coconut_match_check_3:  #402 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #402 (line in Coconut source)
            if TYPE_CHECKING:  #402 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #402 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_sentinel  #402 (line in Coconut source)
                _coconut_match_set_name_res = _coconut_sentinel  #402 (line in Coconut source)
                m = _coconut_sentinel  #402 (line in Coconut source)
                res = _coconut_sentinel  #402 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("res" in _coconut_match_kwargs)):  #402 (line in Coconut source)
                _coconut_match_temp_41 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #402 (line in Coconut source)
                _coconut_match_temp_42 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("res")  #402 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_temp_41  #402 (line in Coconut source)
                _coconut_match_set_name_res = _coconut_match_temp_42  #402 (line in Coconut source)
                if not _coconut_match_kwargs:  #402 (line in Coconut source)
                    _coconut_match_check_3 = True  #402 (line in Coconut source)
            if _coconut_match_check_3:  #402 (line in Coconut source)
                m = _coconut_match_set_name_m  #402 (line in Coconut source)
                res = _coconut_match_set_name_res  #402 (line in Coconut source)
                if m.group(0).startswith("%") and m.group(0)[-1] in res:  #402 (line in Coconut source)

                    return (res[m.group(0)[-1]], m.group(0)[-1])  #402 (line in Coconut source)
                else:  #402 (line in Coconut source)
                    _coconut_match_check_3 = False  #402 (line in Coconut source)

        if not _coconut_match_check_3:  #403 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #403 (line in Coconut source)
            if TYPE_CHECKING:  #403 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #403 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_sentinel  #403 (line in Coconut source)
                m = _coconut_sentinel  #403 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("m" not in _coconut_match_kwargs):  #403 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_args[0]  #403 (line in Coconut source)
                if not _coconut_match_kwargs:  #403 (line in Coconut source)
                    _coconut_match_check_3 = True  #403 (line in Coconut source)
            if _coconut_match_check_3:  #403 (line in Coconut source)
                m = _coconut_match_set_name_m  #403 (line in Coconut source)
                if m.group(0).startswith("%"):  #403 (line in Coconut source)

                    raise ValueError(f"parseTimeM: unknown specifier {m.group(0)!r}")  #404 (line in Coconut source)
                else:  #403 (line in Coconut source)
                    _coconut_match_check_3 = False  #403 (line in Coconut source)

        if not _coconut_match_check_3:  #405 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #405 (line in Coconut source)
            if TYPE_CHECKING:  #405 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #405 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_sentinel  #405 (line in Coconut source)
                m = _coconut_sentinel  #405 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("m" not in _coconut_match_kwargs):  #405 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_args[0]  #405 (line in Coconut source)
                if not _coconut_match_kwargs:  #405 (line in Coconut source)
                    _coconut_match_check_3 = True  #405 (line in Coconut source)
            if _coconut_match_check_3:  #405 (line in Coconut source)
                m = _coconut_match_set_name_m  #405 (line in Coconut source)

                return (_re.escape(m.group(0)), None)  #405 (line in Coconut source)



        if _coconut_match_check_3 is False:  #398 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _piece:', _coconut_match_args, _coconut_match_kwargs)  #398 (line in Coconut source)




def _lookup(fields: T.Dict[str, str], *letters: str) -> _coconut.typing.Optional[str]:  #408 (line in Coconut source)
    """The text parsed for the first of letters that was parsed."""  #409 (line in Coconut source)
    return next((fields[c] for c in letters if c in fields), None)  #410 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_lookup)  #408 (line in Coconut source)


@_coconut_tco  #413 (line in Coconut source)
def _index_of(name: str, names: _coconut.typing.Iterable[str]) -> int:  #413 (line in Coconut source)
    return _coconut_tail_call_of([n.lower() for n in names].index)(name.lower())  #413 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_index_of)  #413 (line in Coconut source)


if TYPE_CHECKING:  #416 (line in Coconut source)
    @_coconut_tco  #416 (line in Coconut source)
    def _zone(fields: T.Dict[str, str], locale: TimeLocale) -> _coconut.typing.Optional[TimeZone]:  #416 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #416 (line in Coconut source)
else:  #416 (line in Coconut source)
    @_coconut_tco  #416 (line in Coconut source)
    @_coconut_match_params('0 fields, locale', {"fields": 'T.Dict[str, str]', "locale": 'TimeLocale', "return": '_coconut.typing.Optional[TimeZone]'})  #417 (line in Coconut source)
    def _zone(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #416 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #416 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #416 (line in Coconut source)

        if TYPE_CHECKING:  #416 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #416 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #416 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #416 (line in Coconut source)
        if not _coconut_match_check_4:  #418 (line in Coconut source)
            if TYPE_CHECKING:  #418 (line in Coconut source)
                _coconut_match_set_name_fields = _coconut_sentinel  #418 (line in Coconut source)
                fields = _coconut_sentinel  #418 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("fields" not in _coconut_match_kwargs):  #418 (line in Coconut source)
                _coconut_match_set_name_fields = _coconut_match_args[0]  #418 (line in Coconut source)
                if not _coconut_match_kwargs:  #418 (line in Coconut source)
                    _coconut_match_check_4 = True  #418 (line in Coconut source)
            if _coconut_match_check_4:  #418 (line in Coconut source)
                fields = _coconut_match_set_name_fields  #418 (line in Coconut source)
                if "z" in fields or ("Z" in fields and fields["Z"][0] in "+-"):  #418 (line in Coconut source)

                    text = (fields.get("z") or fields["Z"]).replace(":", "")  #419 (line in Coconut source)
                    return _coconut_tail_call_of(minutesToTimeZone)((-1 if text[0] == "-" else 1) * (int(text[1:3]) * 60 + int(text[3:5])))  #420 (line in Coconut source)
                else:  #418 (line in Coconut source)
                    _coconut_match_check_4 = False  #418 (line in Coconut source)

        if not _coconut_match_check_4:  #421 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #421 (line in Coconut source)
            if TYPE_CHECKING:  #421 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #421 (line in Coconut source)
                _coconut_match_set_name_fields = _coconut_sentinel  #421 (line in Coconut source)
                _coconut_match_set_name_locale = _coconut_sentinel  #421 (line in Coconut source)
                fields = _coconut_sentinel  #421 (line in Coconut source)
                locale = _coconut_sentinel  #421 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("fields" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("locale" in _coconut_match_kwargs)):  #421 (line in Coconut source)
                _coconut_match_temp_43 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("fields")  #421 (line in Coconut source)
                _coconut_match_temp_44 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("locale")  #421 (line in Coconut source)
                _coconut_match_set_name_fields = _coconut_match_temp_43  #421 (line in Coconut source)
                _coconut_match_set_name_locale = _coconut_match_temp_44  #421 (line in Coconut source)
                if not _coconut_match_kwargs:  #421 (line in Coconut source)
                    _coconut_match_check_4 = True  #421 (line in Coconut source)
            if _coconut_match_check_4:  #421 (line in Coconut source)
                fields = _coconut_match_set_name_fields  #421 (line in Coconut source)
                locale = _coconut_match_set_name_locale  #421 (line in Coconut source)
                if "Z" in fields:  #421 (line in Coconut source)

                    name = fields["Z"]  #422 (line in Coconut source)
                    return utc if name.upper() in ("UTC", "Z") else next(  #423 (line in Coconut source)
                        (tz for tz in locale.knownTimeZones if tz.timeZoneName == name), None)  #424 (line in Coconut source)
                else:  #421 (line in Coconut source)
                    _coconut_match_check_4 = False  #421 (line in Coconut source)

        if not _coconut_match_check_4:  #426 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #426 (line in Coconut source)
            if TYPE_CHECKING:  #426 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #426 (line in Coconut source)
            if _coconut_match_args_len == 2:  #426 (line in Coconut source)
                if not _coconut_match_kwargs:  #426 (line in Coconut source)
                    _coconut_match_check_4 = True  #426 (line in Coconut source)
            if _coconut_match_check_4:  #426 (line in Coconut source)

                return None  #426 (line in Coconut source)



        if _coconut_match_check_4 is False:  #416 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _zone:', _coconut_match_args, _coconut_match_kwargs)  #416 (line in Coconut source)




if TYPE_CHECKING:  #429 (line in Coconut source)
    def _year(fields: T.Dict[str, str]) -> int:  #429 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #429 (line in Coconut source)
else:  #429 (line in Coconut source)
    @_coconut_match_params('0 fields', {"fields": 'T.Dict[str, str]', "return": 'int'})  #429 (line in Coconut source)
    def _year(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #429 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #429 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #429 (line in Coconut source)

        if TYPE_CHECKING:  #429 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #429 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #429 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #429 (line in Coconut source)
        if not _coconut_match_check_5:  #431 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #431 (line in Coconut source)
            if TYPE_CHECKING:  #431 (line in Coconut source)
                _coconut_match_set_name_fields = _coconut_sentinel  #431 (line in Coconut source)
                fields = _coconut_sentinel  #431 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("fields" in _coconut_match_kwargs)):  #431 (line in Coconut source)
                _coconut_match_temp_45 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("fields")  #431 (line in Coconut source)
                _coconut_match_set_name_fields = _coconut_match_temp_45  #431 (line in Coconut source)
                if not _coconut_match_kwargs:  #431 (line in Coconut source)
                    _coconut_match_check_5 = True  #431 (line in Coconut source)
            if _coconut_match_check_5:  #431 (line in Coconut source)
                fields = _coconut_match_set_name_fields  #431 (line in Coconut source)
                if "Y" in fields:  #431 (line in Coconut source)

                    return int(fields["Y"])  #431 (line in Coconut source)
                else:  #431 (line in Coconut source)
                    _coconut_match_check_5 = False  #431 (line in Coconut source)

        if not _coconut_match_check_5:  #432 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #432 (line in Coconut source)
            if TYPE_CHECKING:  #432 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #432 (line in Coconut source)
                _coconut_match_set_name_fields = _coconut_sentinel  #432 (line in Coconut source)
                fields = _coconut_sentinel  #432 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("fields" in _coconut_match_kwargs)):  #432 (line in Coconut source)
                _coconut_match_temp_46 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("fields")  #432 (line in Coconut source)
                _coconut_match_set_name_fields = _coconut_match_temp_46  #432 (line in Coconut source)
                if not _coconut_match_kwargs:  #432 (line in Coconut source)
                    _coconut_match_check_5 = True  #432 (line in Coconut source)
            if _coconut_match_check_5:  #432 (line in Coconut source)
                fields = _coconut_match_set_name_fields  #432 (line in Coconut source)
                if "y" in fields:  #432 (line in Coconut source)

                    return int(fields.get("C", "19" if int(fields["y"]) >= 69 else "20")) * 100 + int(  #432 (line in Coconut source)
                        fields["y"])  #433 (line in Coconut source)
                else:  #432 (line in Coconut source)
                    _coconut_match_check_5 = False  #432 (line in Coconut source)

        if not _coconut_match_check_5:  #435 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #435 (line in Coconut source)
            if TYPE_CHECKING:  #435 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #435 (line in Coconut source)
                _coconut_match_set_name_fields = _coconut_sentinel  #435 (line in Coconut source)
                fields = _coconut_sentinel  #435 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("fields" in _coconut_match_kwargs)):  #435 (line in Coconut source)
                _coconut_match_temp_47 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("fields")  #435 (line in Coconut source)
                _coconut_match_set_name_fields = _coconut_match_temp_47  #435 (line in Coconut source)
                if not _coconut_match_kwargs:  #435 (line in Coconut source)
                    _coconut_match_check_5 = True  #435 (line in Coconut source)
            if _coconut_match_check_5:  #435 (line in Coconut source)
                fields = _coconut_match_set_name_fields  #435 (line in Coconut source)
                if "C" in fields:  #435 (line in Coconut source)

                    return int(fields["C"]) * 100  #435 (line in Coconut source)
                else:  #435 (line in Coconut source)
                    _coconut_match_check_5 = False  #435 (line in Coconut source)

        if not _coconut_match_check_5:  #436 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #436 (line in Coconut source)
            if TYPE_CHECKING:  #436 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #436 (line in Coconut source)
            if _coconut_match_args_len == 1:  #436 (line in Coconut source)
                if not _coconut_match_kwargs:  #436 (line in Coconut source)
                    _coconut_match_check_5 = True  #436 (line in Coconut source)
            if _coconut_match_check_5:  #436 (line in Coconut source)

                return 1970  #436 (line in Coconut source)



        if _coconut_match_check_5 is False:  #429 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _year:', _coconut_match_args, _coconut_match_kwargs)  #429 (line in Coconut source)




if TYPE_CHECKING:  #439 (line in Coconut source)
    @_coconut_tco  #439 (line in Coconut source)
    def _day(fields: T.Dict[str, str], locale: TimeLocale) -> Maybe:  #439 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #439 (line in Coconut source)
else:  #439 (line in Coconut source)
    @_coconut_tco  #439 (line in Coconut source)
    @_coconut_match_params('0 fields, locale', {"fields": 'T.Dict[str, str]', "locale": 'TimeLocale', "return": 'Maybe'})  #440 (line in Coconut source)
    def _day(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #439 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #439 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #439 (line in Coconut source)

        if TYPE_CHECKING:  #439 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #439 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #439 (line in Coconut source)
        if not _coconut_match_check_6:  #441 (line in Coconut source)
            if TYPE_CHECKING:  #441 (line in Coconut source)
                _coconut_match_set_name_fields = _coconut_sentinel  #441 (line in Coconut source)
                fields = _coconut_sentinel  #441 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("fields" not in _coconut_match_kwargs):  #441 (line in Coconut source)
                _coconut_match_set_name_fields = _coconut_match_args[0]  #441 (line in Coconut source)
                if not _coconut_match_kwargs:  #441 (line in Coconut source)
                    _coconut_match_check_6 = True  #441 (line in Coconut source)
            if _coconut_match_check_6:  #441 (line in Coconut source)
                fields = _coconut_match_set_name_fields  #441 (line in Coconut source)
                if "G" in fields or "V" in fields:  #441 (line in Coconut source)

                    year = (  #442 (line in Coconut source)
                        int(fields["G"])  #443 (line in Coconut source)
                        if "G" in fields  #444 (line in Coconut source)
                        else int(fields.get("f", "19" if int(fields.get("g", "70")) >= 69 else "20")) * 100  #445 (line in Coconut source)
                        + int(fields.get("g", "70")))  #446 (line in Coconut source)
                    return _coconut_tail_call_of(Just)(fromWeekDate(year, int(fields.get("V", "1")), int(fields.get("u", "1"))))  #448 (line in Coconut source)
                else:  #441 (line in Coconut source)
                    _coconut_match_check_6 = False  #441 (line in Coconut source)

        if not _coconut_match_check_6:  #449 (line in Coconut source)
            if TYPE_CHECKING:  #449 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #449 (line in Coconut source)
                _coconut_match_set_name_fields = _coconut_sentinel  #449 (line in Coconut source)
                fields = _coconut_sentinel  #449 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("fields" not in _coconut_match_kwargs):  #449 (line in Coconut source)
                _coconut_match_set_name_fields = _coconut_match_args[0]  #449 (line in Coconut source)
                if not _coconut_match_kwargs:  #449 (line in Coconut source)
                    _coconut_match_check_6 = True  #449 (line in Coconut source)
            if _coconut_match_check_6:  #449 (line in Coconut source)
                fields = _coconut_match_set_name_fields  #449 (line in Coconut source)
                if "j" in fields:  #449 (line in Coconut source)

                    return _coconut_tail_call_of(fromOrdinalDateValid)(_year(fields), int(fields["j"]))  #449 (line in Coconut source)
                else:  #449 (line in Coconut source)
                    _coconut_match_check_6 = False  #449 (line in Coconut source)

        if not _coconut_match_check_6:  #450 (line in Coconut source)
            if TYPE_CHECKING:  #450 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #450 (line in Coconut source)
                _coconut_match_set_name_fields = _coconut_sentinel  #450 (line in Coconut source)
                _coconut_match_set_name_locale = _coconut_sentinel  #450 (line in Coconut source)
                fields = _coconut_sentinel  #450 (line in Coconut source)
                locale = _coconut_sentinel  #450 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("fields" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("locale" in _coconut_match_kwargs)):  #450 (line in Coconut source)
                _coconut_match_temp_48 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("fields")  #450 (line in Coconut source)
                _coconut_match_temp_49 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("locale")  #450 (line in Coconut source)
                _coconut_match_set_name_fields = _coconut_match_temp_48  #450 (line in Coconut source)
                _coconut_match_set_name_locale = _coconut_match_temp_49  #450 (line in Coconut source)
                if not _coconut_match_kwargs:  #450 (line in Coconut source)
                    _coconut_match_check_6 = True  #450 (line in Coconut source)
            if _coconut_match_check_6:  #450 (line in Coconut source)
                fields = _coconut_match_set_name_fields  #450 (line in Coconut source)
                locale = _coconut_match_set_name_locale  #450 (line in Coconut source)

                month = (  #451 (line in Coconut source)
                    _index_of(fields["B"], [n for n, _ in locale.months]) + 1 if "B" in fields  #452 (line in Coconut source)
                    else _index_of(  #453 (line in Coconut source)
                        _lookup(fields, "b", "h") or "", [a for _, a in locale.months]  #454 (line in Coconut source)
                    ) + 1 if "b" in fields or "h" in fields  #455 (line in Coconut source)
                    else int(fields.get("m", "1")))  #456 (line in Coconut source)
                return _coconut_tail_call_of(fromGregorianValid)(_year(fields), month, int(_lookup(fields, "d", "e") or "1"))  #458 (line in Coconut source)



        if _coconut_match_check_6 is False:  #439 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _day:', _coconut_match_args, _coconut_match_kwargs)  #439 (line in Coconut source)




def _seconds(fields: T.Dict[str, str]) -> _Fraction:  #461 (line in Coconut source)
    _coconut_where_digits_0 = fields["q"] if "q" in fields else fields.get("Q", "").lstrip(".")  #463 (line in Coconut source)
    _coconut_where_fraction_0 = _Fraction(int(_coconut_where_digits_0[:12].ljust(12, "0")), _PICO) if _coconut_where_digits_0 else _Fraction(0)  #464 (line in Coconut source)


    return _Fraction(int(fields.get("S", "0"))) + _coconut_where_fraction_0  #462 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_seconds)  #461 (line in Coconut source)


if TYPE_CHECKING:  #467 (line in Coconut source)
    @_coconut_tco  #467 (line in Coconut source)
    def _time_of_day(fields: T.Dict[str, str], locale: TimeLocale) -> Maybe:  #467 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #467 (line in Coconut source)
else:  #467 (line in Coconut source)
    @_coconut_tco  #467 (line in Coconut source)
    @_coconut_match_params('0 fields, locale', {"fields": 'T.Dict[str, str]', "locale": 'TimeLocale', "return": 'Maybe'})  #468 (line in Coconut source)
    def _time_of_day(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #467 (line in Coconut source)

        _coconut_match_check_7 = False  # type: _coconut.bool  #467 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #467 (line in Coconut source)

        if TYPE_CHECKING:  #467 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #467 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #467 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #467 (line in Coconut source)
        if not _coconut_match_check_7:  #469 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #469 (line in Coconut source)
            if TYPE_CHECKING:  #469 (line in Coconut source)
                _coconut_match_set_name_fields = _coconut_sentinel  #469 (line in Coconut source)
                _coconut_match_set_name_locale = _coconut_sentinel  #469 (line in Coconut source)
                fields = _coconut_sentinel  #469 (line in Coconut source)
                locale = _coconut_sentinel  #469 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("fields" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("locale" in _coconut_match_kwargs)):  #469 (line in Coconut source)
                _coconut_match_temp_50 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("fields")  #469 (line in Coconut source)
                _coconut_match_temp_51 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("locale")  #469 (line in Coconut source)
                _coconut_match_set_name_fields = _coconut_match_temp_50  #469 (line in Coconut source)
                _coconut_match_set_name_locale = _coconut_match_temp_51  #469 (line in Coconut source)
                if not _coconut_match_kwargs:  #469 (line in Coconut source)
                    _coconut_match_check_7 = True  #469 (line in Coconut source)
            if _coconut_match_check_7:  #469 (line in Coconut source)
                fields = _coconut_match_set_name_fields  #469 (line in Coconut source)
                locale = _coconut_match_set_name_locale  #469 (line in Coconut source)
                if "p" in fields or "P" in fields:  #469 (line in Coconut source)

                    pm = _index_of(_lookup(fields, "p", "P") or "", locale.amPm) == 1  #470 (line in Coconut source)
                    hour12 = int(_lookup(fields, "I", "l", "H", "k") or "12")  #471 (line in Coconut source)
                    if 1 <= hour12 <= 12:  #474 (line in Coconut source)
                        return _coconut_tail_call_of(_valid_time_of_day)(  #472 (line in Coconut source)
                            hour12 % 12 + (12 if pm else 0), int(fields.get("M", "0")), _seconds(fields))  #473 (line in Coconut source)
                    return nothing  #474 (line in Coconut source)
                else:  #469 (line in Coconut source)
                    _coconut_match_check_7 = False  #469 (line in Coconut source)

        if not _coconut_match_check_7:  #475 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #475 (line in Coconut source)
            if TYPE_CHECKING:  #475 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #475 (line in Coconut source)
                _coconut_match_set_name_fields = _coconut_sentinel  #475 (line in Coconut source)
                fields = _coconut_sentinel  #475 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("fields" not in _coconut_match_kwargs):  #475 (line in Coconut source)
                _coconut_match_set_name_fields = _coconut_match_args[0]  #475 (line in Coconut source)
                if not _coconut_match_kwargs:  #475 (line in Coconut source)
                    _coconut_match_check_7 = True  #475 (line in Coconut source)
            if _coconut_match_check_7:  #475 (line in Coconut source)
                fields = _coconut_match_set_name_fields  #475 (line in Coconut source)

                return _coconut_tail_call_of(_valid_time_of_day)(  #475 (line in Coconut source)
                    int(_lookup(fields, "H", "k", "I", "l") or "0"), int(fields.get("M", "0")), _seconds(fields))  #476 (line in Coconut source)



        if _coconut_match_check_7 is False:  #467 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _time_of_day:', _coconut_match_args, _coconut_match_kwargs)  #467 (line in Coconut source)




@_coconut_tco  #480 (line in Coconut source)
def _valid_time_of_day(h: int, m: int, s: _Fraction) -> Maybe:  #480 (line in Coconut source)
    if 0 <= h <= 23 and 0 <= m <= 59 and 0 <= s < 61:  #483 (line in Coconut source)
        return _coconut_tail_call_of(Just)(  #481 (line in Coconut source)
            TimeOfDay(h, m, s if s.denominator != 1 else int(s)))  #482 (line in Coconut source)
    return nothing  #483 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_valid_time_of_day)  #480 (line in Coconut source)


@_coconut_tco  #486 (line in Coconut source)
def _local_time(fields: T.Dict[str, str], locale: TimeLocale) -> Maybe:  #486 (line in Coconut source)
    return _coconut_tail_call_of((bind))(_day(fields, locale), (lambda day: (fmap)(_coconut_partial(LocalTime, day), _time_of_day(fields, locale))))  #487 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_local_time)  #486 (line in Coconut source)


if TYPE_CHECKING:  #490 (line in Coconut source)
    @_coconut_tco  #490 (line in Coconut source)
    def _build(tp: T.Any, fields: T.Dict[str, str], locale: TimeLocale) -> Maybe:  #490 (line in Coconut source)
        """The value of type tp that the parsed fields describe, or Nothing."""  #490 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #490 (line in Coconut source)
else:  #490 (line in Coconut source)
    @_coconut_tco  #490 (line in Coconut source)
    @_coconut_match_params('0 tp, fields, locale', {"tp": 'T.Any', "fields": 'T.Dict[str, str]', "locale": 'TimeLocale', "return": 'Maybe'})  #491 (line in Coconut source)
    def _build(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #490 (line in Coconut source)
        """The value of type tp that the parsed fields describe, or Nothing."""  #490 (line in Coconut source)

        _coconut_match_check_8 = False  # type: _coconut.bool  #490 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #490 (line in Coconut source)

        if TYPE_CHECKING:  #490 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #490 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #490 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #490 (line in Coconut source)
        if not _coconut_match_check_8:  #493 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #493 (line in Coconut source)
            if TYPE_CHECKING:  #493 (line in Coconut source)
                _coconut_match_set_name_fields = _coconut_sentinel  #493 (line in Coconut source)
                _coconut_match_set_name_locale = _coconut_sentinel  #493 (line in Coconut source)
                fields = _coconut_sentinel  #493 (line in Coconut source)
                locale = _coconut_sentinel  #493 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("fields" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("locale" in _coconut_match_kwargs)):  #493 (line in Coconut source)
                if _coconut_match_args[0] == Day:  #493 (line in Coconut source)
                    _coconut_match_temp_52 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("fields")  #493 (line in Coconut source)
                    _coconut_match_temp_53 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("locale")  #493 (line in Coconut source)
                    _coconut_match_set_name_fields = _coconut_match_temp_52  #493 (line in Coconut source)
                    _coconut_match_set_name_locale = _coconut_match_temp_53  #493 (line in Coconut source)
                    if not _coconut_match_kwargs:  #493 (line in Coconut source)
                        _coconut_match_check_8 = True  #493 (line in Coconut source)
            if _coconut_match_check_8:  #493 (line in Coconut source)
                fields = _coconut_match_set_name_fields  #493 (line in Coconut source)
                locale = _coconut_match_set_name_locale  #493 (line in Coconut source)

                return _coconut_tail_call_of(_day)(fields, locale)  #493 (line in Coconut source)

        if not _coconut_match_check_8:  #494 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #494 (line in Coconut source)
            if TYPE_CHECKING:  #494 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #494 (line in Coconut source)
                _coconut_match_set_name_fields = _coconut_sentinel  #494 (line in Coconut source)
                _coconut_match_set_name_locale = _coconut_sentinel  #494 (line in Coconut source)
                fields = _coconut_sentinel  #494 (line in Coconut source)
                locale = _coconut_sentinel  #494 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("fields" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("locale" in _coconut_match_kwargs)):  #494 (line in Coconut source)
                if _coconut_match_args[0] == TimeOfDay:  #494 (line in Coconut source)
                    _coconut_match_temp_54 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("fields")  #494 (line in Coconut source)
                    _coconut_match_temp_55 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("locale")  #494 (line in Coconut source)
                    _coconut_match_set_name_fields = _coconut_match_temp_54  #494 (line in Coconut source)
                    _coconut_match_set_name_locale = _coconut_match_temp_55  #494 (line in Coconut source)
                    if not _coconut_match_kwargs:  #494 (line in Coconut source)
                        _coconut_match_check_8 = True  #494 (line in Coconut source)
            if _coconut_match_check_8:  #494 (line in Coconut source)
                fields = _coconut_match_set_name_fields  #494 (line in Coconut source)
                locale = _coconut_match_set_name_locale  #494 (line in Coconut source)

                return _coconut_tail_call_of(_time_of_day)(fields, locale)  #494 (line in Coconut source)

        if not _coconut_match_check_8:  #495 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #495 (line in Coconut source)
            if TYPE_CHECKING:  #495 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #495 (line in Coconut source)
                _coconut_match_set_name_fields = _coconut_sentinel  #495 (line in Coconut source)
                _coconut_match_set_name_locale = _coconut_sentinel  #495 (line in Coconut source)
                fields = _coconut_sentinel  #495 (line in Coconut source)
                locale = _coconut_sentinel  #495 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("fields" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("locale" in _coconut_match_kwargs)):  #495 (line in Coconut source)
                if _coconut_match_args[0] == LocalTime:  #495 (line in Coconut source)
                    _coconut_match_temp_56 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("fields")  #495 (line in Coconut source)
                    _coconut_match_temp_57 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("locale")  #495 (line in Coconut source)
                    _coconut_match_set_name_fields = _coconut_match_temp_56  #495 (line in Coconut source)
                    _coconut_match_set_name_locale = _coconut_match_temp_57  #495 (line in Coconut source)
                    if not _coconut_match_kwargs:  #495 (line in Coconut source)
                        _coconut_match_check_8 = True  #495 (line in Coconut source)
            if _coconut_match_check_8:  #495 (line in Coconut source)
                fields = _coconut_match_set_name_fields  #495 (line in Coconut source)
                locale = _coconut_match_set_name_locale  #495 (line in Coconut source)

                return _coconut_tail_call_of(_local_time)(fields, locale)  #495 (line in Coconut source)

        if not _coconut_match_check_8:  #496 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #496 (line in Coconut source)
            if TYPE_CHECKING:  #496 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #496 (line in Coconut source)
                _coconut_match_set_name_fields = _coconut_sentinel  #496 (line in Coconut source)
                _coconut_match_set_name_locale = _coconut_sentinel  #496 (line in Coconut source)
                fields = _coconut_sentinel  #496 (line in Coconut source)
                locale = _coconut_sentinel  #496 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("fields" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("locale" in _coconut_match_kwargs)):  #496 (line in Coconut source)
                if _coconut_match_args[0] == TimeZone:  #496 (line in Coconut source)
                    _coconut_match_temp_58 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("fields")  #496 (line in Coconut source)
                    _coconut_match_temp_59 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("locale")  #496 (line in Coconut source)
                    _coconut_match_set_name_fields = _coconut_match_temp_58  #496 (line in Coconut source)
                    _coconut_match_set_name_locale = _coconut_match_temp_59  #496 (line in Coconut source)
                    if not _coconut_match_kwargs:  #496 (line in Coconut source)
                        _coconut_match_check_8 = True  #496 (line in Coconut source)
            if _coconut_match_check_8:  #496 (line in Coconut source)
                fields = _coconut_match_set_name_fields  #496 (line in Coconut source)
                locale = _coconut_match_set_name_locale  #496 (line in Coconut source)

                zone = _zone(fields, locale)  #497 (line in Coconut source)
                if zone is not None:  #498 (line in Coconut source)
                    return _coconut_tail_call_of(Just)(zone)  #498 (line in Coconut source)
                return nothing  #498 (line in Coconut source)

        if not _coconut_match_check_8:  #499 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #499 (line in Coconut source)
            if TYPE_CHECKING:  #499 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #499 (line in Coconut source)
                _coconut_match_set_name_fields = _coconut_sentinel  #499 (line in Coconut source)
                _coconut_match_set_name_locale = _coconut_sentinel  #499 (line in Coconut source)
                fields = _coconut_sentinel  #499 (line in Coconut source)
                locale = _coconut_sentinel  #499 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("fields" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("locale" in _coconut_match_kwargs)):  #499 (line in Coconut source)
                if _coconut_match_args[0] == UTCTime:  #499 (line in Coconut source)
                    _coconut_match_temp_60 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("fields")  #499 (line in Coconut source)
                    _coconut_match_temp_61 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("locale")  #499 (line in Coconut source)
                    _coconut_match_set_name_fields = _coconut_match_temp_60  #499 (line in Coconut source)
                    _coconut_match_set_name_locale = _coconut_match_temp_61  #499 (line in Coconut source)
                    if not _coconut_match_kwargs:  #499 (line in Coconut source)
                        _coconut_match_check_8 = True  #499 (line in Coconut source)
            if _coconut_match_check_8:  #499 (line in Coconut source)
                fields = _coconut_match_set_name_fields  #499 (line in Coconut source)
                locale = _coconut_match_set_name_locale  #499 (line in Coconut source)

                if "s" in fields:  #502 (line in Coconut source)
                    return _coconut_tail_call_of(Just)(  #500 (line in Coconut source)
                            posixSecondsToUTCTime(int(fields["s"]) + _seconds({"Q": fields["Q"]} if "Q" in fields else {})))  #501 (line in Coconut source)
                return (fmap)(  #503 (line in Coconut source)
                        lambda zt: localTimeToUTC(zt.zonedTimeZone, zt.zonedTimeToLocalTime),  #504 (line in Coconut source)
                    _build(ZonedTime, fields, locale))  #503 (line in Coconut source)

        if not _coconut_match_check_8:  #507 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #507 (line in Coconut source)
            if TYPE_CHECKING:  #507 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #507 (line in Coconut source)
                _coconut_match_set_name_fields = _coconut_sentinel  #507 (line in Coconut source)
                _coconut_match_set_name_locale = _coconut_sentinel  #507 (line in Coconut source)
                fields = _coconut_sentinel  #507 (line in Coconut source)
                locale = _coconut_sentinel  #507 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("fields" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("locale" in _coconut_match_kwargs)):  #507 (line in Coconut source)
                if _coconut_match_args[0] == ZonedTime:  #507 (line in Coconut source)
                    _coconut_match_temp_62 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("fields")  #507 (line in Coconut source)
                    _coconut_match_temp_63 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("locale")  #507 (line in Coconut source)
                    _coconut_match_set_name_fields = _coconut_match_temp_62  #507 (line in Coconut source)
                    _coconut_match_set_name_locale = _coconut_match_temp_63  #507 (line in Coconut source)
                    if not _coconut_match_kwargs:  #507 (line in Coconut source)
                        _coconut_match_check_8 = True  #507 (line in Coconut source)
            if _coconut_match_check_8:  #507 (line in Coconut source)
                fields = _coconut_match_set_name_fields  #507 (line in Coconut source)
                locale = _coconut_match_set_name_locale  #507 (line in Coconut source)

                zone = _zone(fields, locale)  #508 (line in Coconut source)
                return nothing if zone is None and ("Z" in fields or "z" in fields) else (fmap)(  #509 (line in Coconut source)
                    lambda lt: ZonedTime(lt, zone or utc),  #510 (line in Coconut source)
                    _local_time(fields, locale))  #509 (line in Coconut source)

        if not _coconut_match_check_8:  #512 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #512 (line in Coconut source)
            if TYPE_CHECKING:  #512 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #512 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_sentinel  #512 (line in Coconut source)
                tp = _coconut_sentinel  #512 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("tp" not in _coconut_match_kwargs):  #512 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_args[0]  #512 (line in Coconut source)
                if not _coconut_match_kwargs:  #512 (line in Coconut source)
                    _coconut_match_check_8 = True  #512 (line in Coconut source)
            if _coconut_match_check_8:  #512 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #512 (line in Coconut source)

                raise TypeError(f"parseTimeM: can't parse a {tp!r}")  #513 (line in Coconut source)



        if _coconut_match_check_8 is False:  #490 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _build:', _coconut_match_args, _coconut_match_kwargs)  #490 (line in Coconut source)




@_coconut_tco  #516 (line in Coconut source)
def _fields(accept_ws: bool, locale: TimeLocale, fmt: str, s: str) -> Maybe[T.Dict[str, str]]:  #516 (line in Coconut source)
    """The text that each specifier in fmt parsed."""  #517 (line in Coconut source)
    regex, letters = _format_re(locale, fmt)  #518 (line in Coconut source)
    found = _re.fullmatch((r"\s*" if accept_ws else "") + regex + (r"\s*" if accept_ws else ""), s, _re.IGNORECASE)  #519 (line in Coconut source)
    if found is not None:  #520 (line in Coconut source)
        return _coconut_tail_call_of(Just)({c: text.strip() for c, text in zip(letters, found.groups())})  #520 (line in Coconut source)
    return nothing  #520 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fields)  #516 (line in Coconut source)


@_coconut_tco  #523 (line in Coconut source)
def _parse(tp: T.Any, accept_ws: bool, locale: TimeLocale, pairs: _coconut.typing.Iterable[(_coconut.typing.Tuple[str, str])]) -> Maybe:  #523 (line in Coconut source)
    """What all the formats and the strings they parse describe together."""  #524 (line in Coconut source)
    return _coconut_tail_call_of((bind))(_coconut_lambda_partial(traverse, lambda pair: _fields(accept_ws, locale, *pair))(list(pairs)),  #525 (line in Coconut source)
        (lambda found: _build(unalias(tp), dict(flatten((fields.items() for fields in found))), locale)))  #526 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse)  #523 (line in Coconut source)


@_coconut_tco  #530 (line in Coconut source)
def parseTimeM(tp: T.Any, accept_ws: bool, locale: TimeLocale, fmt: str, s: str) -> T.Any:  #530 (line in Coconut source)
    """
    parseTimeM :: (MonadFail m, ParseTime t) => Bool -> TimeLocale -> String -> String -> m t
    -- parses s with fmt as a tp (Day, TimeOfDay, LocalTime, TimeZone,
    --  ZonedTime, or UTCTime), giving pure(value) or fail(message); with
    --  accept_ws, s can have leading and trailing whitespace
    """  #536 (line in Coconut source)
    result = _parse(tp, accept_ws, locale, [(fmt, s),])  #537 (line in Coconut source)
    if (isinstance)(result, Just):  #538 (line in Coconut source)
        return _coconut_tail_call_of(pure)(result.x)  #538 (line in Coconut source)
    return _coconut_tail_call_of(fail)(f"parseTimeM: no parse of {s!r}")  #538 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseTimeM)  #530 (line in Coconut source)


@_coconut_tco  #541 (line in Coconut source)
def parseTimeOrError(tp: T.Any, accept_ws: bool, locale: TimeLocale, fmt: str, s: str) -> T.Any:  #541 (line in Coconut source)
    """
    parseTimeOrError :: ParseTime t => Bool -> TimeLocale -> String -> String -> t
    -- parseTimeM, raising ValueError when s doesn't parse
    """  #545 (line in Coconut source)
    result = _parse(tp, accept_ws, locale, [(fmt, s),])  #546 (line in Coconut source)
    if (isinstance)(result, Just):  #547 (line in Coconut source)
        return result.x  #547 (line in Coconut source)
    return _coconut_tail_call_of(_no_parse)(s)  #547 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseTimeOrError)  #541 (line in Coconut source)


def _no_parse(s: str) -> T.NoReturn:  #550 (line in Coconut source)
    raise ValueError(f"parseTimeOrError: no parse of {s!r}")  #551 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_no_parse)  #550 (line in Coconut source)


@_coconut_tco  #554 (line in Coconut source)
def parseTimeMultipleM(tp: T.Any, accept_ws: bool, locale: TimeLocale, pairs: _coconut.typing.Iterable[(_coconut.typing.Tuple[str, str])]) -> T.Any:  #554 (line in Coconut source)
    """
    parseTimeMultipleM :: (MonadFail m, ParseTime t) => Bool -> TimeLocale -> [(String, String)] -> m t
    -- parses several (format, input) pairs that each give part of the time
    """  #558 (line in Coconut source)
    result = _parse(tp, accept_ws, locale, pairs)  #559 (line in Coconut source)
    if (isinstance)(result, Just):  #560 (line in Coconut source)
        return _coconut_tail_call_of(pure)(result.x)  #560 (line in Coconut source)
    return _coconut_tail_call_of(fail)("parseTimeMultipleM: no parse")  #560 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseTimeMultipleM)  #554 (line in Coconut source)


def readSTime(tp: T.Any, accept_ws: bool, locale: TimeLocale, fmt: str, s: str) -> T.List[(_coconut.typing.Tuple[T.Any, str])]:  #563 (line in Coconut source)
    """
    readSTime :: ParseTime t => Bool -> TimeLocale -> String -> ReadS t
    -- parses the start of s (with leading whitespace, if accept_ws), giving
    --  each result with what's left
    """  #568 (line in Coconut source)
    start = len(s) - len(s.lstrip()) if accept_ws else 0  #569 (line in Coconut source)
    results = [(_parse(tp, False, locale, [(fmt, s[start:end]),]), s[end:]) for end in range(start, len(s) + 1)]  #570 (line in Coconut source)
    return [(r.x, rest) for r, rest in results if (isinstance)(r, Just)]  #571 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readSTime)  #563 (line in Coconut source)


@_coconut_tco  #574 (line in Coconut source)
def readPTime(tp: T.Any, accept_ws: bool, locale: TimeLocale, fmt: str) -> ReadP:  #574 (line in Coconut source)
    """
    readPTime :: ParseTime t => Bool -> TimeLocale -> String -> ReadP t
    """  #577 (line in Coconut source)
    return _coconut_tail_call_of(readS_to_P)(_coconut_partial(readSTime, tp, accept_ws, locale, fmt))  #578 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readPTime)  #574 (line in Coconut source)


def iso8601DateFormat(time_format: Maybe[str]) -> str:  #581 (line in Coconut source)
    """
    iso8601DateFormat :: Maybe String -> String
    -- %Y-%m-%d, and T and time_format if there is one
    """  #585 (line in Coconut source)
    return "%Y-%m-%d" + maybe("", (_coconut_left_section(_coconut.operator.add, "T")), time_format)  #586 (line in Coconut source)


#: rfc822DateFormat :: String
if not TYPE_CHECKING: _coconut_lazy_annotate_def(iso8601DateFormat)  #581 (line in Coconut source)


rfc822DateFormat: str = "%a, %_d %b %Y %H:%M:%S %Z"  #590 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #590 (line in Coconut source)


__all__ = [  #593 (line in Coconut source)
    "TimeLocale",  #594 (line in Coconut source)
    "defaultTimeLocale",  #595 (line in Coconut source)
    "formatTime",  #596 (line in Coconut source)
    "parseTimeM",  #597 (line in Coconut source)
    "parseTimeOrError",  #598 (line in Coconut source)
    "parseTimeMultipleM",  #599 (line in Coconut source)
    "readSTime",  #600 (line in Coconut source)
    "readPTime",  #601 (line in Coconut source)
    "iso8601DateFormat",  #602 (line in Coconut source)
    "rfc822DateFormat"]  #603 (line in Coconut source)
