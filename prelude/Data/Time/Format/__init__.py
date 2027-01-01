#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xfae0bf1b

# Compiled with Coconut version 3.4.0-post_dev140
# This file was compiled from ../../../../prelude-source/Data/Time/Format/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Time.Format: formatting and parsing times with strftime-style
format strings (the time package; see also Data.Time.Format.ISO8601).

    formatTime(defaultTimeLocale, "%A, %B %-d %Y at %H:%M", t)
    day = parseTimeM(Day, True, defaultTimeLocale, "%Y-%m-%d", "2024-01-05")
    day `asTypeOf` nothing == Just(fromGregorian(2024, 1, 5))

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
    _coconut_header_info = ('3.4.0-post_dev140', '39', True)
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



import datetime as _datetime  #27 (line in Coconut source)
if TYPE_CHECKING:  #28 (line in Coconut source)
    import typing as T  #28 (line in Coconut source)
else:  #28 (line in Coconut source)
    try:  #28 (line in Coconut source)
        T = _coconut.typing  #28 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #28 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #28 (line in Coconut source)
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


class TimeLocale(_coconut.NamedTuple("TimeLocale", [("wDays", 'T.List[(_coconut.typing.Tuple[str, str])]'), ("months", 'T.List[(_coconut.typing.Tuple[str, str])]'), ("amPm", '(_coconut.typing.Tuple[str, str])'), ("dateTimeFmt", 'str'), ("dateFmt", 'str'), ("timeFmt", 'str'), ("time12Fmt", 'str'), ("knownTimeZones", 'T.List[TimeZone]')])):  #75 (line in Coconut source)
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
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #75 (line in Coconut source)
    def __hash__(self):  #75 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #75 (line in Coconut source)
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


