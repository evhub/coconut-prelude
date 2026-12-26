#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xcc185b7e

# Compiled with Coconut version 3.4.0-post_dev75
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
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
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
            # (pickling what the header defines needs the name that other processes can import it by)
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-2])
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
import time as _time  #12 (line in Coconut source)
import math as _math  #13 (line in Coconut source)
from fractions import Fraction as _Fraction  #14 (line in Coconut source)

from prelude.base.types import Maybe  #16 (line in Coconut source)
from prelude.base.types import Just  #16 (line in Coconut source)
from prelude.base.types import nothing  #16 (line in Coconut source)
from prelude.base.io import IO  #17 (line in Coconut source)
from prelude.Data.Fixed import showFixed  #18 (line in Coconut source)
from prelude.Data.Time.Calendar import Day  #19 (line in Coconut source)
from prelude.Data.Time.Calendar import CalendarDiffDays  #19 (line in Coconut source)
from prelude.Data.Time.Calendar import addDays  #19 (line in Coconut source)
from prelude.Data.Time.Calendar import showGregorian  #19 (line in Coconut source)
from prelude.Data.Time.Calendar import toGregorian  #19 (line in Coconut source)
from prelude.Data.Time.Calendar import addGregorianMonthsClip  #19 (line in Coconut source)
from prelude.Data.Time.Calendar import addGregorianMonthsRollOver  #19 (line in Coconut source)
from prelude.Data.Time.Calendar import _whole_months  #19 (line in Coconut source)
from prelude.Data.Time.Clock import DiffTime  #29 (line in Coconut source)
from prelude.Data.Time.Clock import NominalDiffTime  #29 (line in Coconut source)
from prelude.Data.Time.Clock import UTCTime  #29 (line in Coconut source)
from prelude.Data.Time.Clock import UniversalTime  #29 (line in Coconut source)
from prelude.Data.Time.Clock import nominalDay  #29 (line in Coconut source)
from prelude.Data.Time.Clock import _PICO  #29 (line in Coconut source)
from prelude.Data.Time.Clock import _to_pico  #29 (line in Coconut source)
from prelude.Data.Time.Clock import _hms  #29 (line in Coconut source)
from prelude.Data.Time.Clock import _show_hms  #29 (line in Coconut source)
from prelude.Data.Time.Clock import posixSecondsToUTCTime  #29 (line in Coconut source)
from prelude.Data.Time.Clock import utcTimeToPOSIXSeconds  #29 (line in Coconut source)
from prelude.Data.Time.Clock import getCurrentTime  #29 (line in Coconut source)


# Times of day:


class TimeOfDay(_coconut.NamedTuple("TimeOfDay", [("todHour", 'int'), ("todMin", 'int'), ("todSec", 'T.Any')])):  #48 (line in Coconut source)
    """
    data TimeOfDay = TimeOfDay {todHour :: Int, todMin :: Int, todSec :: Pico}
    -- todSec is a number of seconds (an int, Fraction, or float), which can
    --  be 60 or more in a leap second; shown as HH:MM:SS[.sss]
    """  #53 (line in Coconut source)
    __slots__ = ()  #48 (line in Coconut source)
    _coconut_is_data = True  #48 (line in Coconut source)
    __match_args__ = ('todHour', 'todMin', 'todSec')  #48 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #48 (line in Coconut source)
    def __eq__(self, other):  #48 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #48 (line in Coconut source)
    def __hash__(self):  #48 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #48 (line in Coconut source)
    if not TYPE_CHECKING:  #48 (line in Coconut source)
        todHour: int  #48 (line in Coconut source)
        todMin: int  #48 (line in Coconut source)
        todSec: T.Any  #48 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #48 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #48 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #48 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #48 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #48 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (todHour, todMin, todSec,) = _coconut.data_field_getters(3)  #48 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #48 (line in Coconut source)
    __record_syntax__ = True  #54 (line in Coconut source)

    @_coconut_tco  #56 (line in Coconut source)
    def __show__(self) -> str:  #56 (line in Coconut source)
        return _coconut_tail_call_of(_show_hms)(self.todHour, self.todMin, self.todSec)  #56 (line in Coconut source)


    #: midnight :: TimeOfDay

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('todHour', 'todMin', 'todSec'))  #56 (line in Coconut source)

midnight: TimeOfDay = TimeOfDay(0, 0, 0)  #60 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #60 (line in Coconut source)

#: midday :: TimeOfDay
midday: TimeOfDay = TimeOfDay(12, 0, 0)  #63 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #63 (line in Coconut source)


@_coconut_tco  #66 (line in Coconut source)
def makeTimeOfDayValid(hour: int, minute: int, sec: T.Any) -> Maybe:  #66 (line in Coconut source)
    """
    makeTimeOfDayValid :: Int -> Int -> Pico -> Maybe TimeOfDay
    """  #69 (line in Coconut source)
    if 0 <= hour <= 23 and 0 <= minute <= 59 and 0 <= sec < 61:  #72 (line in Coconut source)
        return _coconut_tail_call_of(Just)(TimeOfDay(hour, minute, sec))  #71 (line in Coconut source)
    return nothing  #73 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(makeTimeOfDayValid)  #66 (line in Coconut source)


