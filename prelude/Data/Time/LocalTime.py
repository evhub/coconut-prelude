#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x90692fa7

# Compiled with Coconut version 3.4.0-post_dev10
# This file was compiled from ../../../prelude-source/Data/Time/LocalTime.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Time.LocalTime: times of day, local (calendar and clock) times, time
zones, and times in a zone (the time package).

    tz = hoursToTimeZone(-5)
    local = utcToLocalTime(tz, t)
    localTimeToUTC(tz, local) == t
    getZonedTime |> unIO  # the current time in the system's time zone
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev10', '39', True)
_coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
_coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__))))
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
import time as _time  #12 (line in Coconut source)
import math as _math  #13 (line in Coconut source)
from fractions import Fraction as _Fraction  #14 (line in Coconut source)

from prelude.base.types import Maybe  #16 (line in Coconut source)
from prelude.base.types import Just  #16 (line in Coconut source)
from prelude.base.types import nothing  #16 (line in Coconut source)
from prelude.base.io import IO  #17 (line in Coconut source)
from prelude.Data.Time.Calendar import Day  #18 (line in Coconut source)
from prelude.Data.Time.Calendar import addDays  #18 (line in Coconut source)
from prelude.Data.Time.Calendar import showGregorian  #18 (line in Coconut source)
from prelude.Data.Time.Clock import DiffTime  #19 (line in Coconut source)
from prelude.Data.Time.Clock import NominalDiffTime  #19 (line in Coconut source)
from prelude.Data.Time.Clock import UTCTime  #19 (line in Coconut source)
from prelude.Data.Time.Clock import _PICO  #19 (line in Coconut source)
from prelude.Data.Time.Clock import _to_pico  #19 (line in Coconut source)
from prelude.Data.Time.Clock import _hms  #19 (line in Coconut source)
from prelude.Data.Time.Clock import _show_hms  #19 (line in Coconut source)
from prelude.Data.Time.Clock import posixSecondsToUTCTime  #19 (line in Coconut source)
from prelude.Data.Time.Clock import utcTimeToPOSIXSeconds  #19 (line in Coconut source)
from prelude.Data.Time.Clock import getCurrentTime  #19 (line in Coconut source)


# Times of day:


class TimeOfDay(_coconut.typing.NamedTuple("TimeOfDay", [("todHour", 'int'), ("todMin", 'int'), ("todSec", 'T.Any')])):  #36 (line in Coconut source)
    """
    data TimeOfDay = TimeOfDay {todHour :: Int, todMin :: Int, todSec :: Pico}
    -- todSec is a number of seconds (an int, Fraction, or float), which can
    --  be 60 or more in a leap second; shown as HH:MM:SS[.sss]
    """  #41 (line in Coconut source)
    __slots__ = ()  #36 (line in Coconut source)
    _coconut_is_data = True  #36 (line in Coconut source)
    __match_args__ = ('todHour', 'todMin', 'todSec')  #36 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #36 (line in Coconut source)
    def __eq__(self, other):  #36 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #36 (line in Coconut source)
    def __hash__(self):  #36 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #36 (line in Coconut source)
    if not TYPE_CHECKING:  #36 (line in Coconut source)
        todHour: int  #36 (line in Coconut source)
        todMin: int  #36 (line in Coconut source)
        todSec: T.Any  #36 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #36 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #36 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #36 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #36 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #36 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (todHour, todMin, todSec,) = _coconut.data_field_getters(3)  #36 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #36 (line in Coconut source)
    __record_syntax__ = True  #42 (line in Coconut source)

    @_coconut_tco  #44 (line in Coconut source)
    def __show__(self) -> str:  #44 (line in Coconut source)
        return _coconut_tail_call_of(_show_hms)(self.todHour, self.todMin, self.todSec)  #44 (line in Coconut source)


#: midnight :: TimeOfDay

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('todHour', 'todMin', 'todSec'))  #44 (line in Coconut source)

midnight: TimeOfDay = TimeOfDay(0, 0, 0)  #48 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #48 (line in Coconut source)

#: midday :: TimeOfDay
midday: TimeOfDay = TimeOfDay(12, 0, 0)  #51 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #51 (line in Coconut source)