class _Parts(_coconut.NamedTuple("_Parts", [("day_", '_coconut.typing.Optional[Day]'), ("tod_", '_coconut.typing.Optional[TimeOfDay]'), ("zone_", '_coconut.typing.Optional[TimeZone]'), ("posix_", '_coconut.typing.Optional[NominalDiffTime]')])):  #136 (line in Coconut source)
    """The parts of a time that the specifiers can show (a specifier for a part that's missing raises TypeError)."""  #137 (line in Coconut source)
    __slots__ = ()  #136 (line in Coconut source)
    _coconut_is_data = True  #136 (line in Coconut source)
    __match_args__ = ('day_', 'tod_', 'zone_', 'posix_')  #136 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #136 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #136 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #136 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #136 (line in Coconut source)
    def __eq__(self, other):  #136 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #136 (line in Coconut source)
    def __hash__(self):  #136 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #136 (line in Coconut source)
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
            _coconut_case_months_0 = _coconut.data_fields_tuple(_coconut.fields_of(CalendarDiffDays)(t))[0]  #176 (line in Coconut source)
            days = _coconut.data_fields_tuple(_coconut.fields_of(CalendarDiffDays)(t))[1]  #176 (line in Coconut source)
            return _Duration(_coconut_case_months_0, days * 86400 * _PICO)  #176 (line in Coconut source)
        if _coconut.isinstance(t, CalendarDiffTime):  #177 (line in Coconut source)
            _coconut_case_months_1 = _coconut.data_fields_tuple(_coconut.fields_of(CalendarDiffTime)(t))[0]  #177 (line in Coconut source)
            _coconut_case_t_2 = _coconut.data_fields_tuple(_coconut.fields_of(CalendarDiffTime)(t))[1]  #177 (line in Coconut source)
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
            _coconut_where_minutes_0 = round((_coconut_case_t_10.utcoffset() or _datetime.timedelta()).total_seconds() / 60)  #194 (line in Coconut source)
            return _parts(  #191 (line in Coconut source)
                ZonedTime(_local(_coconut_case_t_10), TimeZone(_coconut_where_minutes_0, False, _coconut_case_t_10.tzname() or "")))  #192 (line in Coconut source)

        _coconut_case_instance_9 = _coconut.instance_of(_datetime.date, _coconut.typing.cast(_datetime.date, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #195 (line in Coconut source)
        if _coconut.is_instance(t, _coconut_case_instance_9):  #195 (line in Coconut source)
            _coconut_case_t_11 = _coconut_sentinel  #195 (line in Coconut source)
            return _parts(fromGregorian(_coconut_case_t_11.year, _coconut_case_t_11.month, _coconut_case_t_11.day))  #195 (line in Coconut source)
        _coconut_case_instance_10 = _coconut.instance_of(_datetime.time, _coconut.typing.cast(_datetime.time, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #196 (line in Coconut source)
        if _coconut.is_instance(t, _coconut_case_instance_10):  #196 (line in Coconut source)
            _coconut_case_t_12 = _coconut_sentinel  #196 (line in Coconut source)
            return _parts(_tod_of(_coconut_case_t_12))  #196 (line in Coconut source)
        _coconut_case_t_13 = _coconut_sentinel  #197 (line in Coconut source)
        raise TypeError(f"formatTime: can't format a {type(_coconut_case_t_13).__name__}")  #198 (line in Coconut source)


else:  #172 (line in Coconut source)
    @_coconut_tco  #172 (line in Coconut source)
    @_coconut_match_params('0 t', {"t": 'T.Any', "return": 'T.Any'})  #172 (line in Coconut source)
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
                    if _coconut.isinstance(_coconut_match_temp_2, CalendarDiffDays if TYPE_CHECKING or _coconut_type(CalendarDiffDays) is _coconut_type else _coconut_checkable(CalendarDiffDays)):  #176 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, CalendarDiffDays, 'CalendarDiffDays', 2)  # type: _coconut_matched_fields  #176 (line in Coconut source)
                        if _coconut_match_temp_3 is not None:  #176 (line in Coconut source)
                            _coconut_match_set_name_months = _coconut_match_temp_3[0]  #176 (line in Coconut source)
                            _coconut_match_set_name_days = _coconut_match_temp_3[1]  #176 (line in Coconut source)
                            if not _coconut_match_kwargs:  #176 (line in Coconut source)
                                _coconut_match_check_0 = True  #176 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_3 is None:  #176 (line in Coconut source)
                            _coconut_match_check_0 = None  #176 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_2, CalendarDiffDays, 'CalendarDiffDays', 2, ())  #176 (line in Coconut source)
                if _coconut_match_check_0:  #176 (line in Coconut source)
                    months = _coconut_match_set_name_months  #176 (line in Coconut source)
                    days = _coconut_match_set_name_days  #176 (line in Coconut source)

                    return _Duration(months, days * 86400 * _PICO)  #176 (line in Coconut source)

            if not _coconut_match_check_0:  #177 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #177 (line in Coconut source)
                if _coconut_match_args_len == 1:  #177 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[0]  #177 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_4, CalendarDiffTime if TYPE_CHECKING or _coconut_type(CalendarDiffTime) is _coconut_type else _coconut_checkable(CalendarDiffTime)):  #177 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, CalendarDiffTime, 'CalendarDiffTime', 2)  # type: _coconut_matched_fields  #177 (line in Coconut source)
                        if _coconut_match_temp_5 is not None:  #177 (line in Coconut source)
                            _coconut_match_set_name_months = _coconut_match_temp_5[0]  #177 (line in Coconut source)
                            _coconut_match_set_name_t = _coconut_match_temp_5[1]  #177 (line in Coconut source)
                            if not _coconut_match_kwargs:  #177 (line in Coconut source)
                                _coconut_match_check_0 = True  #177 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_5 is None:  #177 (line in Coconut source)
                            _coconut_match_check_0 = None  #177 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_4, CalendarDiffTime, 'CalendarDiffTime', 2, ())  #177 (line in Coconut source)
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
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #188 (line in Coconut source)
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
                        if not TYPE_CHECKING and _coconut_tre_check_0:  #190 (line in Coconut source)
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

                    _coconut_where_minutes_0 = round((t.utcoffset() or _datetime.timedelta()).total_seconds() / 60)  #194 (line in Coconut source)
                    try:  #191 (line in Coconut source)
                        _coconut_tre_check_0 = _parts is _coconut_recursive_func_0  #191 (line in Coconut source)
                    except _coconut.NameError:  #191 (line in Coconut source)
                        _coconut_tre_check_0 = False  #191 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #191 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(  #191 (line in Coconut source)
                            ZonedTime(_local(t), TimeZone(_coconut_where_minutes_0, False, t.tzname() or "")))  #192 (line in Coconut source)
                        continue  #191 (line in Coconut source)
                    else:  #191 (line in Coconut source)
                        return _coconut_tail_call_of(_parts)(  #191 (line in Coconut source)
                            ZonedTime(_local(t), TimeZone(_coconut_where_minutes_0, False, t.tzname() or "")))  #192 (line in Coconut source)



            if not _coconut_match_check_0:  #195 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #195 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("t" in _coconut_match_kwargs)):  #195 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("t")  #195 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_14, _datetime.date):  #195 (line in Coconut source)
                        _coconut_match_set_name_t = _coconut_match_temp_14  #195 (line in Coconut source)
                        if not _coconut_match_kwargs:  #195 (line in Coconut source)
                            _coconut_match_check_0 = True  #195 (line in Coconut source)
                if _coconut_match_check_0:  #195 (line in Coconut source)
                    t = _coconut_match_set_name_t  #195 (line in Coconut source)

                    try:  #195 (line in Coconut source)
                        _coconut_tre_check_0 = _parts is _coconut_recursive_func_0  #195 (line in Coconut source)
                    except _coconut.NameError:  #195 (line in Coconut source)
                        _coconut_tre_check_0 = False  #195 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #195 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(fromGregorian(t.year, t.month, t.day))  #195 (line in Coconut source)
                        continue  #195 (line in Coconut source)
                    else:  #195 (line in Coconut source)
                        return _coconut_tail_call_of(_parts)(fromGregorian(t.year, t.month, t.day))  #195 (line in Coconut source)


            if not _coconut_match_check_0:  #196 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #196 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("t" in _coconut_match_kwargs)):  #196 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("t")  #196 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_15, _datetime.time):  #196 (line in Coconut source)
                        _coconut_match_set_name_t = _coconut_match_temp_15  #196 (line in Coconut source)
                        if not _coconut_match_kwargs:  #196 (line in Coconut source)
                            _coconut_match_check_0 = True  #196 (line in Coconut source)
                if _coconut_match_check_0:  #196 (line in Coconut source)
                    t = _coconut_match_set_name_t  #196 (line in Coconut source)

                    try:  #196 (line in Coconut source)
                        _coconut_tre_check_0 = _parts is _coconut_recursive_func_0  #196 (line in Coconut source)
                    except _coconut.NameError:  #196 (line in Coconut source)
                        _coconut_tre_check_0 = False  #196 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #196 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(_tod_of(t))  #196 (line in Coconut source)
                        continue  #196 (line in Coconut source)
                    else:  #196 (line in Coconut source)
                        return _coconut_tail_call_of(_parts)(_tod_of(t))  #196 (line in Coconut source)


            if not _coconut_match_check_0:  #197 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #197 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("t" in _coconut_match_kwargs)):  #197 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("t")  #197 (line in Coconut source)
                    _coconut_match_set_name_t = _coconut_match_temp_16  #197 (line in Coconut source)
                    if not _coconut_match_kwargs:  #197 (line in Coconut source)
                        _coconut_match_check_0 = True  #197 (line in Coconut source)
                if _coconut_match_check_0:  #197 (line in Coconut source)
                    t = _coconut_match_set_name_t  #197 (line in Coconut source)

                    raise TypeError(f"formatTime: can't format a {type(t).__name__}")  #198 (line in Coconut source)



            if not _coconut_match_check_0:  #172 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _parts', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #172 (line in Coconut source)
            return None  #172 (line in Coconut source)

    _coconut_recursive_func_0 = _parts  #172 (line in Coconut source)



class _Num(_coconut.NamedTuple("_Num", [("value", 'int'), ("pad", 'str'), ("width", 'int')])):  #201 (line in Coconut source)
    """A number, padded by default with pad to width."""  #202 (line in Coconut source)


    __slots__ = ()  #201 (line in Coconut source)
    _coconut_is_data = True  #201 (line in Coconut source)
    __match_args__ = ('value', 'pad', 'width')  #201 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #201 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #201 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #201 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #201 (line in Coconut source)
    def __eq__(self, other):  #201 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #201 (line in Coconut source)
    def __hash__(self):  #201 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #201 (line in Coconut source)
    if not TYPE_CHECKING:  #201 (line in Coconut source)
        value: int  #201 (line in Coconut source)
        pad: str  #201 (line in Coconut source)
        width: int  #201 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #201 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #201 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #201 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #201 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #201 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (value, pad, width,) = _coconut.data_field_getters(3)  #201 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #201 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('value', 'pad', 'width'))  #201 (line in Coconut source)

class _Text(_coconut.NamedTuple("_Text", [("text", 'str')])):  #205 (line in Coconut source)
    """Text, which the padding modifiers don't change."""  #206 (line in Coconut source)


    __slots__ = ()  #205 (line in Coconut source)
    _coconut_is_data = True  #205 (line in Coconut source)
    __match_args__ = ('text',)  #205 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #205 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #205 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #205 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #205 (line in Coconut source)
    def __eq__(self, other):  #205 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #205 (line in Coconut source)
    def __hash__(self):  #205 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #205 (line in Coconut source)
    if not TYPE_CHECKING:  #205 (line in Coconut source)
        text: str  #205 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #205 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #205 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #205 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #205 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #205 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (text,) = _coconut.data_field_getters(1)  #205 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #205 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('text',))  #205 (line in Coconut source)

class _Sub(_coconut.NamedTuple("_Sub", [("fmt", 'str')])):  #209 (line in Coconut source)
    """A format that the specifier stands for."""  #210 (line in Coconut source)


    __slots__ = ()  #209 (line in Coconut source)
    _coconut_is_data = True  #209 (line in Coconut source)
    __match_args__ = ('fmt',)  #209 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #209 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #209 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #209 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #209 (line in Coconut source)
    def __eq__(self, other):  #209 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #209 (line in Coconut source)
    def __hash__(self):  #209 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #209 (line in Coconut source)
    if not TYPE_CHECKING:  #209 (line in Coconut source)
        fmt: str  #209 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #209 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #209 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #209 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #209 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #209 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (fmt,) = _coconut.data_field_getters(1)  #209 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #209 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('fmt',))  #209 (line in Coconut source)

def _hour12(tod: TimeOfDay) -> int:  #213 (line in Coconut source)
    return (tod.todHour - 1) % 12 + 1  #213 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_hour12)  #213 (line in Coconut source)


@_coconut_tco  #216 (line in Coconut source)
def _sec_fraction(tod: TimeOfDay) -> str:  #216 (line in Coconut source)
    """The 12 digits of picoseconds of the second."""  #217 (line in Coconut source)
    return _coconut_tail_call_of(str(_to_pico(tod.todSec) % _PICO).zfill)(12)  #218 (line in Coconut source)


#: the specifiers, by letter, and what each gives for a time's parts and the locale
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sec_fraction)  #216 (line in Coconut source)


_specs: T.Dict[str, _coconut.typing.Callable[[_Parts, TimeLocale], T.Any]] = {  #222 (line in Coconut source)
    # time zones
    "z": lambda p, _l: _Text(timeZoneOffsetString_(None, p.zone)),  #224 (line in Coconut source)
    "Z": lambda p, _l: _Text(p.zone.timeZoneName or timeZoneOffsetString_(None, p.zone)),  #225 (line in Coconut source)
    # times of day
    "c": lambda _p, loc: _Sub(loc.dateTimeFmt),  #227 (line in Coconut source)
    "R": lambda _p, _l: _Sub("%H:%M"),  #228 (line in Coconut source)
    "T": lambda _p, _l: _Sub("%H:%M:%S"),  #229 (line in Coconut source)
    "X": lambda _p, loc: _Sub(loc.timeFmt),  #230 (line in Coconut source)
    "r": lambda _p, loc: _Sub(loc.time12Fmt),  #231 (line in Coconut source)
    "P": lambda p, loc: _Text(loc.amPm[p.tod.todHour >= 12].lower()),  #232 (line in Coconut source)
    "p": lambda p, loc: _Text(loc.amPm[p.tod.todHour >= 12]),  #233 (line in Coconut source)
    "H": lambda p, _l: _Num(p.tod.todHour, "0", 2),  #234 (line in Coconut source)
    "k": lambda p, _l: _Num(p.tod.todHour, " ", 2),  #235 (line in Coconut source)
    "I": lambda p, _l: _Num(_hour12(p.tod), "0", 2),  #236 (line in Coconut source)
    "l": lambda p, _l: _Num(_hour12(p.tod), " ", 2),  #237 (line in Coconut source)
    "M": lambda p, _l: _Num(p.tod.todMin, "0", 2),  #238 (line in Coconut source)
    "S": lambda p, _l: _Num(_to_pico(p.tod.todSec) // _PICO, "0", 2),  #239 (line in Coconut source)
    "q": lambda p, _l: _Text(_sec_fraction(p.tod)),  #240 (line in Coconut source)
    "Q": lambda p, _l: _Text(("." + _sec_fraction(p.tod)).rstrip("0").rstrip(".")),  #241 (line in Coconut source)
    "s": lambda p, _l: _Num(_to_pico(p.posix) // _PICO, "0", 1),  #242 (line in Coconut source)
    # days
    "D": lambda _p, _l: _Sub("%m/%d/%y"),  #244 (line in Coconut source)
    "F": lambda _p, _l: _Sub("%Y-%m-%d"),  #245 (line in Coconut source)
    "x": lambda _p, loc: _Sub(loc.dateFmt),  #246 (line in Coconut source)
    "Y": lambda p, _l: _Num(toGregorian(p.day)[0], "0", 4),  #247 (line in Coconut source)
    "y": lambda p, _l: _Num(toGregorian(p.day)[0] % 100, "0", 2),  #248 (line in Coconut source)
    "C": lambda p, _l: _Num(toGregorian(p.day)[0] // 100, "0", 2),  #249 (line in Coconut source)
    "B": lambda p, loc: _Text(loc.months[toGregorian(p.day)[1] - 1][0]),  #250 (line in Coconut source)
    "b": lambda p, loc: _Text(loc.months[toGregorian(p.day)[1] - 1][1]),  #251 (line in Coconut source)
    "h": lambda p, loc: _Text(loc.months[toGregorian(p.day)[1] - 1][1]),  #252 (line in Coconut source)
    "m": lambda p, _l: _Num(toGregorian(p.day)[1], "0", 2),  #253 (line in Coconut source)
    "d": lambda p, _l: _Num(toGregorian(p.day)[2], "0", 2),  #254 (line in Coconut source)
    "e": lambda p, _l: _Num(toGregorian(p.day)[2], " ", 2),  #255 (line in Coconut source)
    "j": lambda p, _l: _Num(toOrdinalDate(p.day)[1], "0", 3),  #256 (line in Coconut source)
    "G": lambda p, _l: _Num(toWeekDate(p.day)[0], "0", 4),  #257 (line in Coconut source)
    "g": lambda p, _l: _Num(toWeekDate(p.day)[0] % 100, "0", 2),  #258 (line in Coconut source)
    "f": lambda p, _l: _Num(toWeekDate(p.day)[0] // 100, "0", 2),  #259 (line in Coconut source)
    "V": lambda p, _l: _Num(toWeekDate(p.day)[1], "0", 2),  #260 (line in Coconut source)
    "u": lambda p, _l: _Num(toWeekDate(p.day)[2], "0", 1),  #261 (line in Coconut source)
    "a": lambda p, loc: _Text(loc.wDays[sundayStartWeek(p.day)[1]][1]),  #262 (line in Coconut source)
    "A": lambda p, loc: _Text(loc.wDays[sundayStartWeek(p.day)[1]][0]),  #263 (line in Coconut source)
    "U": lambda p, _l: _Num(sundayStartWeek(p.day)[0], "0", 2),  #264 (line in Coconut source)
    "w": lambda p, _l: _Num(sundayStartWeek(p.day)[1], "0", 1),  #265 (line in Coconut source)
    "W": lambda p, _l: _Num(mondayStartWeek(p.day)[0], "0", 2)}  #266 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #222 (line in Coconut source)


class _Duration(_coconut.NamedTuple("_Duration", [("months", 'int'), ("pico", 'int')])):  #270 (line in Coconut source)
    """A length of time to show, in months and picoseconds."""  #271 (line in Coconut source)


    __slots__ = ()  #270 (line in Coconut source)
    _coconut_is_data = True  #270 (line in Coconut source)
    __match_args__ = ('months', 'pico')  #270 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #270 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #270 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #270 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #270 (line in Coconut source)
    def __eq__(self, other):  #270 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #270 (line in Coconut source)
    def __hash__(self):  #270 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #270 (line in Coconut source)
    if not TYPE_CHECKING:  #270 (line in Coconut source)
        months: int  #270 (line in Coconut source)
        pico: int  #270 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #270 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #270 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #270 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #270 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #270 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (months, pico,) = _coconut.data_field_getters(2)  #270 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #270 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('months', 'pico'))  #270 (line in Coconut source)

def _count(t: _Duration, unit: int, per: _coconut.typing.Optional[int]) -> _Num:  #274 (line in Coconut source)
    """How many whole units of that many seconds are in t, or are left after taking out groups of per of them."""  #275 (line in Coconut source)
    _coconut_where_whole_0 = quot(t.pico, unit * _PICO)  #277 (line in Coconut source)


    return _Num(_coconut_where_whole_0 if per is None else quotRem(_coconut_where_whole_0, per)[1], "0", 1)  #276 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_count)  #274 (line in Coconut source)


def _decimal_seconds(pico: int) -> _Text:  #280 (line in Coconut source)
    _coconut_where_seconds_0, _coconut_where_rest_0 = divmod(abs(pico), _PICO)  #284 (line in Coconut source)


    #: the specifiers for lengths of time
    return _Text(  #281 (line in Coconut source)
        ("-" if pico < 0 else "") + f"{_coconut_where_seconds_0}.{_coconut_where_rest_0:012d}".rstrip("0").rstrip("."))  #282 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_decimal_seconds)  #280 (line in Coconut source)


_duration_specs: T.Dict[str, _coconut.typing.Callable[[_Duration], T.Any]] = {  #288 (line in Coconut source)
    "y": lambda t: _Num(quot(t.months, 12), "0", 1),  #289 (line in Coconut source)
    "b": lambda t: _Num(t.months, "0", 1),  #290 (line in Coconut source)
    "B": lambda t: _Num(quotRem(t.months, 12)[1], "0", 2),  #291 (line in Coconut source)
    "w": lambda t: _count(t, 7 * 86400, None),  #292 (line in Coconut source)
    "d": lambda t: _count(t, 86400, None),  #293 (line in Coconut source)
    "D": lambda t: _count(t, 86400, 7),  #294 (line in Coconut source)
    "h": lambda t: _count(t, 3600, None),  #295 (line in Coconut source)
    "H": lambda t: _count(t, 3600, 24)._replace(width=2),  #296 (line in Coconut source)
    "m": lambda t: _count(t, 60, None),  #297 (line in Coconut source)
    "M": lambda t: _count(t, 60, 60)._replace(width=2),  #298 (line in Coconut source)
    "s": lambda t: _count(t, 1, None),  #299 (line in Coconut source)
    "S": lambda t: _count(t, 1, 60)._replace(width=2),  #300 (line in Coconut source)
    "Es": lambda t: _decimal_seconds(t.pico),  #301 (line in Coconut source)
    "ES": lambda t: _decimal_seconds(quotRem(t.pico, 60 * _PICO)[1])}  #302 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #288 (line in Coconut source)

#: the specifiers for months
_month_specs = frozenset("YyCBbhm")  #306 (line in Coconut source)

_spec_re = _re.compile(r"%([-_0^#]?)(\d*)(E?)(.)", _re.DOTALL)  #308 (line in Coconut source)


if TYPE_CHECKING:  #311 (line in Coconut source)
    @_coconut_tco  #311 (line in Coconut source)
    def _render(value: _coconut.typing.Union[_Num, _Text, _Sub], modifier: str, width: str, locale: TimeLocale, parts: T.Any) -> str:  #311 (line in Coconut source)
        """The text of a specifier's value, with the modifier and width applied."""  #311 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #311 (line in Coconut source)
            if _coconut.isinstance(value, _Sub) or _coconut.isinstance(value, _Text) or _coconut.isinstance(value, _Num):  #311 (line in Coconut source)
                pass  #311 (line in Coconut source)
            else:  #311 (line in Coconut source)
                _coconut.match_must_be_total(value)  #311 (line in Coconut source)
        if _coconut.isinstance(value, _Sub):  #320 (line in Coconut source)
            fmt = value.fmt  #320 (line in Coconut source)
            return _format(locale, fmt, parts)  #320 (line in Coconut source)
        if _coconut.isinstance(value, _Text) and modifier == "^":  #321 (line in Coconut source)
            _coconut_case_text_0 = value.text  #321 (line in Coconut source)
            return _coconut_case_text_0.upper().rjust(int(width or 0))  #321 (line in Coconut source)
        if _coconut.isinstance(value, _Text) and modifier == "#":  #322 (line in Coconut source)
            _coconut_case_text_1 = value.text  #322 (line in Coconut source)
            return _coconut_case_text_1.lower().rjust(int(width or 0))  #322 (line in Coconut source)
        if _coconut.isinstance(value, _Text):  #323 (line in Coconut source)
            _coconut_case_text_2 = value.text  #323 (line in Coconut source)
            return _coconut_case_text_2.rjust(int(width or 0))  #323 (line in Coconut source)
        if _coconut.isinstance(value, _Num):  #324 (line in Coconut source)
            n = value.value  #324 (line in Coconut source)
            pad = value.pad  #324 (line in Coconut source)
            default_width = value.width  #324 (line in Coconut source)
            digits = str(abs(n))  #325 (line in Coconut source)
            padded = (  #326 (line in Coconut source)
                digits  #327 (line in Coconut source)
                if modifier == "-"  #328 (line in Coconut source)
                else digits.rjust(  #329 (line in Coconut source)
                    int(width or default_width),  #330 (line in Coconut source)
                    " " if modifier == "_" else "0" if modifier == "0" else pad))  #331 (line in Coconut source)
            return ("-" if n < 0 else "") + padded  #334 (line in Coconut source)


        raise _coconut.NotImplementedError  #311 (line in Coconut source)
else:  #311 (line in Coconut source)
    @_coconut_tco  #311 (line in Coconut source)
    @_coconut_match_params('1 value, modifier, width, locale, parts', {"value": '_coconut.typing.Union[_Num, _Text, _Sub]', "modifier": 'str', "width": 'str', "locale": 'TimeLocale', "parts": 'T.Any', "return": 'str'})  #311 (line in Coconut source)
    def _render(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #311 (line in Coconut source)
        """The text of a specifier's value, with the modifier and width applied."""  #311 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #311 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #311 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #311 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #311 (line in Coconut source)
        if not _coconut_match_check_1:  #320 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #320 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 5) and ((_coconut_match_args_len > 3) != ("locale" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 4) != ("parts" in _coconut_match_kwargs)):  #320 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[0]  #320 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("locale")  #320 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("parts")  #320 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_17, _Sub):  #320 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_temp_17 if _coconut_type(_coconut_match_temp_17) is _Sub and _coconut.len(_coconut_match_temp_17) == 1 else _coconut_match_data_fields(_coconut_match_temp_17, _Sub, '_Sub', 1)  #320 (line in Coconut source)
                    _coconut_match_set_name_locale = _coconut_match_temp_18  #320 (line in Coconut source)
                    _coconut_match_set_name_parts = _coconut_match_temp_19  #320 (line in Coconut source)
                    if _coconut_match_temp_20 is not None:  #320 (line in Coconut source)
                        _coconut_match_set_name_fmt = _coconut_match_temp_20[0]  #320 (line in Coconut source)
                        if not _coconut_match_kwargs:  #320 (line in Coconut source)
                            _coconut_match_check_1 = True  #320 (line in Coconut source)
            if _coconut_match_check_1:  #320 (line in Coconut source)
                fmt = _coconut_match_set_name_fmt  #320 (line in Coconut source)
                locale = _coconut_match_set_name_locale  #320 (line in Coconut source)
                parts = _coconut_match_set_name_parts  #320 (line in Coconut source)

                return _coconut_tail_call_of(_format)(locale, fmt, parts)  #320 (line in Coconut source)

        if not _coconut_match_check_1:  #321 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #321 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len == 5) and ("width" not in _coconut_match_kwargs):  #321 (line in Coconut source)
                if _coconut_match_args[1] == "^":  #321 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_args[0]  #321 (line in Coconut source)
                    _coconut_match_set_name_width = _coconut_match_args[2]  #321 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_21, _Text):  #321 (line in Coconut source)
                        _coconut_match_temp_22 = _coconut_match_temp_21 if _coconut_type(_coconut_match_temp_21) is _Text and _coconut.len(_coconut_match_temp_21) == 1 else _coconut_match_data_fields(_coconut_match_temp_21, _Text, '_Text', 1)  #321 (line in Coconut source)
                        if _coconut_match_temp_22 is not None:  #321 (line in Coconut source)
                            _coconut_match_set_name_text = _coconut_match_temp_22[0]  #321 (line in Coconut source)
                            if not _coconut_match_kwargs:  #321 (line in Coconut source)
                                _coconut_match_check_1 = True  #321 (line in Coconut source)
            if _coconut_match_check_1:  #321 (line in Coconut source)
                text = _coconut_match_set_name_text  #321 (line in Coconut source)
                width = _coconut_match_set_name_width  #321 (line in Coconut source)

                return _coconut_tail_call_of(text.upper().rjust)(int(width or 0))  #321 (line in Coconut source)

        if not _coconut_match_check_1:  #322 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #322 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len == 5) and ("width" not in _coconut_match_kwargs):  #322 (line in Coconut source)
                if _coconut_match_args[1] == "#":  #322 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_args[0]  #322 (line in Coconut source)
                    _coconut_match_set_name_width = _coconut_match_args[2]  #322 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_23, _Text):  #322 (line in Coconut source)
                        _coconut_match_temp_24 = _coconut_match_temp_23 if _coconut_type(_coconut_match_temp_23) is _Text and _coconut.len(_coconut_match_temp_23) == 1 else _coconut_match_data_fields(_coconut_match_temp_23, _Text, '_Text', 1)  #322 (line in Coconut source)
                        if _coconut_match_temp_24 is not None:  #322 (line in Coconut source)
                            _coconut_match_set_name_text = _coconut_match_temp_24[0]  #322 (line in Coconut source)
                            if not _coconut_match_kwargs:  #322 (line in Coconut source)
                                _coconut_match_check_1 = True  #322 (line in Coconut source)
            if _coconut_match_check_1:  #322 (line in Coconut source)
                text = _coconut_match_set_name_text  #322 (line in Coconut source)
                width = _coconut_match_set_name_width  #322 (line in Coconut source)

                return _coconut_tail_call_of(text.lower().rjust)(int(width or 0))  #322 (line in Coconut source)

        if not _coconut_match_check_1:  #323 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #323 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len == 5) and ("width" not in _coconut_match_kwargs):  #323 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[0]  #323 (line in Coconut source)
                _coconut_match_set_name_width = _coconut_match_args[2]  #323 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_25, _Text):  #323 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_temp_25 if _coconut_type(_coconut_match_temp_25) is _Text and _coconut.len(_coconut_match_temp_25) == 1 else _coconut_match_data_fields(_coconut_match_temp_25, _Text, '_Text', 1)  #323 (line in Coconut source)
                    if _coconut_match_temp_26 is not None:  #323 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_match_temp_26[0]  #323 (line in Coconut source)
                        if not _coconut_match_kwargs:  #323 (line in Coconut source)
                            _coconut_match_check_1 = True  #323 (line in Coconut source)
            if _coconut_match_check_1:  #323 (line in Coconut source)
                text = _coconut_match_set_name_text  #323 (line in Coconut source)
                width = _coconut_match_set_name_width  #323 (line in Coconut source)

                return _coconut_tail_call_of(text.rjust)(int(width or 0))  #323 (line in Coconut source)

        if not _coconut_match_check_1:  #324 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #324 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len == 5) and ("modifier" not in _coconut_match_kwargs) and ("width" not in _coconut_match_kwargs):  #324 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[0]  #324 (line in Coconut source)
                _coconut_match_set_name_modifier = _coconut_match_args[1]  #324 (line in Coconut source)
                _coconut_match_set_name_width = _coconut_match_args[2]  #324 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_27, _Num):  #324 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_temp_27 if _coconut_type(_coconut_match_temp_27) is _Num and _coconut.len(_coconut_match_temp_27) == 3 else _coconut_match_data_fields(_coconut_match_temp_27, _Num, '_Num', 3)  #324 (line in Coconut source)
                    if _coconut_match_temp_28 is not None:  #324 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_28[0]  #324 (line in Coconut source)
                        _coconut_match_set_name_pad = _coconut_match_temp_28[1]  #324 (line in Coconut source)
                        _coconut_match_set_name_default_width = _coconut_match_temp_28[2]  #324 (line in Coconut source)
                        if not _coconut_match_kwargs:  #324 (line in Coconut source)
                            _coconut_match_check_1 = True  #324 (line in Coconut source)
            if _coconut_match_check_1:  #324 (line in Coconut source)
                n = _coconut_match_set_name_n  #324 (line in Coconut source)
                pad = _coconut_match_set_name_pad  #324 (line in Coconut source)
                default_width = _coconut_match_set_name_default_width  #324 (line in Coconut source)
                modifier = _coconut_match_set_name_modifier  #324 (line in Coconut source)
                width = _coconut_match_set_name_width  #324 (line in Coconut source)

                digits = str(abs(n))  #325 (line in Coconut source)
                padded = (  #326 (line in Coconut source)
                    digits  #327 (line in Coconut source)
                    if modifier == "-"  #328 (line in Coconut source)
                    else digits.rjust(  #329 (line in Coconut source)
                        int(width or default_width),  #330 (line in Coconut source)
                        " " if modifier == "_" else "0" if modifier == "0" else pad))  #331 (line in Coconut source)
                return ("-" if n < 0 else "") + padded  #334 (line in Coconut source)



        if _coconut_match_check_1 is False:  #311 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _render', _coconut_match_args, _coconut_match_kwargs)  #311 (line in Coconut source)




if TYPE_CHECKING:  #337 (line in Coconut source)
    @_coconut_tco  #337 (line in Coconut source)
    def _expand(m: _re.Match[str], locale: TimeLocale, parts: T.Any) -> str:  #337 (line in Coconut source)
        """The text that a match of _spec_re stands for."""  #337 (line in Coconut source)

        _coconut_case_fields_2 = _coconut_match_fields(None, Month, 'Month', 1)  # type: _coconut_matched_fields  #351 (line in Coconut source)
        if m.group(4) == "%":  #340 (line in Coconut source)
            return "%"  #340 (line in Coconut source)
        if m.group(4) == "t":  #341 (line in Coconut source)
            return "\t"  #341 (line in Coconut source)
        if m.group(4) == "n":  #342 (line in Coconut source)
            return "\n"  #342 (line in Coconut source)
        _coconut_case_item_2 = parts  #343 (line in Coconut source)
        if _coconut.bool():  #346 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_2, _Duration)  #346 (line in Coconut source)
            _coconut_case_t_14 = _coconut_case_item_2  #347 (line in Coconut source)
            if m.group(3) + m.group(4) in _duration_specs:  #347 (line in Coconut source)
                return _render(  #348 (line in Coconut source)
                    _duration_specs[m.group(3) + m.group(4)](_coconut_case_t_14), m.group(1), m.group(2), locale, _coconut_case_t_14)  #349 (line in Coconut source)
        _coconut_case_item_3 = parts  #351 (line in Coconut source)
        if _coconut.bool():  #351 (line in Coconut source)
            month = _coconut_sentinel  #351 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_3, Month)  #351 (line in Coconut source)
            if m.group(4) in _month_specs:  #351 (line in Coconut source)
                return _render(  #351 (line in Coconut source)
                    _specs[m.group(4)](_parts(fromGregorian(*toYearMonth(month), 1)), locale),  #352 (line in Coconut source)
                    m.group(1),  #353 (line in Coconut source)
                    m.group(2),  #354 (line in Coconut source)
                    locale,  #355 (line in Coconut source)
                    month)  #356 (line in Coconut source)
        _coconut_case_t_15 = _coconut_sentinel  #358 (line in Coconut source)
        if (isinstance)(_coconut_case_t_15, (_Duration, Month)):  #358 (line in Coconut source)
            raise ValueError(  #359 (line in Coconut source)
                f"formatTime: {m.group(0)!r} doesn't format a {type(_coconut_case_t_15).__name__.lstrip('_')}")  #360 (line in Coconut source)
        _coconut_case_parts_0 = _coconut_sentinel  #362 (line in Coconut source)
        if m.group(3) == "E" and m.group(4) == "z":  #366 (line in Coconut source)
            return timeZoneOffsetString_(":", _coconut_case_parts_0.zone)  #367 (line in Coconut source)
        _coconut_case_parts_1 = _coconut_sentinel  #368 (line in Coconut source)
        if m.group(4) in _specs:  #368 (line in Coconut source)
            return _render(  #368 (line in Coconut source)
                _specs[m.group(4)](_coconut_case_parts_1, locale), m.group(1), m.group(2), locale, _coconut_case_parts_1)  #369 (line in Coconut source)
        raise ValueError(f"formatTime: unknown specifier {m.group(0)!r}")  #372 (line in Coconut source)


else:  #337 (line in Coconut source)
    @_coconut_tco  #337 (line in Coconut source)
    @_coconut_match_params('0 m, locale, parts', {"m": '_re.Match[str]', "locale": 'TimeLocale', "parts": 'T.Any', "return": 'str'})  #337 (line in Coconut source)
    def _expand(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #337 (line in Coconut source)
        """The text that a match of _spec_re stands for."""  #337 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #337 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #337 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #337 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #337 (line in Coconut source)
        if not _coconut_match_check_2:  #340 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("m" not in _coconut_match_kwargs):  #340 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_args[0]  #340 (line in Coconut source)
                if not _coconut_match_kwargs:  #340 (line in Coconut source)
                    _coconut_match_check_2 = True  #340 (line in Coconut source)
            if _coconut_match_check_2:  #340 (line in Coconut source)
                m = _coconut_match_set_name_m  #340 (line in Coconut source)
                if m.group(4) == "%":  #340 (line in Coconut source)

                    return "%"  #340 (line in Coconut source)
                else:  #340 (line in Coconut source)
                    _coconut_match_check_2 = False  #340 (line in Coconut source)

        if not _coconut_match_check_2:  #341 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("m" not in _coconut_match_kwargs):  #341 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_args[0]  #341 (line in Coconut source)
                if not _coconut_match_kwargs:  #341 (line in Coconut source)
                    _coconut_match_check_2 = True  #341 (line in Coconut source)
            if _coconut_match_check_2:  #341 (line in Coconut source)
                m = _coconut_match_set_name_m  #341 (line in Coconut source)
                if m.group(4) == "t":  #341 (line in Coconut source)

                    return "\t"  #341 (line in Coconut source)
                else:  #341 (line in Coconut source)
                    _coconut_match_check_2 = False  #341 (line in Coconut source)

        if not _coconut_match_check_2:  #342 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("m" not in _coconut_match_kwargs):  #342 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_args[0]  #342 (line in Coconut source)
                if not _coconut_match_kwargs:  #342 (line in Coconut source)
                    _coconut_match_check_2 = True  #342 (line in Coconut source)
            if _coconut_match_check_2:  #342 (line in Coconut source)
                m = _coconut_match_set_name_m  #342 (line in Coconut source)
                if m.group(4) == "n":  #342 (line in Coconut source)

                    return "\n"  #342 (line in Coconut source)
                else:  #342 (line in Coconut source)
                    _coconut_match_check_2 = False  #342 (line in Coconut source)

        if not _coconut_match_check_2:  #343 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #343 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("locale" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("t" in _coconut_match_kwargs)):  #343 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #343 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("locale")  #343 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("t")  #343 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_temp_29  #343 (line in Coconut source)
                _coconut_match_set_name_locale = _coconut_match_temp_30  #343 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_31, _Duration):  #343 (line in Coconut source)
                    _coconut_match_set_name_t = _coconut_match_temp_31  #343 (line in Coconut source)
                    if not _coconut_match_kwargs:  #343 (line in Coconut source)
                        _coconut_match_check_2 = True  #343 (line in Coconut source)
            if _coconut_match_check_2:  #343 (line in Coconut source)
                m = _coconut_match_set_name_m  #343 (line in Coconut source)
                locale = _coconut_match_set_name_locale  #343 (line in Coconut source)
                t = _coconut_match_set_name_t  #343 (line in Coconut source)
                if m.group(3) + m.group(4) in _duration_specs:  #347 (line in Coconut source)

                    return _coconut_tail_call_of(_render)(  #348 (line in Coconut source)
                        _duration_specs[m.group(3) + m.group(4)](t), m.group(1), m.group(2), locale, t)  #349 (line in Coconut source)
                else:  #347 (line in Coconut source)
                    _coconut_match_check_2 = False  #343 (line in Coconut source)

        if not _coconut_match_check_2:  #351 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #351 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("locale" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("month" in _coconut_match_kwargs)):  #351 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #351 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("locale")  #351 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("month")  #351 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_34, Month if TYPE_CHECKING or _coconut_type(Month) is _coconut_type else _coconut_checkable(Month)):  #351 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_32  #351 (line in Coconut source)
                    _coconut_match_set_name_locale = _coconut_match_temp_33  #351 (line in Coconut source)
                    _coconut_match_set_name_month = _coconut_match_temp_34  #351 (line in Coconut source)
                    _coconut_match_temp_35 = _coconut_match_fields(_coconut_match_temp_34, Month, 'Month', 1)  # type: _coconut_matched_fields  #351 (line in Coconut source)
                    if _coconut_match_temp_35 is not None:  #351 (line in Coconut source)
                        if not _coconut_match_kwargs:  #351 (line in Coconut source)
                            _coconut_match_check_2 = True  #351 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_35 is None:  #351 (line in Coconut source)
                        _coconut_match_check_2 = None  #351 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_34, Month, 'Month', 1, ())  #351 (line in Coconut source)
            if _coconut_match_check_2:  #351 (line in Coconut source)
                m = _coconut_match_set_name_m  #351 (line in Coconut source)
                locale = _coconut_match_set_name_locale  #351 (line in Coconut source)
                month = _coconut_match_set_name_month  #351 (line in Coconut source)
                if m.group(4) in _month_specs:  #351 (line in Coconut source)

                    return _coconut_tail_call_of(_render)(  #351 (line in Coconut source)
                        _specs[m.group(4)](_parts(fromGregorian(*toYearMonth(month), 1)), locale),  #352 (line in Coconut source)
                        m.group(1),  #353 (line in Coconut source)
                        m.group(2),  #354 (line in Coconut source)
                        locale,  #355 (line in Coconut source)
                        month)  #356 (line in Coconut source)
                else:  #351 (line in Coconut source)
                    _coconut_match_check_2 = False  #351 (line in Coconut source)

        if not _coconut_match_check_2:  #358 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #358 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("m" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("t" in _coconut_match_kwargs)):  #358 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_args[0]  #358 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("t")  #358 (line in Coconut source)
                _coconut_match_set_name_t = _coconut_match_temp_36  #358 (line in Coconut source)
                if not _coconut_match_kwargs:  #358 (line in Coconut source)
                    _coconut_match_check_2 = True  #358 (line in Coconut source)
            if _coconut_match_check_2:  #358 (line in Coconut source)
                m = _coconut_match_set_name_m  #358 (line in Coconut source)
                t = _coconut_match_set_name_t  #358 (line in Coconut source)
                if (isinstance)(t, (_Duration, Month)):  #358 (line in Coconut source)

                    raise ValueError(  #359 (line in Coconut source)
                        f"formatTime: {m.group(0)!r} doesn't format a {type(t).__name__.lstrip('_')}")  #360 (line in Coconut source)
                else:  #358 (line in Coconut source)
                    _coconut_match_check_2 = False  #358 (line in Coconut source)

        if not _coconut_match_check_2:  #362 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #362 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("m" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("parts" in _coconut_match_kwargs)):  #362 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_args[0]  #362 (line in Coconut source)
                _coconut_match_temp_37 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("parts")  #362 (line in Coconut source)
                _coconut_match_set_name_parts = _coconut_match_temp_37  #362 (line in Coconut source)
                if not _coconut_match_kwargs:  #362 (line in Coconut source)
                    _coconut_match_check_2 = True  #362 (line in Coconut source)
            if _coconut_match_check_2:  #362 (line in Coconut source)
                m = _coconut_match_set_name_m  #362 (line in Coconut source)
                parts = _coconut_match_set_name_parts  #362 (line in Coconut source)
                if m.group(3) == "E" and m.group(4) == "z":  #366 (line in Coconut source)

                    return _coconut_tail_call_of(timeZoneOffsetString_)(":", parts.zone)  #367 (line in Coconut source)
                else:  #366 (line in Coconut source)
                    _coconut_match_check_2 = False  #362 (line in Coconut source)

        if not _coconut_match_check_2:  #368 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #368 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("locale" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("parts" in _coconut_match_kwargs)):  #368 (line in Coconut source)
                _coconut_match_temp_38 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #368 (line in Coconut source)
                _coconut_match_temp_39 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("locale")  #368 (line in Coconut source)
                _coconut_match_temp_40 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("parts")  #368 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_temp_38  #368 (line in Coconut source)
                _coconut_match_set_name_locale = _coconut_match_temp_39  #368 (line in Coconut source)
                _coconut_match_set_name_parts = _coconut_match_temp_40  #368 (line in Coconut source)
                if not _coconut_match_kwargs:  #368 (line in Coconut source)
                    _coconut_match_check_2 = True  #368 (line in Coconut source)
            if _coconut_match_check_2:  #368 (line in Coconut source)
                m = _coconut_match_set_name_m  #368 (line in Coconut source)
                locale = _coconut_match_set_name_locale  #368 (line in Coconut source)
                parts = _coconut_match_set_name_parts  #368 (line in Coconut source)
                if m.group(4) in _specs:  #368 (line in Coconut source)

                    return _coconut_tail_call_of(_render)(  #368 (line in Coconut source)
                        _specs[m.group(4)](parts, locale), m.group(1), m.group(2), locale, parts)  #369 (line in Coconut source)
                else:  #368 (line in Coconut source)
                    _coconut_match_check_2 = False  #368 (line in Coconut source)

        if not _coconut_match_check_2:  #371 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #371 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("m" not in _coconut_match_kwargs):  #371 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_args[0]  #371 (line in Coconut source)
                if not _coconut_match_kwargs:  #371 (line in Coconut source)
                    _coconut_match_check_2 = True  #371 (line in Coconut source)
            if _coconut_match_check_2:  #371 (line in Coconut source)
                m = _coconut_match_set_name_m  #371 (line in Coconut source)

                raise ValueError(f"formatTime: unknown specifier {m.group(0)!r}")  #372 (line in Coconut source)



        if not _coconut_match_check_2:  #337 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _expand', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_2 is None and _coconut_match_left_out_1)  #337 (line in Coconut source)




@_coconut_tco  #375 (line in Coconut source)
def _format(locale: TimeLocale, fmt: str, parts: T.Any) -> str:  #375 (line in Coconut source)
    return _coconut_tail_call_of(_spec_re.sub)(lambda m: _expand(m, locale, parts), fmt)  #376 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_format)  #375 (line in Coconut source)


@_coconut_tco  #379 (line in Coconut source)
def formatTime(locale: TimeLocale, fmt: str, t: T.Any) -> str:  #379 (line in Coconut source)
    """
    formatTime :: FormatTime t => TimeLocale -> String -> t -> String
    -- formats a Day, TimeOfDay, LocalTime, TimeZone, ZonedTime, or UTCTime
    --  (a UTCTime is in the UTC zone), a Month, or a DiffTime,
    --  NominalDiffTime, CalendarDiffDays, or CalendarDiffTime (with its own
    --  specifiers; see the top of this module), or a datetime, date, or time
    """  #386 (line in Coconut source)
    return _coconut_tail_call_of(_format)(locale, fmt, _parts(t))  #387 (line in Coconut source)


# Parsing:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(formatTime)  #379 (line in Coconut source)


def _names_re(names: _coconut.typing.Iterable[str]) -> str:  #393 (line in Coconut source)
    return ("(" + "|".join([_re.escape(n) for n in sorted(names, key=len, reverse=True)]) + ")")  #394 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_names_re)  #393 (line in Coconut source)


def _parse_res(locale: TimeLocale) -> T.Dict[str, str]:  #398 (line in Coconut source)
    """The regular expression each specifier matches."""  #399 (line in Coconut source)
    return {  #400 (line in Coconut source)
        "z": r"([+-]\d\d:?\d\d)",  #401 (line in Coconut source)
        "Z": r"([+-]\d\d:?\d\d|[A-Za-z]+)",  #402 (line in Coconut source)
        "P": _names_re((n.lower() for n in locale.amPm)),  #403 (line in Coconut source)
        "p": _names_re(locale.amPm),  #404 (line in Coconut source)
        "H": r"(\d\d?)",  #405 (line in Coconut source)
        "k": r"( ?\d\d?)",  #406 (line in Coconut source)
        "I": r"(\d\d?)",  #407 (line in Coconut source)
        "l": r"( ?\d\d?)",  #408 (line in Coconut source)
        "M": r"(\d\d?)",  #409 (line in Coconut source)
        "S": r"(\d\d?)",  #410 (line in Coconut source)
        "q": r"(\d{1,12})", "Q": r"((?:\.\d*)?)", "s": r"(-?\d+)",  #411 (line in Coconut source)
        "Y": r"(-?\d{1,})",  #412 (line in Coconut source)
        "y": r"(\d\d)",  #413 (line in Coconut source)
        "C": r"(-?\d{1,2})",  #414 (line in Coconut source)
        "G": r"(-?\d{1,})",  #415 (line in Coconut source)
        "g": r"(\d\d)",  #416 (line in Coconut source)
        "f": r"(-?\d{1,2})",  #417 (line in Coconut source)
        "B": _names_re((n for n, _ in locale.months)),  #418 (line in Coconut source)
        "b": _names_re((a for _, a in locale.months)),  #419 (line in Coconut source)
        "h": _names_re((a for _, a in locale.months)),  #420 (line in Coconut source)
        "m": r"(\d\d?)",  #421 (line in Coconut source)
        "d": r"(\d\d?)",  #422 (line in Coconut source)
        "e": r"( ?\d\d?)",  #423 (line in Coconut source)
        "j": r"(\d{1,3})",  #424 (line in Coconut source)
        "V": r"(\d\d?)",  #425 (line in Coconut source)
        "u": r"([1-7])",  #426 (line in Coconut source)
        "a": _names_re((a for _, a in locale.wDays)),  #427 (line in Coconut source)
        "A": _names_re((n for n, _ in locale.wDays)),  #428 (line in Coconut source)
        "U": r"(\d\d?)",  #429 (line in Coconut source)
        "w": r"([0-6])",  #430 (line in Coconut source)
        "W": r"(\d\d?)"}  #431 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_res)  #398 (line in Coconut source)


@_coconut_tco  #435 (line in Coconut source)
def _expand_subs(locale: TimeLocale, fmt: str) -> str:  #435 (line in Coconut source)
    """fmt with %c, %R, %T, %X, %r, %D, %F, and %x replaced by what they stand for."""  #436 (line in Coconut source)
    expanded = _re.sub(  #437 (line in Coconut source)
        r"%([-_0^#]?)(\d*)([cRTXrDFx])",  #438 (line in Coconut source)
        lambda m: _specs[m.group(3)](_Parts(None, None, None, None), locale).fmt,  #439 (line in Coconut source)
        fmt)  #440 (line in Coconut source)
    if expanded == fmt:  #442 (line in Coconut source)
        return expanded  #442 (line in Coconut source)
    return _coconut_tail_call_of(_expand_subs)(locale, expanded)  #442 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_expand_subs)  #435 (line in Coconut source)


def _format_re(locale: TimeLocale, fmt: str) -> (_coconut.typing.Tuple[str, T.List[str]]):  #445 (line in Coconut source)
    """A regular expression for fmt, and the specifier letter of each of its groups."""  #446 (line in Coconut source)
    res = _parse_res(locale)  #447 (line in Coconut source)
    pieces: T.List[(_coconut.typing.Tuple[str, _coconut.typing.Optional[str]])] = [  #448 (line in Coconut source)
        _piece(m, res)  #449 (line in Coconut source)
        for m in _re.finditer(  #450 (line in Coconut source)
            r"%[-_0^#]?\d*E?.|\s+|[^%\s]+", _expand_subs(locale, fmt), _re.DOTALL)]  #451 (line in Coconut source)
    return ("".join([_coconut_comp_r for _coconut_comp_r, _coconut_comp__ in pieces]), [c for _, c in pieces if c is not None])  #454 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_format_re)  #445 (line in Coconut source)


if TYPE_CHECKING:  #457 (line in Coconut source)
    def _piece(m: _re.Match[str], res: T.Dict[str, str]) -> (_coconut.typing.Tuple[str, _coconut.typing.Optional[str]]):  #457 (line in Coconut source)

        if m.group(0).isspace() or m.group(0) in ("%t", "%n"):  #459 (line in Coconut source)
            return (r"\s*", None)  #459 (line in Coconut source)
        if m.group(0) == "%%":  #460 (line in Coconut source)
            return ("%", None)  #460 (line in Coconut source)
        if m.group(0).startswith("%") and m.group(0)[-1] in res:  #464 (line in Coconut source)
            return (res[m.group(0)[-1]], m.group(0)[-1])  #465 (line in Coconut source)
        if m.group(0).startswith("%"):  #466 (line in Coconut source)
            raise ValueError(f"parseTimeM: unknown specifier {m.group(0)!r}")  #467 (line in Coconut source)
        return (_re.escape(m.group(0)), None)  #468 (line in Coconut source)


else:  #457 (line in Coconut source)
    @_coconut_match_params('0 m, res', {"m": '_re.Match[str]', "res": 'T.Dict[str, str]', "return": '(_coconut.typing.Tuple[str, _coconut.typing.Optional[str]])'})  #457 (line in Coconut source)
    def _piece(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #457 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #457 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #457 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #457 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #457 (line in Coconut source)
        if not _coconut_match_check_3:  #459 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("m" not in _coconut_match_kwargs):  #459 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_args[0]  #459 (line in Coconut source)
                if not _coconut_match_kwargs:  #459 (line in Coconut source)
                    _coconut_match_check_3 = True  #459 (line in Coconut source)
            if _coconut_match_check_3:  #459 (line in Coconut source)
                m = _coconut_match_set_name_m  #459 (line in Coconut source)
                if m.group(0).isspace() or m.group(0) in ("%t", "%n"):  #459 (line in Coconut source)

                    return (r"\s*", None)  #459 (line in Coconut source)
                else:  #459 (line in Coconut source)
                    _coconut_match_check_3 = False  #459 (line in Coconut source)

        if not _coconut_match_check_3:  #460 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("m" not in _coconut_match_kwargs):  #460 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_args[0]  #460 (line in Coconut source)
                if not _coconut_match_kwargs:  #460 (line in Coconut source)
                    _coconut_match_check_3 = True  #460 (line in Coconut source)
            if _coconut_match_check_3:  #460 (line in Coconut source)
                m = _coconut_match_set_name_m  #460 (line in Coconut source)
                if m.group(0) == "%%":  #460 (line in Coconut source)

                    return ("%", None)  #460 (line in Coconut source)
                else:  #460 (line in Coconut source)
                    _coconut_match_check_3 = False  #460 (line in Coconut source)

        if not _coconut_match_check_3:  #461 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #461 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("res" in _coconut_match_kwargs)):  #461 (line in Coconut source)
                _coconut_match_temp_41 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #461 (line in Coconut source)
                _coconut_match_temp_42 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("res")  #461 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_temp_41  #461 (line in Coconut source)
                _coconut_match_set_name_res = _coconut_match_temp_42  #461 (line in Coconut source)
                if not _coconut_match_kwargs:  #461 (line in Coconut source)
                    _coconut_match_check_3 = True  #461 (line in Coconut source)
            if _coconut_match_check_3:  #461 (line in Coconut source)
                m = _coconut_match_set_name_m  #461 (line in Coconut source)
                res = _coconut_match_set_name_res  #461 (line in Coconut source)
                if m.group(0).startswith("%") and m.group(0)[-1] in res:  #464 (line in Coconut source)

                    return (res[m.group(0)[-1]], m.group(0)[-1])  #465 (line in Coconut source)
                else:  #464 (line in Coconut source)
                    _coconut_match_check_3 = False  #461 (line in Coconut source)

        if not _coconut_match_check_3:  #466 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #466 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("m" not in _coconut_match_kwargs):  #466 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_args[0]  #466 (line in Coconut source)
                if not _coconut_match_kwargs:  #466 (line in Coconut source)
                    _coconut_match_check_3 = True  #466 (line in Coconut source)
            if _coconut_match_check_3:  #466 (line in Coconut source)
                m = _coconut_match_set_name_m  #466 (line in Coconut source)
                if m.group(0).startswith("%"):  #466 (line in Coconut source)

                    raise ValueError(f"parseTimeM: unknown specifier {m.group(0)!r}")  #467 (line in Coconut source)
                else:  #466 (line in Coconut source)
                    _coconut_match_check_3 = False  #466 (line in Coconut source)

        if not _coconut_match_check_3:  #468 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #468 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("m" not in _coconut_match_kwargs):  #468 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_args[0]  #468 (line in Coconut source)
                if not _coconut_match_kwargs:  #468 (line in Coconut source)
                    _coconut_match_check_3 = True  #468 (line in Coconut source)
            if _coconut_match_check_3:  #468 (line in Coconut source)
                m = _coconut_match_set_name_m  #468 (line in Coconut source)

                return (_re.escape(m.group(0)), None)  #468 (line in Coconut source)



        if _coconut_match_check_3 is False:  #457 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _piece', _coconut_match_args, _coconut_match_kwargs)  #457 (line in Coconut source)




def _lookup(fields: T.Dict[str, str], *letters: str) -> _coconut.typing.Optional[str]:  #471 (line in Coconut source)
    """The text parsed for the first of letters that was parsed."""  #472 (line in Coconut source)
    return next((fields[c] for c in letters if c in fields), None)  #473 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_lookup)  #471 (line in Coconut source)


@_coconut_tco  #476 (line in Coconut source)
def _index_of(name: str, names: _coconut.typing.Iterable[str]) -> int:  #476 (line in Coconut source)
    return _coconut_tail_call_of([n.lower() for n in names].index)(  #476 (line in Coconut source)
        name.lower())  #477 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_index_of)  #476 (line in Coconut source)


if TYPE_CHECKING:  #481 (line in Coconut source)
    @_coconut_tco  #481 (line in Coconut source)
    def _zone(fields: T.Dict[str, str], locale: TimeLocale) -> _coconut.typing.Optional[TimeZone]:  #481 (line in Coconut source)

        if "z" in fields or ("Z" in fields and fields["Z"][0] in "+-"):  #483 (line in Coconut source)
            text = (fields.get("z") or fields["Z"]).replace(":", "")  #484 (line in Coconut source)
            return minutesToTimeZone(  #485 (line in Coconut source)
                (-1 if text[0] == "-" else 1) * (int(text[1:3]) * 60 + int(text[3:5])))  #486 (line in Coconut source)
        if "Z" in fields:  #488 (line in Coconut source)
            name = fields["Z"]  #489 (line in Coconut source)
            return utc if name.upper() in ("UTC", "Z") else next(  #490 (line in Coconut source)
                (tz for tz in locale.knownTimeZones if tz.timeZoneName == name), None)  #491 (line in Coconut source)
        return None  #493 (line in Coconut source)


else:  #481 (line in Coconut source)
    @_coconut_tco  #481 (line in Coconut source)
    @_coconut_match_params('0 fields, locale', {"fields": 'T.Dict[str, str]', "locale": 'TimeLocale', "return": '_coconut.typing.Optional[TimeZone]'})  #481 (line in Coconut source)
    def _zone(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #481 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #481 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #481 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #481 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #481 (line in Coconut source)
        if not _coconut_match_check_4:  #483 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("fields" not in _coconut_match_kwargs):  #483 (line in Coconut source)
                _coconut_match_set_name_fields = _coconut_match_args[0]  #483 (line in Coconut source)
                if not _coconut_match_kwargs:  #483 (line in Coconut source)
                    _coconut_match_check_4 = True  #483 (line in Coconut source)
            if _coconut_match_check_4:  #483 (line in Coconut source)
                fields = _coconut_match_set_name_fields  #483 (line in Coconut source)
                if "z" in fields or ("Z" in fields and fields["Z"][0] in "+-"):  #483 (line in Coconut source)

                    text = (fields.get("z") or fields["Z"]).replace(":", "")  #484 (line in Coconut source)
                    return _coconut_tail_call_of(minutesToTimeZone)(  #485 (line in Coconut source)
                        (-1 if text[0] == "-" else 1) * (int(text[1:3]) * 60 + int(text[3:5])))  #486 (line in Coconut source)
                else:  #483 (line in Coconut source)
                    _coconut_match_check_4 = False  #483 (line in Coconut source)

        if not _coconut_match_check_4:  #488 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #488 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("fields" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("locale" in _coconut_match_kwargs)):  #488 (line in Coconut source)
                _coconut_match_temp_43 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("fields")  #488 (line in Coconut source)
                _coconut_match_temp_44 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("locale")  #488 (line in Coconut source)
                _coconut_match_set_name_fields = _coconut_match_temp_43  #488 (line in Coconut source)
                _coconut_match_set_name_locale = _coconut_match_temp_44  #488 (line in Coconut source)
                if not _coconut_match_kwargs:  #488 (line in Coconut source)
                    _coconut_match_check_4 = True  #488 (line in Coconut source)
            if _coconut_match_check_4:  #488 (line in Coconut source)
                fields = _coconut_match_set_name_fields  #488 (line in Coconut source)
                locale = _coconut_match_set_name_locale  #488 (line in Coconut source)
                if "Z" in fields:  #488 (line in Coconut source)

                    name = fields["Z"]  #489 (line in Coconut source)
                    return utc if name.upper() in ("UTC", "Z") else next(  #490 (line in Coconut source)
                        (tz for tz in locale.knownTimeZones if tz.timeZoneName == name), None)  #491 (line in Coconut source)
                else:  #488 (line in Coconut source)
                    _coconut_match_check_4 = False  #488 (line in Coconut source)

        if not _coconut_match_check_4:  #493 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #493 (line in Coconut source)
            if _coconut_match_args_len == 2:  #493 (line in Coconut source)
                if not _coconut_match_kwargs:  #493 (line in Coconut source)
                    _coconut_match_check_4 = True  #493 (line in Coconut source)
            if _coconut_match_check_4:  #493 (line in Coconut source)

                return None  #493 (line in Coconut source)



        if _coconut_match_check_4 is False:  #481 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _zone', _coconut_match_args, _coconut_match_kwargs)  #481 (line in Coconut source)




if TYPE_CHECKING:  #496 (line in Coconut source)
    def _year(fields: T.Dict[str, str]) -> int:  #496 (line in Coconut source)

        if "Y" in fields:  #498 (line in Coconut source)
            return int(fields["Y"])  #498 (line in Coconut source)
        if "y" in fields:  #501 (line in Coconut source)
            return int(fields.get("C", "19" if int(fields["y"]) >= 69 else "20")) * 100 + int(  #502 (line in Coconut source)
                fields["y"])  #503 (line in Coconut source)
        if "C" in fields:  #505 (line in Coconut source)
            return int(fields["C"]) * 100  #505 (line in Coconut source)
        return 1970  #506 (line in Coconut source)


else:  #496 (line in Coconut source)
    @_coconut_match_params('0 fields', {"fields": 'T.Dict[str, str]', "return": 'int'})  #496 (line in Coconut source)
    def _year(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #496 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #496 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #496 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #496 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #496 (line in Coconut source)
        if not _coconut_match_check_5:  #498 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #498 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("fields" in _coconut_match_kwargs)):  #498 (line in Coconut source)
                _coconut_match_temp_45 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("fields")  #498 (line in Coconut source)
                _coconut_match_set_name_fields = _coconut_match_temp_45  #498 (line in Coconut source)
                if not _coconut_match_kwargs:  #498 (line in Coconut source)
                    _coconut_match_check_5 = True  #498 (line in Coconut source)
            if _coconut_match_check_5:  #498 (line in Coconut source)
                fields = _coconut_match_set_name_fields  #498 (line in Coconut source)
                if "Y" in fields:  #498 (line in Coconut source)

                    return int(fields["Y"])  #498 (line in Coconut source)
                else:  #498 (line in Coconut source)
                    _coconut_match_check_5 = False  #498 (line in Coconut source)

        if not _coconut_match_check_5:  #499 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #499 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("fields" in _coconut_match_kwargs)):  #499 (line in Coconut source)
                _coconut_match_temp_46 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("fields")  #499 (line in Coconut source)
                _coconut_match_set_name_fields = _coconut_match_temp_46  #499 (line in Coconut source)
                if not _coconut_match_kwargs:  #499 (line in Coconut source)
                    _coconut_match_check_5 = True  #499 (line in Coconut source)
            if _coconut_match_check_5:  #499 (line in Coconut source)
                fields = _coconut_match_set_name_fields  #499 (line in Coconut source)
                if "y" in fields:  #501 (line in Coconut source)

                    return int(fields.get("C", "19" if int(fields["y"]) >= 69 else "20")) * 100 + int(  #502 (line in Coconut source)
                        fields["y"])  #503 (line in Coconut source)
                else:  #501 (line in Coconut source)
                    _coconut_match_check_5 = False  #499 (line in Coconut source)

        if not _coconut_match_check_5:  #505 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #505 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("fields" in _coconut_match_kwargs)):  #505 (line in Coconut source)
                _coconut_match_temp_47 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("fields")  #505 (line in Coconut source)
                _coconut_match_set_name_fields = _coconut_match_temp_47  #505 (line in Coconut source)
                if not _coconut_match_kwargs:  #505 (line in Coconut source)
                    _coconut_match_check_5 = True  #505 (line in Coconut source)
            if _coconut_match_check_5:  #505 (line in Coconut source)
                fields = _coconut_match_set_name_fields  #505 (line in Coconut source)
                if "C" in fields:  #505 (line in Coconut source)

                    return int(fields["C"]) * 100  #505 (line in Coconut source)
                else:  #505 (line in Coconut source)
                    _coconut_match_check_5 = False  #505 (line in Coconut source)

        if not _coconut_match_check_5:  #506 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #506 (line in Coconut source)
            if _coconut_match_args_len == 1:  #506 (line in Coconut source)
                if not _coconut_match_kwargs:  #506 (line in Coconut source)
                    _coconut_match_check_5 = True  #506 (line in Coconut source)
            if _coconut_match_check_5:  #506 (line in Coconut source)

                return 1970  #506 (line in Coconut source)



        if _coconut_match_check_5 is False:  #496 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _year', _coconut_match_args, _coconut_match_kwargs)  #496 (line in Coconut source)




if TYPE_CHECKING:  #509 (line in Coconut source)
    @_coconut_tco  #509 (line in Coconut source)
    def _day(fields: T.Dict[str, str], locale: TimeLocale) -> Maybe:  #509 (line in Coconut source)

        if "G" in fields or "V" in fields:  #511 (line in Coconut source)
            year = (  #512 (line in Coconut source)
                int(fields["G"])  #513 (line in Coconut source)
                if "G" in fields  #514 (line in Coconut source)
                else int(  #515 (line in Coconut source)
                    fields.get("f", "19" if int(fields.get("g", "70")) >= 69 else "20")  #516 (line in Coconut source)
                ) * 100  #517 (line in Coconut source)
                + int(fields.get("g", "70")))  #518 (line in Coconut source)
            return Just(fromWeekDate(year, int(fields.get("V", "1")), int(fields.get("u", "1"))))  #520 (line in Coconut source)
        if "j" in fields:  #521 (line in Coconut source)
            return fromOrdinalDateValid(  #521 (line in Coconut source)
                _year(fields), int(fields["j"]))  #522 (line in Coconut source)
        month = (  #525 (line in Coconut source)
            _index_of(fields["B"], [n for n, _ in locale.months]) + 1 if "B" in fields  #526 (line in Coconut source)
            else _index_of(  #527 (line in Coconut source)
                _lookup(fields, "b", "h") or "", [a for _, a in locale.months]  #528 (line in Coconut source)
            ) + 1 if "b" in fields or "h" in fields  #529 (line in Coconut source)
            else int(fields.get("m", "1")))  #530 (line in Coconut source)
        return fromGregorianValid(_year(fields), month, int(_lookup(fields, "d", "e") or "1"))  #532 (line in Coconut source)


else:  #509 (line in Coconut source)
    @_coconut_tco  #509 (line in Coconut source)
    @_coconut_match_params('0 fields, locale', {"fields": 'T.Dict[str, str]', "locale": 'TimeLocale', "return": 'Maybe'})  #509 (line in Coconut source)
    def _day(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #509 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #509 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #509 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #509 (line in Coconut source)
        if not _coconut_match_check_6:  #511 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("fields" not in _coconut_match_kwargs):  #511 (line in Coconut source)
                _coconut_match_set_name_fields = _coconut_match_args[0]  #511 (line in Coconut source)
                if not _coconut_match_kwargs:  #511 (line in Coconut source)
                    _coconut_match_check_6 = True  #511 (line in Coconut source)
            if _coconut_match_check_6:  #511 (line in Coconut source)
                fields = _coconut_match_set_name_fields  #511 (line in Coconut source)
                if "G" in fields or "V" in fields:  #511 (line in Coconut source)

                    year = (  #512 (line in Coconut source)
                        int(fields["G"])  #513 (line in Coconut source)
                        if "G" in fields  #514 (line in Coconut source)
                        else int(  #515 (line in Coconut source)
                            fields.get("f", "19" if int(fields.get("g", "70")) >= 69 else "20")  #516 (line in Coconut source)
                        ) * 100  #517 (line in Coconut source)
                        + int(fields.get("g", "70")))  #518 (line in Coconut source)
                    return _coconut_tail_call_of(Just)(fromWeekDate(year, int(fields.get("V", "1")), int(fields.get("u", "1"))))  #520 (line in Coconut source)
                else:  #511 (line in Coconut source)
                    _coconut_match_check_6 = False  #511 (line in Coconut source)

        if not _coconut_match_check_6:  #521 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("fields" not in _coconut_match_kwargs):  #521 (line in Coconut source)
                _coconut_match_set_name_fields = _coconut_match_args[0]  #521 (line in Coconut source)
                if not _coconut_match_kwargs:  #521 (line in Coconut source)
                    _coconut_match_check_6 = True  #521 (line in Coconut source)
            if _coconut_match_check_6:  #521 (line in Coconut source)
                fields = _coconut_match_set_name_fields  #521 (line in Coconut source)
                if "j" in fields:  #521 (line in Coconut source)

                    return _coconut_tail_call_of(fromOrdinalDateValid)(  #521 (line in Coconut source)
                        _year(fields), int(fields["j"]))  #522 (line in Coconut source)
                else:  #521 (line in Coconut source)
                    _coconut_match_check_6 = False  #521 (line in Coconut source)

        if not _coconut_match_check_6:  #524 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("fields" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("locale" in _coconut_match_kwargs)):  #524 (line in Coconut source)
                _coconut_match_temp_48 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("fields")  #524 (line in Coconut source)
                _coconut_match_temp_49 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("locale")  #524 (line in Coconut source)
                _coconut_match_set_name_fields = _coconut_match_temp_48  #524 (line in Coconut source)
                _coconut_match_set_name_locale = _coconut_match_temp_49  #524 (line in Coconut source)
                if not _coconut_match_kwargs:  #524 (line in Coconut source)
                    _coconut_match_check_6 = True  #524 (line in Coconut source)
            if _coconut_match_check_6:  #524 (line in Coconut source)
                fields = _coconut_match_set_name_fields  #524 (line in Coconut source)
                locale = _coconut_match_set_name_locale  #524 (line in Coconut source)

                month = (  #525 (line in Coconut source)
                    _index_of(fields["B"], [n for n, _ in locale.months]) + 1 if "B" in fields  #526 (line in Coconut source)
                    else _index_of(  #527 (line in Coconut source)
                        _lookup(fields, "b", "h") or "", [a for _, a in locale.months]  #528 (line in Coconut source)
                    ) + 1 if "b" in fields or "h" in fields  #529 (line in Coconut source)
                    else int(fields.get("m", "1")))  #530 (line in Coconut source)
                return _coconut_tail_call_of(fromGregorianValid)(_year(fields), month, int(_lookup(fields, "d", "e") or "1"))  #532 (line in Coconut source)



        if _coconut_match_check_6 is False:  #509 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _day', _coconut_match_args, _coconut_match_kwargs)  #509 (line in Coconut source)




def _seconds(fields: T.Dict[str, str]) -> _Fraction:  #535 (line in Coconut source)
    _coconut_where_digits_0 = fields["q"] if "q" in fields else fields.get("Q", "").lstrip(".")  #537 (line in Coconut source)
    _coconut_where_fraction_0 = (  #538 (line in Coconut source)
        _Fraction(int(_coconut_where_digits_0[:12].ljust(12, "0")), _PICO) if _coconut_where_digits_0 else _Fraction(0))  #539 (line in Coconut source)


    return _Fraction(int(fields.get("S", "0"))) + _coconut_where_fraction_0  #536 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_seconds)  #535 (line in Coconut source)


if TYPE_CHECKING:  #543 (line in Coconut source)
    @_coconut_tco  #543 (line in Coconut source)
    def _time_of_day(fields: T.Dict[str, str], locale: TimeLocale) -> Maybe:  #543 (line in Coconut source)

        if "p" in fields or "P" in fields:  #545 (line in Coconut source)
            pm = _index_of(_lookup(fields, "p", "P") or "", locale.amPm) == 1  #546 (line in Coconut source)
            hour12 = int(_lookup(fields, "I", "l", "H", "k") or "12")  #547 (line in Coconut source)
            return _valid_time_of_day(  #548 (line in Coconut source)
                hour12 % 12 + (12 if pm else 0), int(fields.get("M", "0")), _seconds(fields)  #549 (line in Coconut source)
                ) if 1 <= hour12 <= 12 else nothing  #550 (line in Coconut source)
        return _valid_time_of_day(  #551 (line in Coconut source)
            int(_lookup(fields, "H", "k", "I", "l") or "0"),  #552 (line in Coconut source)
            int(fields.get("M", "0")),  #553 (line in Coconut source)
            _seconds(fields))  #554 (line in Coconut source)


else:  #543 (line in Coconut source)
    @_coconut_tco  #543 (line in Coconut source)
    @_coconut_match_params('0 fields, locale', {"fields": 'T.Dict[str, str]', "locale": 'TimeLocale', "return": 'Maybe'})  #543 (line in Coconut source)
    def _time_of_day(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #543 (line in Coconut source)

        _coconut_match_check_7 = False  # type: _coconut.bool  #543 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #543 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #543 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #543 (line in Coconut source)
        if not _coconut_match_check_7:  #545 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #545 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("fields" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("locale" in _coconut_match_kwargs)):  #545 (line in Coconut source)
                _coconut_match_temp_50 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("fields")  #545 (line in Coconut source)
                _coconut_match_temp_51 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("locale")  #545 (line in Coconut source)
                _coconut_match_set_name_fields = _coconut_match_temp_50  #545 (line in Coconut source)
                _coconut_match_set_name_locale = _coconut_match_temp_51  #545 (line in Coconut source)
                if not _coconut_match_kwargs:  #545 (line in Coconut source)
                    _coconut_match_check_7 = True  #545 (line in Coconut source)
            if _coconut_match_check_7:  #545 (line in Coconut source)
                fields = _coconut_match_set_name_fields  #545 (line in Coconut source)
                locale = _coconut_match_set_name_locale  #545 (line in Coconut source)
                if "p" in fields or "P" in fields:  #545 (line in Coconut source)

                    pm = _index_of(_lookup(fields, "p", "P") or "", locale.amPm) == 1  #546 (line in Coconut source)
                    hour12 = int(_lookup(fields, "I", "l", "H", "k") or "12")  #547 (line in Coconut source)
                    if 1 <= hour12 <= 12:  #550 (line in Coconut source)
                        return _coconut_tail_call_of(_valid_time_of_day)(  #548 (line in Coconut source)
                            hour12 % 12 + (12 if pm else 0), int(fields.get("M", "0")), _seconds(fields))  #549 (line in Coconut source)
                    return nothing  #550 (line in Coconut source)
                else:  #545 (line in Coconut source)
                    _coconut_match_check_7 = False  #545 (line in Coconut source)

        if not _coconut_match_check_7:  #551 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #551 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("fields" not in _coconut_match_kwargs):  #551 (line in Coconut source)
                _coconut_match_set_name_fields = _coconut_match_args[0]  #551 (line in Coconut source)
                if not _coconut_match_kwargs:  #551 (line in Coconut source)
                    _coconut_match_check_7 = True  #551 (line in Coconut source)
            if _coconut_match_check_7:  #551 (line in Coconut source)
                fields = _coconut_match_set_name_fields  #551 (line in Coconut source)

                return _coconut_tail_call_of(_valid_time_of_day)(  #551 (line in Coconut source)
                    int(_lookup(fields, "H", "k", "I", "l") or "0"),  #552 (line in Coconut source)
                    int(fields.get("M", "0")),  #553 (line in Coconut source)
                    _seconds(fields))  #554 (line in Coconut source)



        if _coconut_match_check_7 is False:  #543 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _time_of_day', _coconut_match_args, _coconut_match_kwargs)  #543 (line in Coconut source)




@_coconut_tco  #558 (line in Coconut source)
def _valid_time_of_day(h: int, m: int, s: _Fraction) -> Maybe:  #558 (line in Coconut source)
    if 0 <= h <= 23 and 0 <= m <= 59 and 0 <= s < 61:  #561 (line in Coconut source)
        return _coconut_tail_call_of(Just)(  #559 (line in Coconut source)
            TimeOfDay(h, m, s if s.denominator != 1 else int(s)))  #560 (line in Coconut source)
    return nothing  #561 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_valid_time_of_day)  #558 (line in Coconut source)


@_coconut_tco  #564 (line in Coconut source)
def _local_time(fields: T.Dict[str, str], locale: TimeLocale) -> Maybe:  #564 (line in Coconut source)
    return _coconut_tail_call_of((bind))(_day(fields, locale),  #565 (line in Coconut source)
        (lambda day: (fmap)(_coconut_partial(LocalTime, day), _time_of_day(fields, locale))))  #566 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_local_time)  #564 (line in Coconut source)


if TYPE_CHECKING:  #570 (line in Coconut source)
    @_coconut_tco  #570 (line in Coconut source)
    def _build(tp: T.Any, fields: T.Dict[str, str], locale: TimeLocale) -> Maybe:  #570 (line in Coconut source)
        """The value of type tp that the parsed fields describe, or Nothing."""  #570 (line in Coconut source)

        _coconut_case_item_4 = tp  #573 (line in Coconut source)
        if _coconut.bool():  #573 (line in Coconut source)
            return _day(fields, locale)  #573 (line in Coconut source)
        _coconut_case_item_5 = tp  #574 (line in Coconut source)
        if _coconut.bool():  #574 (line in Coconut source)
            return _time_of_day(fields, locale)  #574 (line in Coconut source)
        _coconut_case_item_6 = tp  #575 (line in Coconut source)
        if _coconut.bool():  #575 (line in Coconut source)
            return _local_time(fields, locale)  #575 (line in Coconut source)
        _coconut_case_item_7 = tp  #576 (line in Coconut source)
        if _coconut.bool():  #576 (line in Coconut source)
            _coconut_case_zone_0 = _zone(fields, locale)  #577 (line in Coconut source)
            return Just(_coconut_case_zone_0) if _coconut_case_zone_0 is not None else nothing  #578 (line in Coconut source)
        _coconut_case_item_8 = tp  # type: ignore  #579 (line in Coconut source)
        if _coconut.bool():  # type: ignore  #579 (line in Coconut source)
            return (Just(posixSecondsToUTCTime(int(fields["s"]) + _seconds({"Q": fields["Q"]} if "Q" in fields else {}))) if "s" in fields else (fmap)(lambda zt: localTimeToUTC(zt.zonedTimeZone, zt.zonedTimeToLocalTime), _build(ZonedTime, fields, locale)))  # type: ignore  #579 (line in Coconut source)
        _coconut_case_item_9 = tp  #587 (line in Coconut source)
        if _coconut.bool():  #587 (line in Coconut source)
            _coconut_case_zone_1 = _zone(fields, locale)  #588 (line in Coconut source)
            return nothing if _coconut_case_zone_1 is None and ("Z" in fields or "z" in fields) else (fmap)(  #589 (line in Coconut source)
                lambda lt: ZonedTime(lt, _coconut_case_zone_1 or utc),  #590 (line in Coconut source)
                _local_time(fields, locale))  #589 (line in Coconut source)
        raise TypeError(f"parseTimeM: can't parse a {tp!r}")  #593 (line in Coconut source)


else:  #570 (line in Coconut source)
    @_coconut_tco  #570 (line in Coconut source)
    @_coconut_match_params('0 tp, fields, locale', {"tp": 'T.Any', "fields": 'T.Dict[str, str]', "locale": 'TimeLocale', "return": 'Maybe'})  #570 (line in Coconut source)
    def _build(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #570 (line in Coconut source)
        """The value of type tp that the parsed fields describe, or Nothing."""  #570 (line in Coconut source)

        _coconut_match_check_8 = False  # type: _coconut.bool  #570 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #570 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #570 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #570 (line in Coconut source)
        if not _coconut_match_check_8:  #573 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #573 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("fields" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("locale" in _coconut_match_kwargs)):  #573 (line in Coconut source)
                if _coconut_match_args[0] == Day:  #573 (line in Coconut source)
                    _coconut_match_temp_52 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("fields")  #573 (line in Coconut source)
                    _coconut_match_temp_53 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("locale")  #573 (line in Coconut source)
                    _coconut_match_set_name_fields = _coconut_match_temp_52  #573 (line in Coconut source)
                    _coconut_match_set_name_locale = _coconut_match_temp_53  #573 (line in Coconut source)
                    if not _coconut_match_kwargs:  #573 (line in Coconut source)
                        _coconut_match_check_8 = True  #573 (line in Coconut source)
            if _coconut_match_check_8:  #573 (line in Coconut source)
                fields = _coconut_match_set_name_fields  #573 (line in Coconut source)
                locale = _coconut_match_set_name_locale  #573 (line in Coconut source)

                return _coconut_tail_call_of(_day)(fields, locale)  #573 (line in Coconut source)

        if not _coconut_match_check_8:  #574 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #574 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("fields" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("locale" in _coconut_match_kwargs)):  #574 (line in Coconut source)
                if _coconut_match_args[0] == TimeOfDay:  #574 (line in Coconut source)
                    _coconut_match_temp_54 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("fields")  #574 (line in Coconut source)
                    _coconut_match_temp_55 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("locale")  #574 (line in Coconut source)
                    _coconut_match_set_name_fields = _coconut_match_temp_54  #574 (line in Coconut source)
                    _coconut_match_set_name_locale = _coconut_match_temp_55  #574 (line in Coconut source)
                    if not _coconut_match_kwargs:  #574 (line in Coconut source)
                        _coconut_match_check_8 = True  #574 (line in Coconut source)
            if _coconut_match_check_8:  #574 (line in Coconut source)
                fields = _coconut_match_set_name_fields  #574 (line in Coconut source)
                locale = _coconut_match_set_name_locale  #574 (line in Coconut source)

                return _coconut_tail_call_of(_time_of_day)(fields, locale)  #574 (line in Coconut source)

        if not _coconut_match_check_8:  #575 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #575 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("fields" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("locale" in _coconut_match_kwargs)):  #575 (line in Coconut source)
                if _coconut_match_args[0] == LocalTime:  #575 (line in Coconut source)
                    _coconut_match_temp_56 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("fields")  #575 (line in Coconut source)
                    _coconut_match_temp_57 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("locale")  #575 (line in Coconut source)
                    _coconut_match_set_name_fields = _coconut_match_temp_56  #575 (line in Coconut source)
                    _coconut_match_set_name_locale = _coconut_match_temp_57  #575 (line in Coconut source)
                    if not _coconut_match_kwargs:  #575 (line in Coconut source)
                        _coconut_match_check_8 = True  #575 (line in Coconut source)
            if _coconut_match_check_8:  #575 (line in Coconut source)
                fields = _coconut_match_set_name_fields  #575 (line in Coconut source)
                locale = _coconut_match_set_name_locale  #575 (line in Coconut source)

                return _coconut_tail_call_of(_local_time)(fields, locale)  #575 (line in Coconut source)

        if not _coconut_match_check_8:  #576 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #576 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("fields" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("locale" in _coconut_match_kwargs)):  #576 (line in Coconut source)
                if _coconut_match_args[0] == TimeZone:  #576 (line in Coconut source)
                    _coconut_match_temp_58 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("fields")  #576 (line in Coconut source)
                    _coconut_match_temp_59 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("locale")  #576 (line in Coconut source)
                    _coconut_match_set_name_fields = _coconut_match_temp_58  #576 (line in Coconut source)
                    _coconut_match_set_name_locale = _coconut_match_temp_59  #576 (line in Coconut source)
                    if not _coconut_match_kwargs:  #576 (line in Coconut source)
                        _coconut_match_check_8 = True  #576 (line in Coconut source)
            if _coconut_match_check_8:  #576 (line in Coconut source)
                fields = _coconut_match_set_name_fields  #576 (line in Coconut source)
                locale = _coconut_match_set_name_locale  #576 (line in Coconut source)

                zone = _zone(fields, locale)  #577 (line in Coconut source)
                if zone is not None:  #578 (line in Coconut source)
                    return _coconut_tail_call_of(Just)(zone)  #578 (line in Coconut source)
                return nothing  #578 (line in Coconut source)

        if not _coconut_match_check_8:  # type: ignore  #579 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  # type: ignore  #579 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("fields" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("locale" in _coconut_match_kwargs)):  # type: ignore  #579 (line in Coconut source)
                if _coconut_match_args[0] == UTCTime:  # type: ignore  #579 (line in Coconut source)
                    _coconut_match_temp_60 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("fields")  # type: ignore  #579 (line in Coconut source)
                    _coconut_match_temp_61 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("locale")  # type: ignore  #579 (line in Coconut source)
                    _coconut_match_set_name_fields = _coconut_match_temp_60  # type: ignore  #579 (line in Coconut source)
                    _coconut_match_set_name_locale = _coconut_match_temp_61  # type: ignore  #579 (line in Coconut source)
                    if not _coconut_match_kwargs:  # type: ignore  #579 (line in Coconut source)
                        _coconut_match_check_8 = True  # type: ignore  #579 (line in Coconut source)
            if _coconut_match_check_8:  # type: ignore  #579 (line in Coconut source)
                fields = _coconut_match_set_name_fields  # type: ignore  #579 (line in Coconut source)
                locale = _coconut_match_set_name_locale  # type: ignore  #579 (line in Coconut source)

                if "s" in fields:  # type: ignore  #579 (line in Coconut source)
                    return _coconut_tail_call_of(Just)(posixSecondsToUTCTime(int(fields["s"]) + _seconds({"Q": fields["Q"]} if "Q" in fields else {})))  # type: ignore  #579 (line in Coconut source)
                return (fmap)(lambda zt: localTimeToUTC(zt.zonedTimeZone, zt.zonedTimeToLocalTime), _build(ZonedTime, fields, locale))  # type: ignore  #579 (line in Coconut source)

        if not _coconut_match_check_8:  #587 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #587 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("fields" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("locale" in _coconut_match_kwargs)):  #587 (line in Coconut source)
                if _coconut_match_args[0] == ZonedTime:  #587 (line in Coconut source)
                    _coconut_match_temp_62 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("fields")  #587 (line in Coconut source)
                    _coconut_match_temp_63 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("locale")  #587 (line in Coconut source)
                    _coconut_match_set_name_fields = _coconut_match_temp_62  #587 (line in Coconut source)
                    _coconut_match_set_name_locale = _coconut_match_temp_63  #587 (line in Coconut source)
                    if not _coconut_match_kwargs:  #587 (line in Coconut source)
                        _coconut_match_check_8 = True  #587 (line in Coconut source)
            if _coconut_match_check_8:  #587 (line in Coconut source)
                fields = _coconut_match_set_name_fields  #587 (line in Coconut source)
                locale = _coconut_match_set_name_locale  #587 (line in Coconut source)

                zone = _zone(fields, locale)  #588 (line in Coconut source)
                return nothing if zone is None and ("Z" in fields or "z" in fields) else (fmap)(  #589 (line in Coconut source)
                    lambda lt: ZonedTime(lt, zone or utc),  #590 (line in Coconut source)
                    _local_time(fields, locale))  #589 (line in Coconut source)

        if not _coconut_match_check_8:  #592 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #592 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("tp" not in _coconut_match_kwargs):  #592 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_args[0]  #592 (line in Coconut source)
                if not _coconut_match_kwargs:  #592 (line in Coconut source)
                    _coconut_match_check_8 = True  #592 (line in Coconut source)
            if _coconut_match_check_8:  #592 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #592 (line in Coconut source)

                raise TypeError(f"parseTimeM: can't parse a {tp!r}")  #593 (line in Coconut source)



        if _coconut_match_check_8 is False:  #570 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _build', _coconut_match_args, _coconut_match_kwargs)  #570 (line in Coconut source)




@_coconut_tco  #596 (line in Coconut source)
def _fields(  #596 (line in Coconut source)
    accept_ws: bool,  #597 (line in Coconut source)
    locale: TimeLocale,  #598 (line in Coconut source)
    fmt: str,  #599 (line in Coconut source)
    s: str  #600 (line in Coconut source)
    ) -> Maybe[T.Dict[str, str]]:  #601 (line in Coconut source)
    """The text that each specifier in fmt parsed."""  #602 (line in Coconut source)
    regex, letters = _format_re(locale, fmt)  #603 (line in Coconut source)
    found = _re.fullmatch(  #604 (line in Coconut source)
        (r"\s*" if accept_ws else "") + regex + (r"\s*" if accept_ws else ""),  #605 (line in Coconut source)
        s,  #606 (line in Coconut source)
        _re.IGNORECASE)  #607 (line in Coconut source)
    if found is not None:  #611 (line in Coconut source)
        return _coconut_tail_call_of(Just)({c: text.strip() for c, text in zip(letters, found.groups())})  #610 (line in Coconut source)
    return nothing  #612 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fields)  #596 (line in Coconut source)


@_coconut_tco  #616 (line in Coconut source)
def _parse(  #616 (line in Coconut source)
    tp: T.Any,  #617 (line in Coconut source)
    accept_ws: bool,  #618 (line in Coconut source)
    locale: TimeLocale,  #619 (line in Coconut source)
    pairs: _coconut.typing.Iterable[(_coconut.typing.Tuple[str, str])]  #620 (line in Coconut source)
    ) -> Maybe:  #621 (line in Coconut source)
    """What all the formats and the strings they parse describe together."""  #622 (line in Coconut source)
    return _coconut_tail_call_of((bind))(traverse(lambda pair: _fields(accept_ws, locale, *pair), list(pairs)),  #623 (line in Coconut source)
        (lambda found: _build(  #624 (line in Coconut source)
            unalias(tp), dict(flatten((fields.items() for fields in found))), locale)))  #625 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse)  #616 (line in Coconut source)


@_coconut_tco  #630 (line in Coconut source)
def parseTimeM(  #630 (line in Coconut source)
    tp: T.Any,  #631 (line in Coconut source)
    accept_ws: bool,  #632 (line in Coconut source)
    locale: TimeLocale,  #633 (line in Coconut source)
    fmt: str,  #634 (line in Coconut source)
    s: str  #635 (line in Coconut source)
    ) -> T.Any:  #636 (line in Coconut source)
    """
    parseTimeM :: (MonadFail m, ParseTime t) => Bool -> TimeLocale -> String -> String -> m t
    -- parses s with fmt as a tp (Day, TimeOfDay, LocalTime, TimeZone,
    --  ZonedTime, or UTCTime), giving pure(value) or fail(message); with
    --  accept_ws, s can have leading and trailing whitespace
    """  #642 (line in Coconut source)
    result = _parse(tp, accept_ws, locale, [(fmt, s),])  #643 (line in Coconut source)
    if (isinstance)(result, Just):  #646 (line in Coconut source)
        return _coconut_tail_call_of(pure)(result.x)  #645 (line in Coconut source)
    return _coconut_tail_call_of(fail)(f"parseTimeM: no parse of {s!r}")  #647 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseTimeM)  #630 (line in Coconut source)


@_coconut_tco  #651 (line in Coconut source)
def parseTimeOrError(  #651 (line in Coconut source)
    tp: T.Any,  #652 (line in Coconut source)
    accept_ws: bool,  #653 (line in Coconut source)
    locale: TimeLocale,  #654 (line in Coconut source)
    fmt: str,  #655 (line in Coconut source)
    s: str  #656 (line in Coconut source)
    ) -> T.Any:  #657 (line in Coconut source)
    """
    parseTimeOrError :: ParseTime t => Bool -> TimeLocale -> String -> String -> t
    -- parseTimeM, raising ValueError when s doesn't parse
    """  #661 (line in Coconut source)
    result = _parse(tp, accept_ws, locale, [(fmt, s),])  #662 (line in Coconut source)
    if (isinstance)(result, Just):  #663 (line in Coconut source)
        return result.x  #663 (line in Coconut source)
    return _coconut_tail_call_of(_no_parse)(s)  #663 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseTimeOrError)  #651 (line in Coconut source)


def _no_parse(s: str) -> T.NoReturn:  #666 (line in Coconut source)
    raise ValueError(f"parseTimeOrError: no parse of {s!r}")  #667 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_no_parse)  #666 (line in Coconut source)


@_coconut_tco  #670 (line in Coconut source)
def parseTimeMultipleM(  #670 (line in Coconut source)
    tp: T.Any,  #671 (line in Coconut source)
    accept_ws: bool,  #672 (line in Coconut source)
    locale: TimeLocale,  #673 (line in Coconut source)
    pairs: _coconut.typing.Iterable[(_coconut.typing.Tuple[str, str])]  #674 (line in Coconut source)
    ) -> T.Any:  #675 (line in Coconut source)
    """
    parseTimeMultipleM :: (MonadFail m, ParseTime t) => Bool -> TimeLocale -> [(String, String)] -> m t
    -- parses several (format, input) pairs that each give part of the time
    """  #679 (line in Coconut source)
    result = _parse(tp, accept_ws, locale, pairs)  #680 (line in Coconut source)
    if (isinstance)(result, Just):  #681 (line in Coconut source)
        return _coconut_tail_call_of(pure)(result.x)  #681 (line in Coconut source)
    return _coconut_tail_call_of(fail)("parseTimeMultipleM: no parse")  #681 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseTimeMultipleM)  #670 (line in Coconut source)


def readSTime(  #684 (line in Coconut source)
    tp: T.Any,  #685 (line in Coconut source)
    accept_ws: bool,  #686 (line in Coconut source)
    locale: TimeLocale,  #687 (line in Coconut source)
    fmt: str,  #688 (line in Coconut source)
    s: str  #689 (line in Coconut source)
    ) -> T.List[(_coconut.typing.Tuple[T.Any, str])]:  #690 (line in Coconut source)
    """
    readSTime :: ParseTime t => Bool -> TimeLocale -> String -> ReadS t
    -- parses the start of s (with leading whitespace, if accept_ws), giving
    --  each result with what's left
    """  #695 (line in Coconut source)
    start = len(s) - len(s.lstrip()) if accept_ws else 0  #696 (line in Coconut source)
    results = [  #697 (line in Coconut source)
        (_parse(tp, False, locale, [(fmt, s[start:end]),]), s[end:])  #698 (line in Coconut source)
        for end in range(start, len(s) + 1)]  #699 (line in Coconut source)
    return [(r.x, rest) for r, rest in results if (isinstance)(r, Just)]  #701 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readSTime)  #684 (line in Coconut source)


@_coconut_tco  #704 (line in Coconut source)
def readPTime(tp: T.Any, accept_ws: bool, locale: TimeLocale, fmt: str) -> ReadP:  #704 (line in Coconut source)
    """
    readPTime :: ParseTime t => Bool -> TimeLocale -> String -> ReadP t
    """  #707 (line in Coconut source)
    return _coconut_tail_call_of(readS_to_P)(_coconut_partial(readSTime, tp, accept_ws, locale, fmt))  #708 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readPTime)  #704 (line in Coconut source)


def iso8601DateFormat(time_format: Maybe[str]) -> str:  #711 (line in Coconut source)
    """
    iso8601DateFormat :: Maybe String -> String
    -- %Y-%m-%d, and T and time_format if there is one
    """  #715 (line in Coconut source)
    return "%Y-%m-%d" + maybe("", (_coconut_left_section(_coconut.operator.add, "T")), time_format)  #716 (line in Coconut source)


#: rfc822DateFormat :: String
if not TYPE_CHECKING: _coconut_lazy_annotate_def(iso8601DateFormat)  #711 (line in Coconut source)


rfc822DateFormat: str = "%a, %_d %b %Y %H:%M:%S %Z"  #720 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #720 (line in Coconut source)


__all__ = [  #723 (line in Coconut source)
    "TimeLocale",  #724 (line in Coconut source)
    "defaultTimeLocale",  #725 (line in Coconut source)
    "formatTime",  #726 (line in Coconut source)
    "parseTimeM",  #727 (line in Coconut source)
    "parseTimeOrError",  #728 (line in Coconut source)
    "parseTimeMultipleM",  #729 (line in Coconut source)
    "readSTime",  #730 (line in Coconut source)
    "readPTime",  #731 (line in Coconut source)
    "iso8601DateFormat",  #732 (line in Coconut source)
    "rfc822DateFormat"]  #733 (line in Coconut source)