def timeToTimeOfDay(t: DiffTime) -> TimeOfDay:  #77 (line in Coconut source)
    """
    timeToTimeOfDay :: DiffTime -> TimeOfDay
    -- the time of day, from the time since midnight
    """  #81 (line in Coconut source)
    _coconut_where_h_0, _coconut_where_m_0, _coconut_where_s_0 = _hms(t.picoseconds)  #83 (line in Coconut source)


    return TimeOfDay(_coconut_where_h_0, _coconut_where_m_0, _Fraction(_coconut_where_s_0, _PICO))  #82 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(timeToTimeOfDay)  #77 (line in Coconut source)


@_coconut_tco  #86 (line in Coconut source)
def timeOfDayToTime(tod: TimeOfDay) -> DiffTime:  #86 (line in Coconut source)
    """
    timeOfDayToTime :: TimeOfDay -> DiffTime
    -- the time since midnight
    """  #90 (line in Coconut source)
    return _coconut_tail_call_of(DiffTime)((tod.todHour * 60 + tod.todMin) * 60 * _PICO + _to_pico(tod.todSec))  #91 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(timeOfDayToTime)  #86 (line in Coconut source)


@_coconut_tco  #94 (line in Coconut source)
def dayFractionToTimeOfDay(fraction: T.Any) -> TimeOfDay:  #94 (line in Coconut source)
    """
    dayFractionToTimeOfDay :: Rational -> TimeOfDay
    """  #97 (line in Coconut source)
    return _coconut_tail_call_of(timeToTimeOfDay)(DiffTime(_math.floor(_Fraction(fraction) * 86400 * _PICO)))  #98 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dayFractionToTimeOfDay)  #94 (line in Coconut source)


@_coconut_tco  #101 (line in Coconut source)
def timeOfDayToDayFraction(tod: TimeOfDay) -> _Fraction:  #101 (line in Coconut source)
    """
    timeOfDayToDayFraction :: TimeOfDay -> Rational
    """  #104 (line in Coconut source)
    return _coconut_tail_call_of(_Fraction)(timeOfDayToTime(tod).picoseconds, 86400 * _PICO)  #105 (line in Coconut source)


# Time zones:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(timeOfDayToDayFraction)  #101 (line in Coconut source)


class TimeZone(_coconut.NamedTuple("TimeZone", [("timeZoneMinutes", 'int'), ("timeZoneSummerOnly", 'bool'), ("timeZoneName", 'str')])):  #111 (line in Coconut source)
    """
    data TimeZone = TimeZone {timeZoneMinutes :: Int, timeZoneSummerOnly :: Bool, timeZoneName :: String}
    -- an offset from UTC in minutes; shown as its name, or as +HHMM if it
    --  has none
    """  #120 (line in Coconut source)
    __slots__ = ()  #111 (line in Coconut source)
    _coconut_is_data = True  #111 (line in Coconut source)
    __match_args__ = ('timeZoneMinutes', 'timeZoneSummerOnly', 'timeZoneName')  #111 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #111 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #111 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #111 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #111 (line in Coconut source)
    def __eq__(self, other):  #111 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #111 (line in Coconut source)
    def __hash__(self):  #111 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #111 (line in Coconut source)
    if not TYPE_CHECKING:  #111 (line in Coconut source)
        timeZoneMinutes: int  #111 (line in Coconut source)
        timeZoneSummerOnly: bool  #111 (line in Coconut source)
        timeZoneName: str  #111 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #111 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #111 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #111 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #111 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #111 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (timeZoneMinutes, timeZoneSummerOnly, timeZoneName,) = _coconut.data_field_getters(3)  #111 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #111 (line in Coconut source)
    def __new__(cls,  #111 (line in Coconut source)
        timeZoneMinutes: int,  #112 (line in Coconut source)
        timeZoneSummerOnly: bool=False,  #113 (line in Coconut source)
        timeZoneName: str=""):  #114 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (timeZoneMinutes, timeZoneSummerOnly, timeZoneName))  #111 (line in Coconut source)
    if not TYPE_CHECKING:  #111 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0], 2: __new__.__defaults__[1]}  #111 (line in Coconut source)
        _field_defaults = {"timeZoneSummerOnly": __new__.__defaults__[0], "timeZoneName": __new__.__defaults__[1]}  #111 (line in Coconut source)
    __record_syntax__ = True  #121 (line in Coconut source)

    @_coconut_tco  #123 (line in Coconut source)
    def __show__(self) -> str:  #123 (line in Coconut source)
        if TYPE_CHECKING:  #123 (line in Coconut source)
            return self.timeZoneName or timeZoneOffsetString(self)  #123 (line in Coconut source)
        else:  #123 (line in Coconut source)
            _coconut_tail_operand_0 = self.timeZoneName  #123 (line in Coconut source)
            if _coconut_tail_operand_0:  #123 (line in Coconut source)
                return _coconut_tail_operand_0  #123 (line in Coconut source)
            return _coconut_tail_call_of(timeZoneOffsetString)(self)  #123 (line in Coconut source)



    #: utc :: TimeZone

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('timeZoneMinutes', 'timeZoneSummerOnly', 'timeZoneName'))  #123 (line in Coconut source)