@_coconut_tco  #54 (line in Coconut source)
def makeTimeOfDayValid(hour: int, minute: int, sec: T.Any) -> Maybe:  #54 (line in Coconut source)
    """
    makeTimeOfDayValid :: Int -> Int -> Pico -> Maybe TimeOfDay
    """  #57 (line in Coconut source)
    if 0 <= hour <= 23 and 0 <= minute <= 59 and 0 <= sec < 61:  #58 (line in Coconut source)
        return _coconut_tail_call_of(Just)(TimeOfDay(hour, minute, sec))  #58 (line in Coconut source)
    return nothing  #58 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(makeTimeOfDayValid)  #54 (line in Coconut source)


def timeToTimeOfDay(t: DiffTime) -> TimeOfDay:  #61 (line in Coconut source)
    """
    timeToTimeOfDay :: DiffTime -> TimeOfDay
    -- the time of day, from the time since midnight
    """  #65 (line in Coconut source)
    _coconut_where_h_0, _coconut_where_m_0, _coconut_where_s_0 = _hms(t.picoseconds)  #67 (line in Coconut source)


    return TimeOfDay(_coconut_where_h_0, _coconut_where_m_0, _Fraction(_coconut_where_s_0, _PICO))  #66 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(timeToTimeOfDay)  #61 (line in Coconut source)


@_coconut_tco  #66 (line in Coconut source)
def timeOfDayToTime(tod: TimeOfDay) -> DiffTime:  #70 (line in Coconut source)
    """
    timeOfDayToTime :: TimeOfDay -> DiffTime
    -- the time since midnight
    """  #74 (line in Coconut source)
    return _coconut_tail_call_of(DiffTime)((tod.todHour * 60 + tod.todMin) * 60 * _PICO + _to_pico(tod.todSec))  #75 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(timeOfDayToTime)  #70 (line in Coconut source)


@_coconut_tco  #78 (line in Coconut source)
def dayFractionToTimeOfDay(fraction: T.Any) -> TimeOfDay:  #78 (line in Coconut source)
    """
    dayFractionToTimeOfDay :: Rational -> TimeOfDay
    """  #81 (line in Coconut source)
    return _coconut_tail_call_of(timeToTimeOfDay)(DiffTime(_math.floor(_Fraction(fraction) * 86400 * _PICO)))  #82 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dayFractionToTimeOfDay)  #78 (line in Coconut source)


@_coconut_tco  #85 (line in Coconut source)
def timeOfDayToDayFraction(tod: TimeOfDay) -> _Fraction:  #85 (line in Coconut source)
    """
    timeOfDayToDayFraction :: TimeOfDay -> Rational
    """  #88 (line in Coconut source)
    return _coconut_tail_call_of(_Fraction)(timeOfDayToTime(tod).picoseconds, 86400 * _PICO)  #89 (line in Coconut source)


# Time zones:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(timeOfDayToDayFraction)  #85 (line in Coconut source)


class TimeZone(_coconut.typing.NamedTuple("TimeZone", [("timeZoneMinutes", 'int'), ("timeZoneSummerOnly", 'bool'), ("timeZoneName", 'str')])):  #95 (line in Coconut source)
    """
    data TimeZone = TimeZone {timeZoneMinutes :: Int, timeZoneSummerOnly :: Bool, timeZoneName :: String}
    -- an offset from UTC in minutes; shown as its name, or as +HHMM if it
    --  has none
    """  #100 (line in Coconut source)
    __slots__ = ()  #95 (line in Coconut source)
    _coconut_is_data = True  #95 (line in Coconut source)
    __match_args__ = ('timeZoneMinutes', 'timeZoneSummerOnly', 'timeZoneName')  #95 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #95 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #95 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #95 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #95 (line in Coconut source)
    def __eq__(self, other):  #95 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #95 (line in Coconut source)
    def __hash__(self):  #95 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #95 (line in Coconut source)
    if not TYPE_CHECKING:  #95 (line in Coconut source)
        timeZoneMinutes: int  #95 (line in Coconut source)
        timeZoneSummerOnly: bool  #95 (line in Coconut source)
        timeZoneName: str  #95 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #95 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #95 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #95 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #95 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #95 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (timeZoneMinutes, timeZoneSummerOnly, timeZoneName,) = _coconut.data_field_getters(3)  #95 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #95 (line in Coconut source)
    def __new__(cls, timeZoneMinutes: int, timeZoneSummerOnly: bool=False, timeZoneName: str=""):  #95 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (timeZoneMinutes, timeZoneSummerOnly, timeZoneName))  #95 (line in Coconut source)
    if not TYPE_CHECKING:  #95 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0], 2: __new__.__defaults__[1]}  #95 (line in Coconut source)
        _field_defaults = {"timeZoneSummerOnly": __new__.__defaults__[0], "timeZoneName": __new__.__defaults__[1]}  #95 (line in Coconut source)
    __record_syntax__ = True  #101 (line in Coconut source)

    def __show__(self) -> str:  #103 (line in Coconut source)
        return self.timeZoneName or timeZoneOffsetString(self)  #103 (line in Coconut source)