utc: TimeZone = TimeZone(0, False, "UTC")  #127 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #127 (line in Coconut source)


def minutesToTimeZone(minutes: int) -> TimeZone:  #130 (line in Coconut source)
    """
    minutesToTimeZone :: Int -> TimeZone
    """  #133 (line in Coconut source)
    return TimeZone(minutes, False, "")  #134 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(minutesToTimeZone)  #130 (line in Coconut source)


@_coconut_tco  #137 (line in Coconut source)
def hoursToTimeZone(hours: int) -> TimeZone:  #137 (line in Coconut source)
    """
    hoursToTimeZone :: Int -> TimeZone
    """  #140 (line in Coconut source)
    return _coconut_tail_call_of(minutesToTimeZone)(hours * 60)  #141 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hoursToTimeZone)  #137 (line in Coconut source)


def timeZoneOffsetString_(separator: _coconut.typing.Optional[str], tz: TimeZone) -> str:  #144 (line in Coconut source)
    """
    timeZoneOffsetString' :: Maybe Char -> TimeZone -> String
    -- +HHMM, or with a separator such as ":", +HH:MM
    """  #148 (line in Coconut source)
    _coconut_where_sign_0 = "-" if tz.timeZoneMinutes < 0 else "+"  #150 (line in Coconut source)
    _coconut_where_h_1, _coconut_where_m_1 = divmod(abs(tz.timeZoneMinutes), 60)  #151 (line in Coconut source)


    return f"{_coconut_where_sign_0}{_coconut_where_h_1:02d}{separator or ''}{_coconut_where_m_1:02d}"  #149 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(timeZoneOffsetString_)  #144 (line in Coconut source)


@_coconut_tco  #154 (line in Coconut source)
def timeZoneOffsetString(tz: TimeZone) -> str:  #154 (line in Coconut source)
    """
    timeZoneOffsetString :: TimeZone -> String
    -- +HHMM
    """  #158 (line in Coconut source)
    return _coconut_tail_call_of(timeZoneOffsetString_)(None, tz)  #159 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(timeZoneOffsetString)  #154 (line in Coconut source)