#: utc :: TimeZone

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('timeZoneMinutes', 'timeZoneSummerOnly', 'timeZoneName'))  #103 (line in Coconut source)

utc: TimeZone = TimeZone(0, False, "UTC")  #107 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #107 (line in Coconut source)


@_coconut_tco  #110 (line in Coconut source)
def minutesToTimeZone(minutes: int) -> TimeZone:  #110 (line in Coconut source)
    """
    minutesToTimeZone :: Int -> TimeZone
    """  #113 (line in Coconut source)
    return _coconut_tail_call_of(TimeZone)(minutes, False, "")  #114 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(minutesToTimeZone)  #110 (line in Coconut source)


@_coconut_tco  #117 (line in Coconut source)
def hoursToTimeZone(hours: int) -> TimeZone:  #117 (line in Coconut source)
    """
    hoursToTimeZone :: Int -> TimeZone
    """  #120 (line in Coconut source)
    return _coconut_tail_call_of(minutesToTimeZone)(hours * 60)  #121 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hoursToTimeZone)  #117 (line in Coconut source)


def timeZoneOffsetString_(separator: _coconut.typing.Optional[str], tz: TimeZone) -> str:  #124 (line in Coconut source)
    """
    timeZoneOffsetString' :: Maybe Char -> TimeZone -> String
    -- +HHMM, or with a separator such as ":", +HH:MM
    """  #128 (line in Coconut source)
    _coconut_where_sign_0 = "-" if tz.timeZoneMinutes < 0 else "+"  #130 (line in Coconut source)
    _coconut_where_h_1, _coconut_where_m_1 = divmod(abs(tz.timeZoneMinutes), 60)  #131 (line in Coconut source)


    return "{_coconut_format_0}{_coconut_format_1:02d}{_coconut_format_2}{_coconut_format_3:02d}".format(_coconut_format_0=(_coconut_where_sign_0), _coconut_format_1=(_coconut_where_h_1), _coconut_format_2=(separator or ''), _coconut_format_3=(_coconut_where_m_1))  #129 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(timeZoneOffsetString_)  #124 (line in Coconut source)


@_coconut_tco  #129 (line in Coconut source)
def timeZoneOffsetString(tz: TimeZone) -> str:  #134 (line in Coconut source)
    """
    timeZoneOffsetString :: TimeZone -> String
    -- +HHMM
    """  #138 (line in Coconut source)
    return _coconut_tail_call_of(timeZoneOffsetString_)(None, tz)  #139 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(timeZoneOffsetString)  #134 (line in Coconut source)