def _system_zone(posix_seconds: int) -> TimeZone:  #162 (line in Coconut source)
    _coconut_where_local_0 = _time.localtime(posix_seconds)  #164 (line in Coconut source)


    return TimeZone(_coconut_where_local_0.tm_gmtoff // 60, bool(_coconut_where_local_0.tm_isdst > 0), _coconut_where_local_0.tm_zone)  #163 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_system_zone)  #162 (line in Coconut source)


@_coconut_tco  #167 (line in Coconut source)
def getTimeZone(t: UTCTime) -> IO[TimeZone]:  #167 (line in Coconut source)
    """
    getTimeZone :: UTCTime -> IO TimeZone
    -- the system's time zone at time t (with daylight saving time)
    """  #171 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _system_zone(_math.floor(utcTimeToPOSIXSeconds(t).seconds())))  #172 (line in Coconut source)


#: getCurrentTimeZone :: IO TimeZone
if not TYPE_CHECKING: _coconut_lazy_annotate_def(getTimeZone)  #167 (line in Coconut source)


getCurrentTimeZone: IO[TimeZone] = IO(lambda: _system_zone(int(_time.time())))  #176 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #176 (line in Coconut source)


# Local times:


class LocalTime(_coconut.NamedTuple("LocalTime", [("localDay", 'Day'), ("localTimeOfDay", 'TimeOfDay')])):  #182 (line in Coconut source)
    """
    data LocalTime = LocalTime {localDay :: Day, localTimeOfDay :: TimeOfDay}
    -- a calendar day and a time of day, in no particular zone
    """  #186 (line in Coconut source)
    __slots__ = ()  #182 (line in Coconut source)
    _coconut_is_data = True  #182 (line in Coconut source)
    __match_args__ = ('localDay', 'localTimeOfDay')  #182 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #182 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #182 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #182 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #182 (line in Coconut source)
    def __eq__(self, other):  #182 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #182 (line in Coconut source)
    def __hash__(self):  #182 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #182 (line in Coconut source)
    if not TYPE_CHECKING:  #182 (line in Coconut source)
        localDay: Day  #182 (line in Coconut source)
        localTimeOfDay: TimeOfDay  #182 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #182 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #182 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #182 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #182 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #182 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (localDay, localTimeOfDay,) = _coconut.data_field_getters(2)  #182 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #182 (line in Coconut source)
    __record_syntax__ = True  #187 (line in Coconut source)

    def __show__(self) -> str:  #189 (line in Coconut source)
        return (showGregorian(self.localDay) + " " + self.localTimeOfDay.__show__())  #190 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('localDay', 'localTimeOfDay'))  #189 (line in Coconut source)

def _shift(minutes: int, day: Day, t: DiffTime) -> (_coconut.typing.Tuple[Day, DiffTime]):  #194 (line in Coconut source)
    """Moves a day and time since midnight by minutes (a leap second stays in its day)."""  #195 (line in Coconut source)
    _coconut_where_days_0, _coconut_where_pico_0 = (  #197 (line in Coconut source)
        divmod(t.picoseconds + minutes * 60 * _PICO, 86400 * _PICO)  #198 (line in Coconut source)
        if t.picoseconds < 86400 * _PICO  #199 (line in Coconut source)
        else (0, t.picoseconds + minutes * 60 * _PICO))  #200 (line in Coconut source)


    return (addDays(_coconut_where_days_0, day), DiffTime(_coconut_where_pico_0))  #196 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_shift)  #194 (line in Coconut source)


def utcToLocalTime(tz: TimeZone, t: UTCTime) -> LocalTime:  #204 (line in Coconut source)
    """
    utcToLocalTime :: TimeZone -> UTCTime -> LocalTime
    """  #207 (line in Coconut source)
    _coconut_where_day_0, _coconut_where_tod_0 = _shift(tz.timeZoneMinutes, t.utctDay, t.utctDayTime)  #209 (line in Coconut source)


    return LocalTime(_coconut_where_day_0, timeToTimeOfDay(_coconut_where_tod_0))  #208 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(utcToLocalTime)  #204 (line in Coconut source)


@_coconut_tco  #212 (line in Coconut source)
def localTimeToUTC(tz: TimeZone, t: LocalTime) -> UTCTime:  #212 (line in Coconut source)
    """
    localTimeToUTC :: TimeZone -> LocalTime -> UTCTime
    """  #215 (line in Coconut source)
    return _coconut_tail_call_of(UTCTime)(*_shift(-tz.timeZoneMinutes, t.localDay, timeOfDayToTime(t.localTimeOfDay)))  #216 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(localTimeToUTC)  #212 (line in Coconut source)


@_coconut_tco  #219 (line in Coconut source)
def addLocalTime(x: T.Any, t: LocalTime) -> LocalTime:  #219 (line in Coconut source)
    """
    addLocalTime :: NominalDiffTime -> LocalTime -> LocalTime
    """  #222 (line in Coconut source)
    return _coconut_tail_call_of(utcToLocalTime)(  #223 (line in Coconut source)
        utc, posixSecondsToUTCTime(utcTimeToPOSIXSeconds(localTimeToUTC(utc, t)) + x))  #224 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(addLocalTime)  #219 (line in Coconut source)


def diffLocalTime(a: LocalTime, b: LocalTime) -> NominalDiffTime:  #228 (line in Coconut source)
    """
    diffLocalTime :: LocalTime -> LocalTime -> NominalDiffTime
    -- a - b
    """  #232 (line in Coconut source)
    return utcTimeToPOSIXSeconds(localTimeToUTC(utc, a)) - utcTimeToPOSIXSeconds(  #233 (line in Coconut source)
        localTimeToUTC(utc, b))  #234 (line in Coconut source)


# Zoned times:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(diffLocalTime)  #228 (line in Coconut source)


class ZonedTime(_coconut.NamedTuple("ZonedTime", [("zonedTimeToLocalTime", 'LocalTime'), ("zonedTimeZone", 'TimeZone')])):  #241 (line in Coconut source)
    """
    data ZonedTime = ZonedTime {zonedTimeToLocalTime :: LocalTime, zonedTimeZone :: TimeZone}
    -- a local time and the zone it's in
    """  #245 (line in Coconut source)
    __slots__ = ()  #241 (line in Coconut source)
    _coconut_is_data = True  #241 (line in Coconut source)
    __match_args__ = ('zonedTimeToLocalTime', 'zonedTimeZone')  #241 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #241 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #241 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #241 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #241 (line in Coconut source)
    def __eq__(self, other):  #241 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #241 (line in Coconut source)
    def __hash__(self):  #241 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #241 (line in Coconut source)
    if not TYPE_CHECKING:  #241 (line in Coconut source)
        zonedTimeToLocalTime: LocalTime  #241 (line in Coconut source)
        zonedTimeZone: TimeZone  #241 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #241 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #241 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #241 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #241 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #241 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (zonedTimeToLocalTime, zonedTimeZone,) = _coconut.data_field_getters(2)  #241 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #241 (line in Coconut source)
    __record_syntax__ = True  #246 (line in Coconut source)

    def __show__(self) -> str:  #248 (line in Coconut source)
        return (self.zonedTimeToLocalTime.__show__() + " " + self.zonedTimeZone.__show__())  #249 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('zonedTimeToLocalTime', 'zonedTimeZone'))  #248 (line in Coconut source)

def utcToZonedTime(tz: TimeZone, t: UTCTime) -> ZonedTime:  #253 (line in Coconut source)
    """
    utcToZonedTime :: TimeZone -> UTCTime -> ZonedTime
    """  #256 (line in Coconut source)
    return ZonedTime(utcToLocalTime(tz, t), tz)  #257 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(utcToZonedTime)  #253 (line in Coconut source)


@_coconut_tco  #260 (line in Coconut source)
def zonedTimeToUTC(t: ZonedTime) -> UTCTime:  #260 (line in Coconut source)
    """
    zonedTimeToUTC :: ZonedTime -> UTCTime
    """  #263 (line in Coconut source)
    return _coconut_tail_call_of(localTimeToUTC)(t.zonedTimeZone, t.zonedTimeToLocalTime)  #264 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zonedTimeToUTC)  #260 (line in Coconut source)


@_coconut_tco  #267 (line in Coconut source)
def _local_zoned(t: UTCTime) -> ZonedTime:  #267 (line in Coconut source)
    return _coconut_tail_call_of(utcToZonedTime)(_system_zone(_math.floor(utcTimeToPOSIXSeconds(t).seconds())), t)  #268 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_local_zoned)  #267 (line in Coconut source)


@_coconut_tco  #271 (line in Coconut source)
def utcToLocalZonedTime(t: UTCTime) -> IO[ZonedTime]:  #271 (line in Coconut source)
    """
    utcToLocalZonedTime :: UTCTime -> IO ZonedTime
    -- t in the system's time zone
    """  #275 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _local_zoned(t))  #276 (line in Coconut source)


#: getZonedTime :: IO ZonedTime
if not TYPE_CHECKING: _coconut_lazy_annotate_def(utcToLocalZonedTime)  #271 (line in Coconut source)


getZonedTime: IO[ZonedTime] = (fmap)(_local_zoned, getCurrentTime)  #280 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #280 (line in Coconut source)


# Parts of days:

pastMidnight = timeToTimeOfDay  #285 (line in Coconut source)
sinceMidnight = timeOfDayToTime  #286 (line in Coconut source)


def timeToDaysAndTimeOfDay(t: NominalDiffTime) -> (_coconut.typing.Tuple[int, TimeOfDay]):  #289 (line in Coconut source)
    """
    timeToDaysAndTimeOfDay :: NominalDiffTime -> (Integer, TimeOfDay)
    """  #292 (line in Coconut source)
    _coconut_where_days_1, _coconut_where_pico_1 = divmod(t.picoseconds, 86400 * _PICO)  #294 (line in Coconut source)


    return (_coconut_where_days_1, timeToTimeOfDay(DiffTime(_coconut_where_pico_1)))  #293 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(timeToDaysAndTimeOfDay)  #289 (line in Coconut source)


@_coconut_tco  #297 (line in Coconut source)
def daysAndTimeOfDayToTime(days: int, tod: TimeOfDay) -> NominalDiffTime:  #297 (line in Coconut source)
    """
    daysAndTimeOfDayToTime :: Integer -> TimeOfDay -> NominalDiffTime
    """  #300 (line in Coconut source)
    return _coconut_tail_call_of(NominalDiffTime)(days * 86400 * _PICO + timeOfDayToTime(tod).picoseconds)  #301 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(daysAndTimeOfDayToTime)  #297 (line in Coconut source)


def utcToLocalTimeOfDay(tz: TimeZone, tod: TimeOfDay) -> (_coconut.typing.Tuple[int, TimeOfDay]):  #304 (line in Coconut source)
    """
    utcToLocalTimeOfDay :: TimeZone -> TimeOfDay -> (Integer, TimeOfDay)
    -- the time of day in tz, and the number of days that it's off by
    """  #308 (line in Coconut source)
    _coconut_where_days_2, _coconut_where_minutes_0 = divmod(  #310 (line in Coconut source)
        tod.todHour * 60 + tod.todMin + tz.timeZoneMinutes, 24 * 60)  #311 (line in Coconut source)
    _coconut_where_hour_0, _coconut_where_minute_0 = divmod(_coconut_where_minutes_0, 60)  #313 (line in Coconut source)


    return (_coconut_where_days_2, TimeOfDay(_coconut_where_hour_0, _coconut_where_minute_0, tod.todSec))  #309 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(utcToLocalTimeOfDay)  #304 (line in Coconut source)


@_coconut_tco  #316 (line in Coconut source)
def localToUTCTimeOfDay(tz: TimeZone, tod: TimeOfDay) -> (_coconut.typing.Tuple[int, TimeOfDay]):  #316 (line in Coconut source)
    """
    localToUTCTimeOfDay :: TimeZone -> TimeOfDay -> (Integer, TimeOfDay)
    """  #319 (line in Coconut source)
    return _coconut_tail_call_of(utcToLocalTimeOfDay)(minutesToTimeZone(-tz.timeZoneMinutes), tod)  #320 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(localToUTCTimeOfDay)  #316 (line in Coconut source)


def diffTimeOfDay(a: TimeOfDay, b: TimeOfDay) -> NominalDiffTime:  #323 (line in Coconut source)
    """
    diffTimeOfDay :: TimeOfDay -> TimeOfDay -> NominalDiffTime
    -- a - b
    """  #327 (line in Coconut source)
    return daysAndTimeOfDayToTime(0, a) - daysAndTimeOfDayToTime(0, b)  #328 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(diffTimeOfDay)  #323 (line in Coconut source)


def ut1ToLocalTime(meridian: T.Any, t: UniversalTime) -> LocalTime:  #331 (line in Coconut source)
    """
    ut1ToLocalTime :: Rational -> UniversalTime -> LocalTime
    -- the mean solar time on a meridian, in degrees east
    """  #335 (line in Coconut source)
    _coconut_where_local_1 = _Fraction(t.getModJulianDate) + _Fraction(meridian) / 360  #337 (line in Coconut source)


    return LocalTime(Day(_math.floor(_coconut_where_local_1)), dayFractionToTimeOfDay(_coconut_where_local_1 % 1))  #336 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(ut1ToLocalTime)  #331 (line in Coconut source)


@_coconut_tco  #340 (line in Coconut source)
def localTimeToUT1(meridian: T.Any, t: LocalTime) -> UniversalTime:  #340 (line in Coconut source)
    """
    localTimeToUT1 :: Rational -> LocalTime -> UniversalTime
    """  #343 (line in Coconut source)
    return _coconut_tail_call_of(UniversalTime)(  #344 (line in Coconut source)
        t.localDay.toModifiedJulianDay  #345 (line in Coconut source)
        + timeOfDayToDayFraction(t.localTimeOfDay)  #346 (line in Coconut source)
        - _Fraction(meridian) / 360)  #347 (line in Coconut source)


# Lengths of time in months and seconds:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(localTimeToUT1)  #340 (line in Coconut source)


class CalendarDiffTime(_coconut.NamedTuple("CalendarDiffTime", [("ctMonths", 'int'), ("ctTime", 'NominalDiffTime')])):  #354 (line in Coconut source)
    """
    data CalendarDiffTime = CalendarDiffTime {ctMonths :: Integer, ctTime :: NominalDiffTime}
    -- a number of months and a length of time; a Monoid under addition,
    --  shown as P1MT2.5S
    """  #359 (line in Coconut source)

    __slots__ = ()  #354 (line in Coconut source)
    _coconut_is_data = True  #354 (line in Coconut source)
    __match_args__ = ('ctMonths', 'ctTime')  #354 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #354 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #354 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #354 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #354 (line in Coconut source)
    def __eq__(self, other):  #354 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #354 (line in Coconut source)
    def __hash__(self):  #354 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #354 (line in Coconut source)
    if not TYPE_CHECKING:  #354 (line in Coconut source)
        ctMonths: int  #354 (line in Coconut source)
        ctTime: NominalDiffTime  #354 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #354 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #354 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #354 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #354 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #354 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (ctMonths, ctTime,) = _coconut.data_field_getters(2)  #354 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #354 (line in Coconut source)

    def __mappend__(self, other: CalendarDiffTime) -> CalendarDiffTime:  #361 (line in Coconut source)
        return CalendarDiffTime(self.ctMonths + other.ctMonths, self.ctTime + other.ctTime)  #362 (line in Coconut source)


    @staticmethod  #364 (line in Coconut source)
    def __mempty__() -> CalendarDiffTime:  #365 (line in Coconut source)
        return CalendarDiffTime(0, NominalDiffTime(0))  #365 (line in Coconut source)


    def __show__(self) -> str:  #367 (line in Coconut source)
        return (f"P{self.ctMonths}MT{showFixed(True, self.ctTime.seconds())}S")  #368 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('ctMonths', 'ctTime'))  #367 (line in Coconut source)

def calendarTimeDays(d: CalendarDiffDays) -> CalendarDiffTime:  #372 (line in Coconut source)
    """
    calendarTimeDays :: CalendarDiffDays -> CalendarDiffTime
    """  #375 (line in Coconut source)
    return CalendarDiffTime(d.cdMonths, nominalDay * d.cdDays)  #376 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(calendarTimeDays)  #372 (line in Coconut source)


def calendarTimeTime(t: NominalDiffTime) -> CalendarDiffTime:  #379 (line in Coconut source)
    """
    calendarTimeTime :: NominalDiffTime -> CalendarDiffTime
    """  #382 (line in Coconut source)
    return CalendarDiffTime(0, t)  #383 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(calendarTimeTime)  #379 (line in Coconut source)


def scaleCalendarDiffTime(k: int, d: CalendarDiffTime) -> CalendarDiffTime:  #386 (line in Coconut source)
    """
    scaleCalendarDiffTime :: Integer -> CalendarDiffTime -> CalendarDiffTime
    """  #389 (line in Coconut source)
    return CalendarDiffTime(k * d.ctMonths, d.ctTime * k)  #390 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scaleCalendarDiffTime)  #386 (line in Coconut source)


def _add_local_months(add_months: _coconut.typing.Callable[[int, Day], Day], n: int, t: LocalTime) -> LocalTime:  #393 (line in Coconut source)
    return LocalTime(add_months(n, t.localDay), t.localTimeOfDay)  #394 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_add_local_months)  #393 (line in Coconut source)


def _diff_local(  #397 (line in Coconut source)
    add_months: _coconut.typing.Callable[[int, Day], Day],  #398 (line in Coconut source)
    later: LocalTime,  #399 (line in Coconut source)
    earlier: LocalTime  #400 (line in Coconut source)
    ) -> CalendarDiffTime:  #401 (line in Coconut source)
    _coconut_where_add_0 = _coconut_partial(_add_local_months, add_months)  #403 (line in Coconut source)
    (_coconut_where_y1_0, _coconut_where_m1_0), (_coconut_where_y2_0, _coconut_where_m2_0) = (  #404 (line in Coconut source)
        toGregorian(earlier.localDay)[:2], toGregorian(later.localDay)[:2])  #405 (line in Coconut source)
    _coconut_where_months_0 = _whole_months(_coconut_where_add_0, (_coconut_where_y2_0 - _coconut_where_y1_0) * 12 + _coconut_where_m2_0 - _coconut_where_m1_0, later, earlier)  #407 (line in Coconut source)


    return CalendarDiffTime(_coconut_where_months_0, diffLocalTime(later, _coconut_where_add_0(_coconut_where_months_0, earlier)))  #402 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_diff_local)  #397 (line in Coconut source)


@_coconut_tco  #410 (line in Coconut source)
def addLocalDurationClip(d: CalendarDiffTime, t: LocalTime) -> LocalTime:  #410 (line in Coconut source)
    """
    addLocalDurationClip :: CalendarDiffTime -> LocalTime -> LocalTime
    -- adds the months (as addGregorianMonthsClip does), and then the time
    """  #414 (line in Coconut source)
    return _coconut_tail_call_of(addLocalTime)(d.ctTime, _add_local_months(addGregorianMonthsClip, d.ctMonths, t))  #415 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(addLocalDurationClip)  #410 (line in Coconut source)


@_coconut_tco  #418 (line in Coconut source)
def addLocalDurationRollOver(d: CalendarDiffTime, t: LocalTime) -> LocalTime:  #418 (line in Coconut source)
    """
    addLocalDurationRollOver :: CalendarDiffTime -> LocalTime -> LocalTime
    """  #421 (line in Coconut source)
    return _coconut_tail_call_of(addLocalTime)(d.ctTime, _add_local_months(addGregorianMonthsRollOver, d.ctMonths, t))  #422 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(addLocalDurationRollOver)  #418 (line in Coconut source)


@_coconut_tco  #425 (line in Coconut source)
def diffLocalDurationClip(a: LocalTime, b: LocalTime) -> CalendarDiffTime:  #425 (line in Coconut source)
    """
    diffLocalDurationClip :: LocalTime -> LocalTime -> CalendarDiffTime
    -- a - b, with as many whole months as possible, so that
    --  addLocalDurationClip(diffLocalDurationClip(a, b), b) == a
    """  #430 (line in Coconut source)
    return _coconut_tail_call_of(_diff_local)(addGregorianMonthsClip, a, b)  #431 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(diffLocalDurationClip)  #425 (line in Coconut source)


@_coconut_tco  #434 (line in Coconut source)
def diffLocalDurationRollOver(a: LocalTime, b: LocalTime) -> CalendarDiffTime:  #434 (line in Coconut source)
    """
    diffLocalDurationRollOver :: LocalTime -> LocalTime -> CalendarDiffTime
    """  #437 (line in Coconut source)
    return _coconut_tail_call_of(_diff_local)(addGregorianMonthsRollOver, a, b)  #438 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(diffLocalDurationRollOver)  #434 (line in Coconut source)


@_coconut_tco  #441 (line in Coconut source)
def addUTCDurationClip(d: CalendarDiffTime, t: UTCTime) -> UTCTime:  #441 (line in Coconut source)
    """
    addUTCDurationClip :: CalendarDiffTime -> UTCTime -> UTCTime
    """  #444 (line in Coconut source)
    return _coconut_tail_call_of(localTimeToUTC)(utc, addLocalDurationClip(d, utcToLocalTime(utc, t)))  #445 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(addUTCDurationClip)  #441 (line in Coconut source)


@_coconut_tco  #448 (line in Coconut source)
def addUTCDurationRollOver(d: CalendarDiffTime, t: UTCTime) -> UTCTime:  #448 (line in Coconut source)
    """
    addUTCDurationRollOver :: CalendarDiffTime -> UTCTime -> UTCTime
    """  #451 (line in Coconut source)
    return _coconut_tail_call_of(localTimeToUTC)(utc, addLocalDurationRollOver(d, utcToLocalTime(utc, t)))  #452 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(addUTCDurationRollOver)  #448 (line in Coconut source)


@_coconut_tco  #455 (line in Coconut source)
def diffUTCDurationClip(a: UTCTime, b: UTCTime) -> CalendarDiffTime:  #455 (line in Coconut source)
    """
    diffUTCDurationClip :: UTCTime -> UTCTime -> CalendarDiffTime
    """  #458 (line in Coconut source)
    return _coconut_tail_call_of(diffLocalDurationClip)(utcToLocalTime(utc, a), utcToLocalTime(utc, b))  #459 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(diffUTCDurationClip)  #455 (line in Coconut source)


@_coconut_tco  #462 (line in Coconut source)
def diffUTCDurationRollOver(a: UTCTime, b: UTCTime) -> CalendarDiffTime:  #462 (line in Coconut source)
    """
    diffUTCDurationRollOver :: UTCTime -> UTCTime -> CalendarDiffTime
    """  #465 (line in Coconut source)
    return _coconut_tail_call_of(diffLocalDurationRollOver)(utcToLocalTime(utc, a), utcToLocalTime(utc, b))  #466 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(diffUTCDurationRollOver)  #462 (line in Coconut source)


__all__ = [  #469 (line in Coconut source)
    "TimeOfDay",  #470 (line in Coconut source)
    "midnight",  #471 (line in Coconut source)
    "midday",  #472 (line in Coconut source)
    "makeTimeOfDayValid",  #473 (line in Coconut source)
    "timeToTimeOfDay",  #474 (line in Coconut source)
    "timeOfDayToTime",  #475 (line in Coconut source)
    "dayFractionToTimeOfDay",  #476 (line in Coconut source)
    "timeOfDayToDayFraction",  #477 (line in Coconut source)
    "TimeZone",  #478 (line in Coconut source)
    "utc",  #479 (line in Coconut source)
    "minutesToTimeZone",  #480 (line in Coconut source)
    "hoursToTimeZone",  #481 (line in Coconut source)
    "timeZoneOffsetString",  #482 (line in Coconut source)
    "timeZoneOffsetString_",  #483 (line in Coconut source)
    "getTimeZone",  #484 (line in Coconut source)
    "getCurrentTimeZone",  #485 (line in Coconut source)
    "LocalTime",  #486 (line in Coconut source)
    "utcToLocalTime",  #487 (line in Coconut source)
    "localTimeToUTC",  #488 (line in Coconut source)
    "addLocalTime",  #489 (line in Coconut source)
    "diffLocalTime",  #490 (line in Coconut source)
    "ZonedTime",  #491 (line in Coconut source)
    "utcToZonedTime",  #492 (line in Coconut source)
    "zonedTimeToUTC",  #493 (line in Coconut source)
    "utcToLocalZonedTime",  #494 (line in Coconut source)
    "getZonedTime",  #495 (line in Coconut source)
    "pastMidnight",  #496 (line in Coconut source)
    "sinceMidnight",  #497 (line in Coconut source)
    "timeToDaysAndTimeOfDay",  #498 (line in Coconut source)
    "daysAndTimeOfDayToTime",  #499 (line in Coconut source)
    "utcToLocalTimeOfDay",  #500 (line in Coconut source)
    "localToUTCTimeOfDay",  #501 (line in Coconut source)
    "diffTimeOfDay",  #502 (line in Coconut source)
    "ut1ToLocalTime",  #503 (line in Coconut source)
    "localTimeToUT1",  #504 (line in Coconut source)
    "CalendarDiffTime",  #505 (line in Coconut source)
    "calendarTimeDays",  #506 (line in Coconut source)
    "calendarTimeTime",  #507 (line in Coconut source)
    "scaleCalendarDiffTime",  #508 (line in Coconut source)
    "addUTCDurationClip",  #509 (line in Coconut source)
    "addUTCDurationRollOver",  #510 (line in Coconut source)
    "diffUTCDurationClip",  #511 (line in Coconut source)
    "diffUTCDurationRollOver",  #512 (line in Coconut source)
    "addLocalDurationClip",  #513 (line in Coconut source)
    "addLocalDurationRollOver",  #514 (line in Coconut source)
    "diffLocalDurationClip",  #515 (line in Coconut source)
    "diffLocalDurationRollOver"]  #516 (line in Coconut source)