def _system_zone(posix_seconds: int) -> TimeZone:  #142 (line in Coconut source)
    _coconut_where_local_0 = _time.localtime(posix_seconds)  #144 (line in Coconut source)


    return TimeZone(_coconut_where_local_0.tm_gmtoff // 60, bool(_coconut_where_local_0.tm_isdst > 0), _coconut_where_local_0.tm_zone)  #143 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_system_zone)  #142 (line in Coconut source)


@_coconut_tco  #143 (line in Coconut source)
def getTimeZone(t: UTCTime) -> IO[TimeZone]:  #147 (line in Coconut source)
    """
    getTimeZone :: UTCTime -> IO TimeZone
    -- the system's time zone at time t (with daylight saving time)
    """  #151 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _system_zone(_math.floor(utcTimeToPOSIXSeconds(t).seconds())))  #152 (line in Coconut source)


#: getCurrentTimeZone :: IO TimeZone
if not TYPE_CHECKING: _coconut_lazy_annotate_def(getTimeZone)  #147 (line in Coconut source)


getCurrentTimeZone: IO[TimeZone] = IO(lambda: _system_zone(int(_time.time())))  #156 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #156 (line in Coconut source)


# Local times:


class LocalTime(_coconut.typing.NamedTuple("LocalTime", [("localDay", 'Day'), ("localTimeOfDay", 'TimeOfDay')])):  #162 (line in Coconut source)
    """
    data LocalTime = LocalTime {localDay :: Day, localTimeOfDay :: TimeOfDay}
    -- a calendar day and a time of day, in no particular zone
    """  #166 (line in Coconut source)
    __slots__ = ()  #162 (line in Coconut source)
    _coconut_is_data = True  #162 (line in Coconut source)
    __match_args__ = ('localDay', 'localTimeOfDay')  #162 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #162 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #162 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #162 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #162 (line in Coconut source)
    def __eq__(self, other):  #162 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #162 (line in Coconut source)
    def __hash__(self):  #162 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #162 (line in Coconut source)
    if not TYPE_CHECKING:  #162 (line in Coconut source)
        localDay: Day  #162 (line in Coconut source)
        localTimeOfDay: TimeOfDay  #162 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #162 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #162 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #162 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #162 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #162 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (localDay, localTimeOfDay,) = _coconut.data_field_getters(2)  #162 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #162 (line in Coconut source)
    __record_syntax__ = True  #167 (line in Coconut source)

    def __show__(self) -> str:  #169 (line in Coconut source)
        return showGregorian(self.localDay) + " " + self.localTimeOfDay.__show__()  #169 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('localDay', 'localTimeOfDay'))  #169 (line in Coconut source)

def _shift(minutes: int, day: Day, t: DiffTime) -> (_coconut.typing.Tuple[Day, DiffTime]):  #172 (line in Coconut source)
    """Moves a day and time since midnight by minutes (a leap second stays in its day)."""  #173 (line in Coconut source)
    _coconut_where_days_0, _coconut_where_pico_0 = (divmod(t.picoseconds + minutes * 60 * _PICO, 86400 * _PICO) if t.picoseconds < 86400 * _PICO else (0, t.picoseconds + minutes * 60 * _PICO))  #175 (line in Coconut source)


    return (addDays(_coconut_where_days_0, day), DiffTime(_coconut_where_pico_0))  #174 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_shift)  #172 (line in Coconut source)


def utcToLocalTime(tz: TimeZone, t: UTCTime) -> LocalTime:  #182 (line in Coconut source)
    """
    utcToLocalTime :: TimeZone -> UTCTime -> LocalTime
    """  #185 (line in Coconut source)
    _coconut_where_day_0, _coconut_where_tod_0 = _shift(tz.timeZoneMinutes, t.utctDay, t.utctDayTime)  #187 (line in Coconut source)


    return LocalTime(_coconut_where_day_0, timeToTimeOfDay(_coconut_where_tod_0))  #186 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(utcToLocalTime)  #182 (line in Coconut source)


@_coconut_tco  #186 (line in Coconut source)
def localTimeToUTC(tz: TimeZone, t: LocalTime) -> UTCTime:  #190 (line in Coconut source)
    """
    localTimeToUTC :: TimeZone -> LocalTime -> UTCTime
    """  #193 (line in Coconut source)
    return _coconut_tail_call_of(UTCTime)(*_shift(-tz.timeZoneMinutes, t.localDay, timeOfDayToTime(t.localTimeOfDay)))  #194 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(localTimeToUTC)  #190 (line in Coconut source)


@_coconut_tco  #197 (line in Coconut source)
def addLocalTime(x: T.Any, t: LocalTime) -> LocalTime:  #197 (line in Coconut source)
    """
    addLocalTime :: NominalDiffTime -> LocalTime -> LocalTime
    """  #200 (line in Coconut source)
    return _coconut_tail_call_of(utcToLocalTime)(utc, posixSecondsToUTCTime(utcTimeToPOSIXSeconds(localTimeToUTC(utc, t)) + x))  #201 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(addLocalTime)  #197 (line in Coconut source)


def diffLocalTime(a: LocalTime, b: LocalTime) -> NominalDiffTime:  #204 (line in Coconut source)
    """
    diffLocalTime :: LocalTime -> LocalTime -> NominalDiffTime
    -- a - b
    """  #208 (line in Coconut source)
    return utcTimeToPOSIXSeconds(localTimeToUTC(utc, a)) - utcTimeToPOSIXSeconds(localTimeToUTC(utc, b))  #209 (line in Coconut source)


# Zoned times:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(diffLocalTime)  #204 (line in Coconut source)


class ZonedTime(_coconut.typing.NamedTuple("ZonedTime", [("zonedTimeToLocalTime", 'LocalTime'), ("zonedTimeZone", 'TimeZone')])):  #215 (line in Coconut source)
    """
    data ZonedTime = ZonedTime {zonedTimeToLocalTime :: LocalTime, zonedTimeZone :: TimeZone}
    -- a local time and the zone it's in
    """  #219 (line in Coconut source)
    __slots__ = ()  #215 (line in Coconut source)
    _coconut_is_data = True  #215 (line in Coconut source)
    __match_args__ = ('zonedTimeToLocalTime', 'zonedTimeZone')  #215 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #215 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #215 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #215 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #215 (line in Coconut source)
    def __eq__(self, other):  #215 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #215 (line in Coconut source)
    def __hash__(self):  #215 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #215 (line in Coconut source)
    if not TYPE_CHECKING:  #215 (line in Coconut source)
        zonedTimeToLocalTime: LocalTime  #215 (line in Coconut source)
        zonedTimeZone: TimeZone  #215 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #215 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #215 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #215 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #215 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #215 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (zonedTimeToLocalTime, zonedTimeZone,) = _coconut.data_field_getters(2)  #215 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #215 (line in Coconut source)
    __record_syntax__ = True  #220 (line in Coconut source)

    def __show__(self) -> str:  #222 (line in Coconut source)
        return self.zonedTimeToLocalTime.__show__() + " " + self.zonedTimeZone.__show__()  #222 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('zonedTimeToLocalTime', 'zonedTimeZone'))  #222 (line in Coconut source)

@_coconut_tco  #225 (line in Coconut source)
def utcToZonedTime(tz: TimeZone, t: UTCTime) -> ZonedTime:  #225 (line in Coconut source)
    """
    utcToZonedTime :: TimeZone -> UTCTime -> ZonedTime
    """  #228 (line in Coconut source)
    return _coconut_tail_call_of(ZonedTime)(utcToLocalTime(tz, t), tz)  #229 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(utcToZonedTime)  #225 (line in Coconut source)


@_coconut_tco  #232 (line in Coconut source)
def zonedTimeToUTC(t: ZonedTime) -> UTCTime:  #232 (line in Coconut source)
    """
    zonedTimeToUTC :: ZonedTime -> UTCTime
    """  #235 (line in Coconut source)
    return _coconut_tail_call_of(localTimeToUTC)(t.zonedTimeZone, t.zonedTimeToLocalTime)  #236 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zonedTimeToUTC)  #232 (line in Coconut source)


@_coconut_tco  #239 (line in Coconut source)
def _local_zoned(t: UTCTime) -> ZonedTime:  #239 (line in Coconut source)
    return _coconut_tail_call_of(utcToZonedTime)(_system_zone(_math.floor(utcTimeToPOSIXSeconds(t).seconds())), t)  #240 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_local_zoned)  #239 (line in Coconut source)


@_coconut_tco  #243 (line in Coconut source)
def utcToLocalZonedTime(t: UTCTime) -> IO[ZonedTime]:  #243 (line in Coconut source)
    """
    utcToLocalZonedTime :: UTCTime -> IO ZonedTime
    -- t in the system's time zone
    """  #247 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _local_zoned(t))  #248 (line in Coconut source)


#: getZonedTime :: IO ZonedTime
if not TYPE_CHECKING: _coconut_lazy_annotate_def(utcToLocalZonedTime)  #243 (line in Coconut source)


getZonedTime: IO[ZonedTime] = (fmap)(_local_zoned, getCurrentTime)  #252 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #252 (line in Coconut source)


__all__ = ["TimeOfDay", "midnight", "midday", "makeTimeOfDayValid", "timeToTimeOfDay", "timeOfDayToTime", "dayFractionToTimeOfDay", "timeOfDayToDayFraction", "TimeZone", "utc", "minutesToTimeZone", "hoursToTimeZone", "timeZoneOffsetString", "timeZoneOffsetString_", "getTimeZone", "getCurrentTimeZone", "LocalTime", "utcToLocalTime", "localTimeToUTC", "addLocalTime", "diffLocalTime", "ZonedTime", "utcToZonedTime", "zonedTimeToUTC", "utcToLocalZonedTime", "getZonedTime"]  #255 (line in Coconut source)
