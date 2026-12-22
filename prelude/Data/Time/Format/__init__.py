#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x6aabf878

# Compiled with Coconut version 3.4.0-post_dev11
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
_coconut_header_info = ('3.4.0-post_dev11', '39', True)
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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



if TYPE_CHECKING:  #27 (line in Coconut source)
    import typing as T  #27 (line in Coconut source)
else:  #27 (line in Coconut source)
    try:  #27 (line in Coconut source)
        T = _coconut.typing  #27 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #27 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #27 (line in Coconut source)
import re as _re  #28 (line in Coconut source)
from fractions import Fraction as _Fraction  #29 (line in Coconut source)

from prelude.base.types import Maybe  #31 (line in Coconut source)
from prelude.base.types import Just  #31 (line in Coconut source)
from prelude.base.types import nothing  #31 (line in Coconut source)
from prelude.base.types import maybe  #31 (line in Coconut source)
from prelude.base.classes import pure  #32 (line in Coconut source)
from prelude.base.classes import bind  #32 (line in Coconut source)
from prelude.base.classes import fail  #32 (line in Coconut source)
from prelude.base.foldable import traverse  #33 (line in Coconut source)
from prelude.util import unalias  #34 (line in Coconut source)
from prelude.Data.Time.Calendar import Day  #35 (line in Coconut source)
from prelude.Data.Time.Calendar import toGregorian  #35 (line in Coconut source)
from prelude.Data.Time.Calendar import toOrdinalDate  #35 (line in Coconut source)
from prelude.Data.Time.Calendar import CalendarDiffDays  #35 (line in Coconut source)
from prelude.Data.Time.Calendar import fromGregorian  #35 (line in Coconut source)
from prelude.Data.Time.Calendar import fromGregorianValid  #35 (line in Coconut source)
from prelude.Data.Time.Calendar import fromOrdinalDateValid  #35 (line in Coconut source)
from prelude.Data.Time.Calendar import fromWeekDate  #35 (line in Coconut source)
from prelude.Data.Time.Calendar import toWeekDate  #35 (line in Coconut source)
from prelude.Data.Time.Calendar import sundayStartWeek  #35 (line in Coconut source)
from prelude.Data.Time.Calendar import mondayStartWeek  #35 (line in Coconut source)
from prelude.Data.Time.Clock import UTCTime  #48 (line in Coconut source)
from prelude.Data.Time.Clock import _PICO  #48 (line in Coconut source)
from prelude.Data.Time.Clock import _to_pico  #48 (line in Coconut source)
from prelude.Data.Time.Clock import posixSecondsToUTCTime  #48 (line in Coconut source)
from prelude.Data.Time.Clock import utcTimeToPOSIXSeconds  #48 (line in Coconut source)
from prelude.Data.Time.Clock import NominalDiffTime  #48 (line in Coconut source)
from prelude.Data.Time.Clock import DiffTime  #48 (line in Coconut source)
from prelude.Data.Time.LocalTime import TimeOfDay  #57 (line in Coconut source)
from prelude.Data.Time.LocalTime import LocalTime  #57 (line in Coconut source)
from prelude.Data.Time.LocalTime import TimeZone  #57 (line in Coconut source)
from prelude.Data.Time.LocalTime import ZonedTime  #57 (line in Coconut source)
from prelude.Data.Time.LocalTime import CalendarDiffTime  #57 (line in Coconut source)
from prelude.Data.Time.LocalTime import utc  #57 (line in Coconut source)
from prelude.Data.Time.LocalTime import localTimeToUTC  #57 (line in Coconut source)
from prelude.Data.Time.LocalTime import utcToZonedTime  #57 (line in Coconut source)
from prelude.Data.Time.LocalTime import timeZoneOffsetString_  #57 (line in Coconut source)
from prelude.Data.Time.LocalTime import minutesToTimeZone  #57 (line in Coconut source)
from prelude.Data.Time.Calendar.Month import Month  #69 (line in Coconut source)
from prelude.Data.Time.Calendar.Month import toYearMonth  #69 (line in Coconut source)
from prelude.base.num import quotRem  #70 (line in Coconut source)
from prelude.base.num import quot  #70 (line in Coconut source)
from prelude.Text.ParserCombinators.ReadP import ReadP  #71 (line in Coconut source)
from prelude.Text.ParserCombinators.ReadP import readS_to_P  #71 (line in Coconut source)


class TimeLocale(_coconut.typing.NamedTuple("TimeLocale", [("wDays", 'T.List[(_coconut.typing.Tuple[str, str])]'), ("months", 'T.List[(_coconut.typing.Tuple[str, str])]'), ("amPm", '(_coconut.typing.Tuple[str, str])'), ("dateTimeFmt", 'str'), ("dateFmt", 'str'), ("timeFmt", 'str'), ("time12Fmt", 'str'), ("knownTimeZones", 'T.List[TimeZone]')])):  #74 (line in Coconut source)
    """
    data TimeLocale = TimeLocale {wDays :: [(String, String)], months :: [(String, String)], amPm :: (String, String),
                                  dateTimeFmt, dateFmt, timeFmt, time12Fmt :: String, knownTimeZones :: [TimeZone]}
    -- the names (full and abbreviated) of the days from Sunday and of the
    --  months, and the formats that %c, %x, %X, and %r stand for
    """  #89 (line in Coconut source)
    __slots__ = ()  #74 (line in Coconut source)
    _coconut_is_data = True  #74 (line in Coconut source)
    __match_args__ = ('wDays', 'months', 'amPm', 'dateTimeFmt', 'dateFmt', 'timeFmt', 'time12Fmt', 'knownTimeZones')  #74 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #74 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #74 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #74 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #74 (line in Coconut source)
    def __eq__(self, other):  #74 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #74 (line in Coconut source)
    def __hash__(self):  #74 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #74 (line in Coconut source)
    if not TYPE_CHECKING:  #74 (line in Coconut source)
        wDays: T.List[(_coconut.typing.Tuple[str, str])]  #74 (line in Coconut source)
        months: T.List[(_coconut.typing.Tuple[str, str])]  #74 (line in Coconut source)
        amPm: (_coconut.typing.Tuple[str, str])  #74 (line in Coconut source)
        dateTimeFmt: str  #74 (line in Coconut source)
        dateFmt: str  #74 (line in Coconut source)
        timeFmt: str  #74 (line in Coconut source)
        time12Fmt: str  #74 (line in Coconut source)
        knownTimeZones: T.List[TimeZone]  #74 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #74 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #74 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #74 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #74 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #74 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (wDays, months, amPm, dateTimeFmt, dateFmt, timeFmt, time12Fmt, knownTimeZones,) = _coconut.data_field_getters(8)  #74 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #74 (line in Coconut source)
    __record_syntax__ = True  #90 (line in Coconut source)


#: defaultTimeLocale :: TimeLocale
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('wDays', 'months', 'amPm', 'dateTimeFmt', 'dateFmt', 'timeFmt', 'time12Fmt', 'knownTimeZones'))  #90 (line in Coconut source)

defaultTimeLocale: TimeLocale = TimeLocale([(d, d[:3]) for d in ("Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday")], [(m, m[:3]) for m in ("January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December")], ("AM", "PM"), "%a %b %e %H:%M:%S %Z %Y", "%m/%d/%y", "%H:%M:%S", "%I:%M:%S %p", [TimeZone(-5 * 60, False, "EST"), TimeZone(-4 * 60, True, "EDT"), TimeZone(-6 * 60, False, "CST"), TimeZone(-5 * 60, True, "CDT"), TimeZone(-7 * 60, False, "MST"), TimeZone(-6 * 60, True, "MDT"), TimeZone(-8 * 60, False, "PST"), TimeZone(-7 * 60, True, "PDT"), TimeZone(0, False, "UT"), TimeZone(0, False, "GMT")])  #94 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #94 (line in Coconut source)


# Formatting:


class _Parts(_coconut.typing.NamedTuple("_Parts", [("day_", '_coconut.typing.Optional[Day]'), ("tod_", '_coconut.typing.Optional[TimeOfDay]'), ("zone_", '_coconut.typing.Optional[TimeZone]'), ("posix_", '_coconut.typing.Optional[NominalDiffTime]')])):  #130 (line in Coconut source)
    """The parts of a time that the specifiers can show (a specifier for a part that's missing raises TypeError)."""  #131 (line in Coconut source)
    __slots__ = ()  #130 (line in Coconut source)
    _coconut_is_data = True  #130 (line in Coconut source)
    __match_args__ = ('day_', 'tod_', 'zone_', 'posix_')  #130 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #130 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #130 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #130 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #130 (line in Coconut source)
    def __eq__(self, other):  #130 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #130 (line in Coconut source)
    def __hash__(self):  #130 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #130 (line in Coconut source)
    if not TYPE_CHECKING:  #130 (line in Coconut source)
        day_: _coconut.typing.Optional[Day]  #130 (line in Coconut source)
        tod_: _coconut.typing.Optional[TimeOfDay]  #130 (line in Coconut source)
        zone_: _coconut.typing.Optional[TimeZone]  #130 (line in Coconut source)
        posix_: _coconut.typing.Optional[NominalDiffTime]  #130 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #130 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #130 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #130 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #130 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #130 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (day_, tod_, zone_, posix_,) = _coconut.data_field_getters(4)  #130 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #130 (line in Coconut source)

    @property  #132 (line in Coconut source)
    @_coconut_tco  #133 (line in Coconut source)
    def day(self) -> Day:  #133 (line in Coconut source)
        if self.day_ is not None:  #133 (line in Coconut source)
            return self.day_  #133 (line in Coconut source)
        return _coconut_tail_call_of(_missing)("day")  #133 (line in Coconut source)


    @property  #135 (line in Coconut source)
    @_coconut_tco  #136 (line in Coconut source)
    def tod(self) -> TimeOfDay:  #136 (line in Coconut source)
        if self.tod_ is not None:  #136 (line in Coconut source)
            return self.tod_  #136 (line in Coconut source)
        return _coconut_tail_call_of(_missing)("time of day")  #136 (line in Coconut source)


    @property  #138 (line in Coconut source)
    @_coconut_tco  #139 (line in Coconut source)
    def zone(self) -> TimeZone:  #139 (line in Coconut source)
        if self.zone_ is not None:  #139 (line in Coconut source)
            return self.zone_  #139 (line in Coconut source)
        return _coconut_tail_call_of(_missing)("time zone")  #139 (line in Coconut source)


    @property  #141 (line in Coconut source)
    @_coconut_tco  #142 (line in Coconut source)
    def posix(self) -> NominalDiffTime:  #142 (line in Coconut source)
        if self.posix_ is not None:  #142 (line in Coconut source)
            return self.posix_  #142 (line in Coconut source)
        return _coconut_tail_call_of(_missing)("POSIX time")  #142 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('day_', 'tod_', 'zone_', 'posix_'))  #142 (line in Coconut source)

def _missing(part: str) -> T.NoReturn:  #145 (line in Coconut source)
    raise TypeError("formatTime: the format needs a {_coconut_format_0}, which the value doesn't have".format(_coconut_format_0=(part)))  #146 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_missing)  #145 (line in Coconut source)


if TYPE_CHECKING:  #149 (line in Coconut source)
    @_coconut_tco  #149 (line in Coconut source)
    def _parts(t: T.Any) -> T.Any:  #149 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #149 (line in Coconut source)
else:  #149 (line in Coconut source)
    @_coconut_tco  #149 (line in Coconut source)
    @_coconut_match_params('0 t', {"t": 'T.Any', "return": 'T.Any'})  #150 (line in Coconut source)
    def _parts(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #149 (line in Coconut source)

        def _coconut_mock_0(_coconut_match_first_arg=_coconut_sentinel, *_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #149 (line in Coconut source)
            return (_coconut_match_first_arg, _coconut_match_args, _coconut_match_kwargs,)  #149 (line in Coconut source)
        while True:  #149 (line in Coconut source)
            _coconut_match_check_0 = False  # type: _coconut.bool  #149 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error()  #149 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #149 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #149 (line in Coconut source)
            if TYPE_CHECKING:  #149 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #149 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #149 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #149 (line in Coconut source)
            if not _coconut_match_check_0:  #151 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #151 (line in Coconut source)
                _coconut_match_set_name_t = _coconut_sentinel  #151 (line in Coconut source)
                if TYPE_CHECKING:  #151 (line in Coconut source)
                    t = _coconut_sentinel  #151 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("t" in _coconut_match_kwargs)):  #151 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("t")  #151 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_0, Month):  #151 (line in Coconut source)
                        _coconut_match_set_name_t = _coconut_match_temp_0  #151 (line in Coconut source)
                        if not _coconut_match_kwargs:  #151 (line in Coconut source)
                            _coconut_match_check_0 = True  #151 (line in Coconut source)
                if _coconut_match_check_0:  #151 (line in Coconut source)
                    if _coconut_match_set_name_t is not _coconut_sentinel:  #151 (line in Coconut source)
                        t = _coconut_match_set_name_t  #151 (line in Coconut source)

                if _coconut_match_check_0:  #151 (line in Coconut source)

                        return t  #151 (line in Coconut source)

            if not _coconut_match_check_0:  #152 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #152 (line in Coconut source)
                _coconut_match_set_name_t = _coconut_sentinel  #152 (line in Coconut source)
                if TYPE_CHECKING:  #152 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #152 (line in Coconut source)
                    t = _coconut_sentinel  #152 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("t" in _coconut_match_kwargs)):  #152 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("t")  #152 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_1, (DiffTime, NominalDiffTime)):  #152 (line in Coconut source)
                        _coconut_match_set_name_t = _coconut_match_temp_1  #152 (line in Coconut source)
                        if not _coconut_match_kwargs:  #152 (line in Coconut source)
                            _coconut_match_check_0 = True  #152 (line in Coconut source)
                if _coconut_match_check_0:  #152 (line in Coconut source)
                    if _coconut_match_set_name_t is not _coconut_sentinel:  #152 (line in Coconut source)
                        t = _coconut_match_set_name_t  #152 (line in Coconut source)

                if _coconut_match_check_0:  #152 (line in Coconut source)

                        return _Duration(0, t.picoseconds)  #152 (line in Coconut source)

            if not _coconut_match_check_0:  #153 (line in Coconut source)
                if TYPE_CHECKING or ((_coconut_match_args_len == 1)) and (_coconut.isinstance(_coconut_match_args[0], CalendarDiffDays)):  #153 (line in Coconut source)
                    _coconut_match_kwargs = _coconut_match_kwargs_store  #153 (line in Coconut source)
                    _coconut_match_set_name_months = _coconut_sentinel  #153 (line in Coconut source)
                    _coconut_match_set_name_days = _coconut_sentinel  #153 (line in Coconut source)
                    if TYPE_CHECKING:  #153 (line in Coconut source)
                        _coconut_match_args = _coconut_match_args_orig  #153 (line in Coconut source)
                        months = _coconut_sentinel  #153 (line in Coconut source)
                        days = _coconut_sentinel  #153 (line in Coconut source)
                    if _coconut_match_args_len == 1:  #153 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut_match_args[0]  #153 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_2, CalendarDiffDays):  #153 (line in Coconut source)
                            _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, CalendarDiffDays, 'CalendarDiffDays', 2)  #153 (line in Coconut source)
                            if _coconut_match_temp_3 is not None:  #153 (line in Coconut source)
                                _coconut_match_set_name_months = _coconut_match_temp_3[0]  #153 (line in Coconut source)
                                _coconut_match_set_name_days = _coconut_match_temp_3[1]  #153 (line in Coconut source)
                                if not _coconut_match_kwargs:  #153 (line in Coconut source)
                                    _coconut_match_check_0 = True  #153 (line in Coconut source)
                    if _coconut_match_check_0:  #153 (line in Coconut source)
                        if _coconut_match_set_name_months is not _coconut_sentinel:  #153 (line in Coconut source)
                            months = _coconut_match_set_name_months  #153 (line in Coconut source)
                        if _coconut_match_set_name_days is not _coconut_sentinel:  #153 (line in Coconut source)
                            days = _coconut_match_set_name_days  #153 (line in Coconut source)

                if _coconut_match_check_0:  #153 (line in Coconut source)

                        return _Duration(months, days * 86400 * _PICO)  #153 (line in Coconut source)

            if not _coconut_match_check_0:  #154 (line in Coconut source)
                if TYPE_CHECKING or ((_coconut_match_args_len == 1)) and (_coconut.isinstance(_coconut_match_args[0], CalendarDiffTime)):  #154 (line in Coconut source)
                    _coconut_match_kwargs = _coconut_match_kwargs_store  #154 (line in Coconut source)
                    _coconut_match_set_name_months = _coconut_sentinel  #154 (line in Coconut source)
                    _coconut_match_set_name_t = _coconut_sentinel  #154 (line in Coconut source)
                    if TYPE_CHECKING:  #154 (line in Coconut source)
                        _coconut_match_args = _coconut_match_args_orig  #154 (line in Coconut source)
                        months = _coconut_sentinel  #154 (line in Coconut source)
                        t = _coconut_sentinel  #154 (line in Coconut source)
                    if _coconut_match_args_len == 1:  #154 (line in Coconut source)
                        _coconut_match_temp_4 = _coconut_match_args[0]  #154 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_4, CalendarDiffTime):  #154 (line in Coconut source)
                            _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, CalendarDiffTime, 'CalendarDiffTime', 2)  #154 (line in Coconut source)
                            if _coconut_match_temp_5 is not None:  #154 (line in Coconut source)
                                _coconut_match_set_name_months = _coconut_match_temp_5[0]  #154 (line in Coconut source)
                                _coconut_match_set_name_t = _coconut_match_temp_5[1]  #154 (line in Coconut source)
                                if not _coconut_match_kwargs:  #154 (line in Coconut source)
                                    _coconut_match_check_0 = True  #154 (line in Coconut source)
                    if _coconut_match_check_0:  #154 (line in Coconut source)
                        if _coconut_match_set_name_months is not _coconut_sentinel:  #154 (line in Coconut source)
                            months = _coconut_match_set_name_months  #154 (line in Coconut source)
                        if _coconut_match_set_name_t is not _coconut_sentinel:  #154 (line in Coconut source)
                            t = _coconut_match_set_name_t  #154 (line in Coconut source)

                if _coconut_match_check_0:  #154 (line in Coconut source)

                        return _Duration(months, t.picoseconds)  #154 (line in Coconut source)

            if not _coconut_match_check_0:  #155 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #155 (line in Coconut source)
                _coconut_match_set_name_t = _coconut_sentinel  #155 (line in Coconut source)
                if TYPE_CHECKING:  #155 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #155 (line in Coconut source)
                    t = _coconut_sentinel  #155 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("t" in _coconut_match_kwargs)):  #155 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("t")  #155 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_6, Day):  #155 (line in Coconut source)
                        _coconut_match_set_name_t = _coconut_match_temp_6  #155 (line in Coconut source)
                        if not _coconut_match_kwargs:  #155 (line in Coconut source)
                            _coconut_match_check_0 = True  #155 (line in Coconut source)
                if _coconut_match_check_0:  #155 (line in Coconut source)
                    if _coconut_match_set_name_t is not _coconut_sentinel:  #155 (line in Coconut source)
                        t = _coconut_match_set_name_t  #155 (line in Coconut source)

                if _coconut_match_check_0:  #155 (line in Coconut source)

                        return _Parts(t, None, None, None)  #155 (line in Coconut source)

            if not _coconut_match_check_0:  #156 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #156 (line in Coconut source)
                _coconut_match_set_name_t = _coconut_sentinel  #156 (line in Coconut source)
                if TYPE_CHECKING:  #156 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #156 (line in Coconut source)
                    t = _coconut_sentinel  #156 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("t" in _coconut_match_kwargs)):  #156 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("t")  #156 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_7, TimeOfDay):  #156 (line in Coconut source)
                        _coconut_match_set_name_t = _coconut_match_temp_7  #156 (line in Coconut source)
                        if not _coconut_match_kwargs:  #156 (line in Coconut source)
                            _coconut_match_check_0 = True  #156 (line in Coconut source)
                if _coconut_match_check_0:  #156 (line in Coconut source)
                    if _coconut_match_set_name_t is not _coconut_sentinel:  #156 (line in Coconut source)
                        t = _coconut_match_set_name_t  #156 (line in Coconut source)

                if _coconut_match_check_0:  #156 (line in Coconut source)

                        return _Parts(None, t, None, None)  #156 (line in Coconut source)

            if not _coconut_match_check_0:  #157 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #157 (line in Coconut source)
                _coconut_match_set_name_t = _coconut_sentinel  #157 (line in Coconut source)
                if TYPE_CHECKING:  #157 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #157 (line in Coconut source)
                    t = _coconut_sentinel  #157 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("t" in _coconut_match_kwargs)):  #157 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("t")  #157 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_8, LocalTime):  #157 (line in Coconut source)
                        _coconut_match_set_name_t = _coconut_match_temp_8  #157 (line in Coconut source)
                        if not _coconut_match_kwargs:  #157 (line in Coconut source)
                            _coconut_match_check_0 = True  #157 (line in Coconut source)
                if _coconut_match_check_0:  #157 (line in Coconut source)
                    if _coconut_match_set_name_t is not _coconut_sentinel:  #157 (line in Coconut source)
                        t = _coconut_match_set_name_t  #157 (line in Coconut source)

                if _coconut_match_check_0:  #157 (line in Coconut source)

                        return _Parts(t.localDay, t.localTimeOfDay, None, None)  #157 (line in Coconut source)

            if not _coconut_match_check_0:  #158 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #158 (line in Coconut source)
                _coconut_match_set_name_t = _coconut_sentinel  #158 (line in Coconut source)
                if TYPE_CHECKING:  #158 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #158 (line in Coconut source)
                    t = _coconut_sentinel  #158 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("t" in _coconut_match_kwargs)):  #158 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("t")  #158 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_9, TimeZone):  #158 (line in Coconut source)
                        _coconut_match_set_name_t = _coconut_match_temp_9  #158 (line in Coconut source)
                        if not _coconut_match_kwargs:  #158 (line in Coconut source)
                            _coconut_match_check_0 = True  #158 (line in Coconut source)
                if _coconut_match_check_0:  #158 (line in Coconut source)
                    if _coconut_match_set_name_t is not _coconut_sentinel:  #158 (line in Coconut source)
                        t = _coconut_match_set_name_t  #158 (line in Coconut source)

                if _coconut_match_check_0:  #158 (line in Coconut source)

                        return _Parts(None, None, t, None)  #158 (line in Coconut source)

            if not _coconut_match_check_0:  #159 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #159 (line in Coconut source)
                _coconut_match_set_name_t = _coconut_sentinel  #159 (line in Coconut source)
                if TYPE_CHECKING:  #159 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #159 (line in Coconut source)
                    t = _coconut_sentinel  #159 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("t" in _coconut_match_kwargs)):  #159 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("t")  #159 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_10, ZonedTime):  #159 (line in Coconut source)
                        _coconut_match_set_name_t = _coconut_match_temp_10  #159 (line in Coconut source)
                        if not _coconut_match_kwargs:  #159 (line in Coconut source)
                            _coconut_match_check_0 = True  #159 (line in Coconut source)
                if _coconut_match_check_0:  #159 (line in Coconut source)
                    if _coconut_match_set_name_t is not _coconut_sentinel:  #159 (line in Coconut source)
                        t = _coconut_match_set_name_t  #159 (line in Coconut source)

                if _coconut_match_check_0:  #159 (line in Coconut source)

                        return _Parts(t.zonedTimeToLocalTime.localDay, t.zonedTimeToLocalTime.localTimeOfDay, t.zonedTimeZone, utcTimeToPOSIXSeconds(localTimeToUTC(t.zonedTimeZone, t.zonedTimeToLocalTime)))  #159 (line in Coconut source)

            if not _coconut_match_check_0:  #165 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #165 (line in Coconut source)
                _coconut_match_set_name_t = _coconut_sentinel  #165 (line in Coconut source)
                if TYPE_CHECKING:  #165 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #165 (line in Coconut source)
                    t = _coconut_sentinel  #165 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("t" in _coconut_match_kwargs)):  #165 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("t")  #165 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_11, UTCTime):  #165 (line in Coconut source)
                        _coconut_match_set_name_t = _coconut_match_temp_11  #165 (line in Coconut source)
                        if not _coconut_match_kwargs:  #165 (line in Coconut source)
                            _coconut_match_check_0 = True  #165 (line in Coconut source)
                if _coconut_match_check_0:  #165 (line in Coconut source)
                    if _coconut_match_set_name_t is not _coconut_sentinel:  #165 (line in Coconut source)
                        t = _coconut_match_set_name_t  #165 (line in Coconut source)

                if _coconut_match_check_0:  #165 (line in Coconut source)

                        try:  #165 (line in Coconut source)
                            _coconut_tre_check_0 = _parts is _coconut_recursive_func_0  #165 (line in Coconut source)
                        except _coconut.NameError:  #165 (line in Coconut source)
                            _coconut_tre_check_0 = False  #165 (line in Coconut source)
                        if _coconut_tre_check_0:  #165 (line in Coconut source)
                            (_coconut_match_first_arg, _coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(utcToZonedTime(utc, t))  #165 (line in Coconut source)
                            continue  #165 (line in Coconut source)
                        else:  #165 (line in Coconut source)
                            return _coconut_tail_call_of(_parts)(utcToZonedTime(utc, t))  #165 (line in Coconut source)


            if not _coconut_match_check_0:  #166 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #166 (line in Coconut source)
                _coconut_match_set_name_t = _coconut_sentinel  #166 (line in Coconut source)
                if TYPE_CHECKING:  #166 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #166 (line in Coconut source)
                    t = _coconut_sentinel  #166 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("t" in _coconut_match_kwargs)):  #166 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("t")  #166 (line in Coconut source)
                    _coconut_match_set_name_t = _coconut_match_temp_12  #166 (line in Coconut source)
                    if not _coconut_match_kwargs:  #166 (line in Coconut source)
                        _coconut_match_check_0 = True  #166 (line in Coconut source)
                if _coconut_match_check_0:  #166 (line in Coconut source)
                    if _coconut_match_set_name_t is not _coconut_sentinel:  #166 (line in Coconut source)
                        t = _coconut_match_set_name_t  #166 (line in Coconut source)

                if _coconut_match_check_0:  #166 (line in Coconut source)

                        raise TypeError("formatTime: can't format a {_coconut_format_0}".format(_coconut_format_0=(type(t).__name__)))  #167 (line in Coconut source)



            if _coconut_match_check_0 is False:  #149 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _parts:', _coconut_match_args)  #149 (line in Coconut source)
            return None  #149 (line in Coconut source)

    _coconut_recursive_func_0 = _parts  #149 (line in Coconut source)



class _Num(_coconut.typing.NamedTuple("_Num", [("value", 'int'), ("pad", 'str'), ("width", 'int')])):  #170 (line in Coconut source)
    """A number, padded by default with pad to width."""  #171 (line in Coconut source)


    __slots__ = ()  #170 (line in Coconut source)
    _coconut_is_data = True  #170 (line in Coconut source)
    __match_args__ = ('value', 'pad', 'width')  #170 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #170 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #170 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #170 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #170 (line in Coconut source)
    def __eq__(self, other):  #170 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #170 (line in Coconut source)
    def __hash__(self):  #170 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #170 (line in Coconut source)
    if not TYPE_CHECKING:  #170 (line in Coconut source)
        value: int  #170 (line in Coconut source)
        pad: str  #170 (line in Coconut source)
        width: int  #170 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #170 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #170 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #170 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #170 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #170 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (value, pad, width,) = _coconut.data_field_getters(3)  #170 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #170 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('value', 'pad', 'width'))  #170 (line in Coconut source)

class _Text(_coconut.typing.NamedTuple("_Text", [("text", 'str')])):  #174 (line in Coconut source)
    """Text, which the padding modifiers don't change."""  #175 (line in Coconut source)


    __slots__ = ()  #174 (line in Coconut source)
    _coconut_is_data = True  #174 (line in Coconut source)
    __match_args__ = ('text',)  #174 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #174 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #174 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #174 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #174 (line in Coconut source)
    def __eq__(self, other):  #174 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #174 (line in Coconut source)
    def __hash__(self):  #174 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #174 (line in Coconut source)
    if not TYPE_CHECKING:  #174 (line in Coconut source)
        text: str  #174 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #174 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #174 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #174 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #174 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #174 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (text,) = _coconut.data_field_getters(1)  #174 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #174 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('text',))  #174 (line in Coconut source)

class _Sub(_coconut.typing.NamedTuple("_Sub", [("fmt", 'str')])):  #178 (line in Coconut source)
    """A format that the specifier stands for."""  #179 (line in Coconut source)


    __slots__ = ()  #178 (line in Coconut source)
    _coconut_is_data = True  #178 (line in Coconut source)
    __match_args__ = ('fmt',)  #178 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #178 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #178 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #178 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #178 (line in Coconut source)
    def __eq__(self, other):  #178 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #178 (line in Coconut source)
    def __hash__(self):  #178 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #178 (line in Coconut source)
    if not TYPE_CHECKING:  #178 (line in Coconut source)
        fmt: str  #178 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #178 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #178 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #178 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #178 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #178 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (fmt,) = _coconut.data_field_getters(1)  #178 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #178 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('fmt',))  #178 (line in Coconut source)

def _hour12(tod: TimeOfDay) -> int:  #182 (line in Coconut source)
    return (tod.todHour - 1) % 12 + 1  #182 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_hour12)  #182 (line in Coconut source)


@_coconut_tco  #185 (line in Coconut source)
def _sec_fraction(tod: TimeOfDay) -> str:  #185 (line in Coconut source)
    """The 12 digits of picoseconds of the second."""  #186 (line in Coconut source)
    return _coconut_tail_call_of(str(_to_pico(tod.todSec) % _PICO).zfill)(12)  #187 (line in Coconut source)


#: the specifiers, by letter, and what each gives for a time's parts and the locale
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sec_fraction)  #185 (line in Coconut source)


_specs: T.Dict[str, _coconut.typing.Callable[[_Parts, TimeLocale], T.Any]] = {"z": lambda p, _l: _Text(timeZoneOffsetString_(None, p.zone)), "Z": lambda p, _l: _Text(p.zone.timeZoneName or timeZoneOffsetString_(None, p.zone)), "c": lambda _p, loc: _Sub(loc.dateTimeFmt), "R": lambda _p, _l: _Sub("%H:%M"), "T": lambda _p, _l: _Sub("%H:%M:%S"), "X": lambda _p, loc: _Sub(loc.timeFmt), "r": lambda _p, loc: _Sub(loc.time12Fmt), "P": lambda p, loc: _Text(loc.amPm[p.tod.todHour >= 12].lower()), "p": lambda p, loc: _Text(loc.amPm[p.tod.todHour >= 12]), "H": lambda p, _l: _Num(p.tod.todHour, "0", 2), "k": lambda p, _l: _Num(p.tod.todHour, " ", 2), "I": lambda p, _l: _Num(_hour12(p.tod), "0", 2), "l": lambda p, _l: _Num(_hour12(p.tod), " ", 2), "M": lambda p, _l: _Num(p.tod.todMin, "0", 2), "S": lambda p, _l: _Num(_to_pico(p.tod.todSec) // _PICO, "0", 2), "q": lambda p, _l: _Text(_sec_fraction(p.tod)), "Q": lambda p, _l: _Text(("." + _sec_fraction(p.tod)).rstrip("0").rstrip(".")), "s": lambda p, _l: _Num(_to_pico(p.posix) // _PICO, "0", 1), "D": lambda _p, _l: _Sub("%m/%d/%y"), "F": lambda _p, _l: _Sub("%Y-%m-%d"), "x": lambda _p, loc: _Sub(loc.dateFmt), "Y": lambda p, _l: _Num(toGregorian(p.day)[0], "0", 4), "y": lambda p, _l: _Num(toGregorian(p.day)[0] % 100, "0", 2), "C": lambda p, _l: _Num(toGregorian(p.day)[0] // 100, "0", 2), "B": lambda p, loc: _Text(loc.months[toGregorian(p.day)[1] - 1][0]), "b": lambda p, loc: _Text(loc.months[toGregorian(p.day)[1] - 1][1]), "h": lambda p, loc: _Text(loc.months[toGregorian(p.day)[1] - 1][1]), "m": lambda p, _l: _Num(toGregorian(p.day)[1], "0", 2), "d": lambda p, _l: _Num(toGregorian(p.day)[2], "0", 2), "e": lambda p, _l: _Num(toGregorian(p.day)[2], " ", 2), "j": lambda p, _l: _Num(toOrdinalDate(p.day)[1], "0", 3), "G": lambda p, _l: _Num(toWeekDate(p.day)[0], "0", 4), "g": lambda p, _l: _Num(toWeekDate(p.day)[0] % 100, "0", 2), "f": lambda p, _l: _Num(toWeekDate(p.day)[0] // 100, "0", 2), "V": lambda p, _l: _Num(toWeekDate(p.day)[1], "0", 2), "u": lambda p, _l: _Num(toWeekDate(p.day)[2], "0", 1), "a": lambda p, loc: _Text(loc.wDays[sundayStartWeek(p.day)[1]][1]), "A": lambda p, loc: _Text(loc.wDays[sundayStartWeek(p.day)[1]][0]), "U": lambda p, _l: _Num(sundayStartWeek(p.day)[0], "0", 2), "w": lambda p, _l: _Num(sundayStartWeek(p.day)[1], "0", 1), "W": lambda p, _l: _Num(mondayStartWeek(p.day)[0], "0", 2)}  #191 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #191 (line in Coconut source)


class _Duration(_coconut.typing.NamedTuple("_Duration", [("months", 'int'), ("pico", 'int')])):  #239 (line in Coconut source)
    """A length of time to show, in months and picoseconds."""  #240 (line in Coconut source)


    __slots__ = ()  #239 (line in Coconut source)
    _coconut_is_data = True  #239 (line in Coconut source)
    __match_args__ = ('months', 'pico')  #239 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #239 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #239 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #239 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #239 (line in Coconut source)
    def __eq__(self, other):  #239 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #239 (line in Coconut source)
    def __hash__(self):  #239 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #239 (line in Coconut source)
    if not TYPE_CHECKING:  #239 (line in Coconut source)
        months: int  #239 (line in Coconut source)
        pico: int  #239 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #239 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #239 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #239 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #239 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #239 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (months, pico,) = _coconut.data_field_getters(2)  #239 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #239 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('months', 'pico'))  #239 (line in Coconut source)

def _count(t: _Duration, unit: int, per: _coconut.typing.Optional[int]) -> _Num:  #243 (line in Coconut source)
    """How many whole units of that many seconds are in t, or are left after taking out groups of per of them."""  #244 (line in Coconut source)
    _coconut_where_whole_0 = quot(t.pico, unit * _PICO)  #246 (line in Coconut source)


    return _Num(_coconut_where_whole_0 if per is None else quotRem(_coconut_where_whole_0, per)[1], "0", 1)  #245 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_count)  #243 (line in Coconut source)


def _decimal_seconds(pico: int) -> _Text:  #249 (line in Coconut source)
    _coconut_where_seconds_0, _coconut_where_rest_0 = divmod(abs(pico), _PICO)  #251 (line in Coconut source)


#: the specifiers for lengths of time
    return _Text(("-" if pico < 0 else "") + "{_coconut_format_0}.{_coconut_format_1:012d}".format(_coconut_format_0=(_coconut_where_seconds_0), _coconut_format_1=(_coconut_where_rest_0)).rstrip("0").rstrip("."))  #250 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_decimal_seconds)  #249 (line in Coconut source)


_duration_specs: T.Dict[str, _coconut.typing.Callable[[_Duration], T.Any]] = {"y": lambda t: _Num(quot(t.months, 12), "0", 1), "b": lambda t: _Num(t.months, "0", 1), "B": lambda t: _Num(quotRem(t.months, 12)[1], "0", 2), "w": lambda t: _count(t, 7 * 86400, None), "d": lambda t: _count(t, 86400, None), "D": lambda t: _count(t, 86400, 7), "h": lambda t: _count(t, 3600, None), "H": lambda t: _count(t, 3600, 24)._replace(width=2), "m": lambda t: _count(t, 60, None), "M": lambda t: _count(t, 60, 60)._replace(width=2), "s": lambda t: _count(t, 1, None), "S": lambda t: _count(t, 1, 60)._replace(width=2), "Es": lambda t: _decimal_seconds(t.pico), "ES": lambda t: _decimal_seconds(quotRem(t.pico, 60 * _PICO)[1])}  #250 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #255 (line in Coconut source)

#: the specifiers for months
_month_specs = frozenset("YyCBbhm")  #273 (line in Coconut source)

_spec_re = _re.compile(r"%([-_0^#]?)(\d*)(E?)(.)", _re.DOTALL)  #275 (line in Coconut source)


if TYPE_CHECKING:  #278 (line in Coconut source)
    @_coconut_tco  #278 (line in Coconut source)
    def _render(value: _coconut.typing.Union[_Num, _Text, _Sub], modifier: str, width: str, locale: TimeLocale, parts: T.Any) -> str:  #278 (line in Coconut source)
        """The text of a specifier's value, with the modifier and width applied."""  #278 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #278 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_0(value: _coconut.typing.Union[_Num, _Text, _Sub], modifier: str, width: str, locale: TimeLocale, parts: T.Any) -> None:  #278 (line in Coconut source)
        if _coconut.isinstance(value, _Sub) or _coconut.isinstance(value, _Text) or _coconut.isinstance(value, _Num):  #278 (line in Coconut source)
            pass  #278 (line in Coconut source)
        else:  #278 (line in Coconut source)
            _coconut.match_must_be_total(value)  #278 (line in Coconut source)

else:  #278 (line in Coconut source)
    @_coconut_tco  #278 (line in Coconut source)
    @_coconut_match_params('1 value, modifier, width, locale, parts', {"value": '_coconut.typing.Union[_Num, _Text, _Sub]', "modifier": 'str', "width": 'str', "locale": 'TimeLocale', "parts": 'T.Any', "return": 'str'})  #279 (line in Coconut source)
    def _render(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #278 (line in Coconut source)
        """The text of a specifier's value, with the modifier and width applied."""  #278 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #278 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #278 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #278 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #278 (line in Coconut source)
        if TYPE_CHECKING:  #278 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #278 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #278 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #278 (line in Coconut source)
        if not _coconut_match_check_1:  #281 (line in Coconut source)
            if TYPE_CHECKING or ((3 <= _coconut_match_args_len <= 5)) and (_coconut.isinstance(_coconut_match_args[0], _Sub)):  #281 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #281 (line in Coconut source)
                _coconut_match_set_name_fmt = _coconut_sentinel  #281 (line in Coconut source)
                _coconut_match_set_name_locale = _coconut_sentinel  #281 (line in Coconut source)
                _coconut_match_set_name_parts = _coconut_sentinel  #281 (line in Coconut source)
                if TYPE_CHECKING:  #281 (line in Coconut source)
                    fmt = _coconut_sentinel  #281 (line in Coconut source)
                    locale = _coconut_sentinel  #281 (line in Coconut source)
                    parts = _coconut_sentinel  #281 (line in Coconut source)
                if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 5) and ((_coconut_match_args_len > 3) != ("locale" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 4) != ("parts" in _coconut_match_kwargs)):  #281 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_args[0]  #281 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("locale")  #281 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("parts")  #281 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_13, _Sub):  #281 (line in Coconut source)
                        _coconut_match_temp_16 = _coconut_match_data_fields(_coconut_match_temp_13, _Sub, '_Sub', 1)  #281 (line in Coconut source)
                        _coconut_match_set_name_locale = _coconut_match_temp_14  #281 (line in Coconut source)
                        _coconut_match_set_name_parts = _coconut_match_temp_15  #281 (line in Coconut source)
                        if _coconut_match_temp_16 is not None:  #281 (line in Coconut source)
                            _coconut_match_set_name_fmt = _coconut_match_temp_16[0]  #281 (line in Coconut source)
                            if not _coconut_match_kwargs:  #281 (line in Coconut source)
                                _coconut_match_check_1 = True  #281 (line in Coconut source)
                if _coconut_match_check_1:  #281 (line in Coconut source)
                    if _coconut_match_set_name_fmt is not _coconut_sentinel:  #281 (line in Coconut source)
                        fmt = _coconut_match_set_name_fmt  #281 (line in Coconut source)
                    if _coconut_match_set_name_locale is not _coconut_sentinel:  #281 (line in Coconut source)
                        locale = _coconut_match_set_name_locale  #281 (line in Coconut source)
                    if _coconut_match_set_name_parts is not _coconut_sentinel:  #281 (line in Coconut source)
                        parts = _coconut_match_set_name_parts  #281 (line in Coconut source)

            if _coconut_match_check_1:  #281 (line in Coconut source)

                    return _coconut_tail_call_of(_format)(locale, fmt, parts)  #281 (line in Coconut source)

        if not _coconut_match_check_1:  #282 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #282 (line in Coconut source)
            _coconut_match_set_name_text = _coconut_sentinel  #282 (line in Coconut source)
            _coconut_match_set_name_width = _coconut_sentinel  #282 (line in Coconut source)
            if TYPE_CHECKING:  #282 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #282 (line in Coconut source)
                text = _coconut_sentinel  #282 (line in Coconut source)
                width = _coconut_sentinel  #282 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len == 5) and ("width" not in _coconut_match_kwargs):  #282 (line in Coconut source)
                if _coconut_match_args[1] == "^":  #282 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_args[0]  #282 (line in Coconut source)
                    _coconut_match_set_name_width = _coconut_match_args[2]  #282 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_17, _Text):  #282 (line in Coconut source)
                        _coconut_match_temp_18 = _coconut_match_data_fields(_coconut_match_temp_17, _Text, '_Text', 1)  #282 (line in Coconut source)
                        if _coconut_match_temp_18 is not None:  #282 (line in Coconut source)
                            _coconut_match_set_name_text = _coconut_match_temp_18[0]  #282 (line in Coconut source)
                            if not _coconut_match_kwargs:  #282 (line in Coconut source)
                                _coconut_match_check_1 = True  #282 (line in Coconut source)
            if _coconut_match_check_1:  #282 (line in Coconut source)
                if _coconut_match_set_name_text is not _coconut_sentinel:  #282 (line in Coconut source)
                    text = _coconut_match_set_name_text  #282 (line in Coconut source)
                if _coconut_match_set_name_width is not _coconut_sentinel:  #282 (line in Coconut source)
                    width = _coconut_match_set_name_width  #282 (line in Coconut source)

            if _coconut_match_check_1:  #282 (line in Coconut source)

                    return _coconut_tail_call_of(text.upper().rjust)(int(width or 0))  #282 (line in Coconut source)

        if not _coconut_match_check_1:  #283 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #283 (line in Coconut source)
            _coconut_match_set_name_text = _coconut_sentinel  #283 (line in Coconut source)
            _coconut_match_set_name_width = _coconut_sentinel  #283 (line in Coconut source)
            if TYPE_CHECKING:  #283 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #283 (line in Coconut source)
                text = _coconut_sentinel  #283 (line in Coconut source)
                width = _coconut_sentinel  #283 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len == 5) and ("width" not in _coconut_match_kwargs):  #283 (line in Coconut source)
                if _coconut_match_args[1] == "#":  #283 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_args[0]  #283 (line in Coconut source)
                    _coconut_match_set_name_width = _coconut_match_args[2]  #283 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_19, _Text):  #283 (line in Coconut source)
                        _coconut_match_temp_20 = _coconut_match_data_fields(_coconut_match_temp_19, _Text, '_Text', 1)  #283 (line in Coconut source)
                        if _coconut_match_temp_20 is not None:  #283 (line in Coconut source)
                            _coconut_match_set_name_text = _coconut_match_temp_20[0]  #283 (line in Coconut source)
                            if not _coconut_match_kwargs:  #283 (line in Coconut source)
                                _coconut_match_check_1 = True  #283 (line in Coconut source)
            if _coconut_match_check_1:  #283 (line in Coconut source)
                if _coconut_match_set_name_text is not _coconut_sentinel:  #283 (line in Coconut source)
                    text = _coconut_match_set_name_text  #283 (line in Coconut source)
                if _coconut_match_set_name_width is not _coconut_sentinel:  #283 (line in Coconut source)
                    width = _coconut_match_set_name_width  #283 (line in Coconut source)

            if _coconut_match_check_1:  #283 (line in Coconut source)

                    return _coconut_tail_call_of(text.lower().rjust)(int(width or 0))  #283 (line in Coconut source)

        if not _coconut_match_check_1:  #284 (line in Coconut source)
            if not TYPE_CHECKING:  #284 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut_match_args_len == 5)  #284 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 and (_coconut.isinstance(_coconut_match_args[0], _Text)):  #284 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #284 (line in Coconut source)
                _coconut_match_set_name_text = _coconut_sentinel  #284 (line in Coconut source)
                _coconut_match_set_name_width = _coconut_sentinel  #284 (line in Coconut source)
                if TYPE_CHECKING:  #284 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #284 (line in Coconut source)
                    text = _coconut_sentinel  #284 (line in Coconut source)
                    width = _coconut_sentinel  #284 (line in Coconut source)
                if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len == 5) and ("width" not in _coconut_match_kwargs):  #284 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_args[0]  #284 (line in Coconut source)
                    _coconut_match_set_name_width = _coconut_match_args[2]  #284 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_21, _Text):  #284 (line in Coconut source)
                        _coconut_match_temp_22 = _coconut_match_data_fields(_coconut_match_temp_21, _Text, '_Text', 1)  #284 (line in Coconut source)
                        if _coconut_match_temp_22 is not None:  #284 (line in Coconut source)
                            _coconut_match_set_name_text = _coconut_match_temp_22[0]  #284 (line in Coconut source)
                            if not _coconut_match_kwargs:  #284 (line in Coconut source)
                                _coconut_match_check_1 = True  #284 (line in Coconut source)
                if _coconut_match_check_1:  #284 (line in Coconut source)
                    if _coconut_match_set_name_text is not _coconut_sentinel:  #284 (line in Coconut source)
                        text = _coconut_match_set_name_text  #284 (line in Coconut source)
                    if _coconut_match_set_name_width is not _coconut_sentinel:  #284 (line in Coconut source)
                        width = _coconut_match_set_name_width  #284 (line in Coconut source)

            if _coconut_match_check_1:  #284 (line in Coconut source)

                    return _coconut_tail_call_of(text.rjust)(int(width or 0))  #284 (line in Coconut source)

        if not _coconut_match_check_1:  #285 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 and (_coconut.isinstance(_coconut_match_args[0], _Num)):  #285 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #285 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_sentinel  #285 (line in Coconut source)
                _coconut_match_set_name_pad = _coconut_sentinel  #285 (line in Coconut source)
                _coconut_match_set_name_default_width = _coconut_sentinel  #285 (line in Coconut source)
                _coconut_match_set_name_modifier = _coconut_sentinel  #285 (line in Coconut source)
                _coconut_match_set_name_width = _coconut_sentinel  #285 (line in Coconut source)
                if TYPE_CHECKING:  #285 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #285 (line in Coconut source)
                    n = _coconut_sentinel  #285 (line in Coconut source)
                    pad = _coconut_sentinel  #285 (line in Coconut source)
                    default_width = _coconut_sentinel  #285 (line in Coconut source)
                    modifier = _coconut_sentinel  #285 (line in Coconut source)
                    width = _coconut_sentinel  #285 (line in Coconut source)
                if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len == 5) and ("modifier" not in _coconut_match_kwargs) and ("width" not in _coconut_match_kwargs):  #285 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_args[0]  #285 (line in Coconut source)
                    _coconut_match_set_name_modifier = _coconut_match_args[1]  #285 (line in Coconut source)
                    _coconut_match_set_name_width = _coconut_match_args[2]  #285 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_23, _Num):  #285 (line in Coconut source)
                        _coconut_match_temp_24 = _coconut_match_data_fields(_coconut_match_temp_23, _Num, '_Num', 3)  #285 (line in Coconut source)
                        if _coconut_match_temp_24 is not None:  #285 (line in Coconut source)
                            _coconut_match_set_name_n = _coconut_match_temp_24[0]  #285 (line in Coconut source)
                            _coconut_match_set_name_pad = _coconut_match_temp_24[1]  #285 (line in Coconut source)
                            _coconut_match_set_name_default_width = _coconut_match_temp_24[2]  #285 (line in Coconut source)
                            if not _coconut_match_kwargs:  #285 (line in Coconut source)
                                _coconut_match_check_1 = True  #285 (line in Coconut source)
                if _coconut_match_check_1:  #285 (line in Coconut source)
                    if _coconut_match_set_name_n is not _coconut_sentinel:  #285 (line in Coconut source)
                        n = _coconut_match_set_name_n  #285 (line in Coconut source)
                    if _coconut_match_set_name_pad is not _coconut_sentinel:  #285 (line in Coconut source)
                        pad = _coconut_match_set_name_pad  #285 (line in Coconut source)
                    if _coconut_match_set_name_default_width is not _coconut_sentinel:  #285 (line in Coconut source)
                        default_width = _coconut_match_set_name_default_width  #285 (line in Coconut source)
                    if _coconut_match_set_name_modifier is not _coconut_sentinel:  #285 (line in Coconut source)
                        modifier = _coconut_match_set_name_modifier  #285 (line in Coconut source)
                    if _coconut_match_set_name_width is not _coconut_sentinel:  #285 (line in Coconut source)
                        width = _coconut_match_set_name_width  #285 (line in Coconut source)

            if _coconut_match_check_1:  #285 (line in Coconut source)

                    digits = str(abs(n))  #286 (line in Coconut source)
                    padded = (digits if modifier == "-" else digits.rjust(int(width or default_width), " " if modifier == "_" else "0" if modifier == "0" else pad))  #287 (line in Coconut source)
                    return ("-" if n < 0 else "") + padded  #292 (line in Coconut source)



        if _coconut_match_check_1 is False:  #278 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _render:', _coconut_match_args)  #278 (line in Coconut source)




if TYPE_CHECKING:  #295 (line in Coconut source)
    @_coconut_tco  #295 (line in Coconut source)
    def _expand(m: _re.Match[str], locale: TimeLocale, parts: T.Any) -> str:  #295 (line in Coconut source)
        """The text that a match of _spec_re stands for."""  #295 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #295 (line in Coconut source)
else:  #295 (line in Coconut source)
    @_coconut_tco  #295 (line in Coconut source)
    @_coconut_match_params('0 m, locale, parts', {"m": '_re.Match[str]', "locale": 'TimeLocale', "parts": 'T.Any', "return": 'str'})  #296 (line in Coconut source)
    def _expand(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #295 (line in Coconut source)
        """The text that a match of _spec_re stands for."""  #295 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #295 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #295 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #295 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #295 (line in Coconut source)
        if TYPE_CHECKING:  #295 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #295 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #295 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #295 (line in Coconut source)
        if not _coconut_match_check_2:  #298 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #298 (line in Coconut source)
            _coconut_match_set_name_m = _coconut_sentinel  #298 (line in Coconut source)
            if TYPE_CHECKING:  #298 (line in Coconut source)
                m = _coconut_sentinel  #298 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("m" not in _coconut_match_kwargs):  #298 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_args[0]  #298 (line in Coconut source)
                if not _coconut_match_kwargs:  #298 (line in Coconut source)
                    _coconut_match_check_2 = True  #298 (line in Coconut source)
            if _coconut_match_check_2:  #298 (line in Coconut source)
                if _coconut_match_set_name_m is not _coconut_sentinel:  #298 (line in Coconut source)
                    m = _coconut_match_set_name_m  #298 (line in Coconut source)
            if _coconut_match_check_2 and not (m.group(4) == "%"):  #298 (line in Coconut source)
                _coconut_match_check_2 = False  #298 (line in Coconut source)

            if _coconut_match_check_2:  #298 (line in Coconut source)

                    if TYPE_CHECKING:  #298 (line in Coconut source)
                        assert m.group(4) == "%"  #298 (line in Coconut source)
                    return "%"  #298 (line in Coconut source)

        if not _coconut_match_check_2:  #299 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #299 (line in Coconut source)
            _coconut_match_set_name_m = _coconut_sentinel  #299 (line in Coconut source)
            if TYPE_CHECKING:  #299 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #299 (line in Coconut source)
                m = _coconut_sentinel  #299 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("m" not in _coconut_match_kwargs):  #299 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_args[0]  #299 (line in Coconut source)
                if not _coconut_match_kwargs:  #299 (line in Coconut source)
                    _coconut_match_check_2 = True  #299 (line in Coconut source)
            if _coconut_match_check_2:  #299 (line in Coconut source)
                if _coconut_match_set_name_m is not _coconut_sentinel:  #299 (line in Coconut source)
                    m = _coconut_match_set_name_m  #299 (line in Coconut source)
            if _coconut_match_check_2 and not (m.group(4) == "t"):  #299 (line in Coconut source)
                _coconut_match_check_2 = False  #299 (line in Coconut source)

            if _coconut_match_check_2:  #299 (line in Coconut source)

                    if TYPE_CHECKING:  #299 (line in Coconut source)
                        assert m.group(4) == "t"  #299 (line in Coconut source)
                    return "\t"  #299 (line in Coconut source)

        if not _coconut_match_check_2:  #300 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #300 (line in Coconut source)
            _coconut_match_set_name_m = _coconut_sentinel  #300 (line in Coconut source)
            if TYPE_CHECKING:  #300 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #300 (line in Coconut source)
                m = _coconut_sentinel  #300 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("m" not in _coconut_match_kwargs):  #300 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_args[0]  #300 (line in Coconut source)
                if not _coconut_match_kwargs:  #300 (line in Coconut source)
                    _coconut_match_check_2 = True  #300 (line in Coconut source)
            if _coconut_match_check_2:  #300 (line in Coconut source)
                if _coconut_match_set_name_m is not _coconut_sentinel:  #300 (line in Coconut source)
                    m = _coconut_match_set_name_m  #300 (line in Coconut source)
            if _coconut_match_check_2 and not (m.group(4) == "n"):  #300 (line in Coconut source)
                _coconut_match_check_2 = False  #300 (line in Coconut source)

            if _coconut_match_check_2:  #300 (line in Coconut source)

                    if TYPE_CHECKING:  #300 (line in Coconut source)
                        assert m.group(4) == "n"  #300 (line in Coconut source)
                    return "\n"  #300 (line in Coconut source)

        if not _coconut_match_check_2:  #301 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #301 (line in Coconut source)
            _coconut_match_set_name_m = _coconut_sentinel  #301 (line in Coconut source)
            _coconut_match_set_name_locale = _coconut_sentinel  #301 (line in Coconut source)
            _coconut_match_set_name_t = _coconut_sentinel  #301 (line in Coconut source)
            if TYPE_CHECKING:  #301 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #301 (line in Coconut source)
                m = _coconut_sentinel  #301 (line in Coconut source)
                locale = _coconut_sentinel  #301 (line in Coconut source)
                t = _coconut_sentinel  #301 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("locale" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("t" in _coconut_match_kwargs)):  #301 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #301 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("locale")  #301 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("t")  #301 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_27, _Duration):  #301 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_25  #301 (line in Coconut source)
                    _coconut_match_set_name_locale = _coconut_match_temp_26  #301 (line in Coconut source)
                    _coconut_match_set_name_t = _coconut_match_temp_27  #301 (line in Coconut source)
                    if not _coconut_match_kwargs:  #301 (line in Coconut source)
                        _coconut_match_check_2 = True  #301 (line in Coconut source)
            if _coconut_match_check_2:  #301 (line in Coconut source)
                if _coconut_match_set_name_m is not _coconut_sentinel:  #301 (line in Coconut source)
                    m = _coconut_match_set_name_m  #301 (line in Coconut source)
                if _coconut_match_set_name_locale is not _coconut_sentinel:  #301 (line in Coconut source)
                    locale = _coconut_match_set_name_locale  #301 (line in Coconut source)
                if _coconut_match_set_name_t is not _coconut_sentinel:  #301 (line in Coconut source)
                    t = _coconut_match_set_name_t  #301 (line in Coconut source)
            if _coconut_match_check_2 and not (m.group(3) + m.group(4) in _duration_specs):  #301 (line in Coconut source)
                _coconut_match_check_2 = False  #301 (line in Coconut source)

            if _coconut_match_check_2:  #301 (line in Coconut source)

                    if TYPE_CHECKING:  #301 (line in Coconut source)
                        assert m.group(3) + m.group(4) in _duration_specs  #301 (line in Coconut source)
                    return _coconut_tail_call_of(_render)(_duration_specs[m.group(3) + m.group(4)](t), m.group(1), m.group(2), locale, t)  #301 (line in Coconut source)

        if not _coconut_match_check_2:  #304 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #304 (line in Coconut source)
            _coconut_match_set_name_m = _coconut_sentinel  #304 (line in Coconut source)
            _coconut_match_set_name_locale = _coconut_sentinel  #304 (line in Coconut source)
            _coconut_match_set_name_month = _coconut_sentinel  #304 (line in Coconut source)
            if TYPE_CHECKING:  #304 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #304 (line in Coconut source)
                m = _coconut_sentinel  #304 (line in Coconut source)
                locale = _coconut_sentinel  #304 (line in Coconut source)
                month = _coconut_sentinel  #304 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("locale" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("month" in _coconut_match_kwargs)):  #304 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #304 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("locale")  #304 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("month")  #304 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_30, Month):  #304 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_28  #304 (line in Coconut source)
                    _coconut_match_set_name_locale = _coconut_match_temp_29  #304 (line in Coconut source)
                    _coconut_match_set_name_month = _coconut_match_temp_30  #304 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_match_fields(_coconut_match_temp_30, Month, 'Month', 1)  #304 (line in Coconut source)
                    if _coconut_match_temp_31 is not None:  #304 (line in Coconut source)
                        if not _coconut_match_kwargs:  #304 (line in Coconut source)
                            _coconut_match_check_2 = True  #304 (line in Coconut source)
            if _coconut_match_check_2:  #304 (line in Coconut source)
                if _coconut_match_set_name_m is not _coconut_sentinel:  #304 (line in Coconut source)
                    m = _coconut_match_set_name_m  #304 (line in Coconut source)
                if _coconut_match_set_name_locale is not _coconut_sentinel:  #304 (line in Coconut source)
                    locale = _coconut_match_set_name_locale  #304 (line in Coconut source)
                if _coconut_match_set_name_month is not _coconut_sentinel:  #304 (line in Coconut source)
                    month = _coconut_match_set_name_month  #304 (line in Coconut source)
            if _coconut_match_check_2 and not (m.group(4) in _month_specs):  #304 (line in Coconut source)
                _coconut_match_check_2 = False  #304 (line in Coconut source)

            if _coconut_match_check_2:  #304 (line in Coconut source)

                    if TYPE_CHECKING:  #304 (line in Coconut source)
                        assert m.group(4) in _month_specs  #304 (line in Coconut source)
                    return _coconut_tail_call_of(_render)(_specs[m.group(4)](_parts(fromGregorian(*toYearMonth(month), 1)), locale), m.group(1), m.group(2), locale, month)  #304 (line in Coconut source)

        if not _coconut_match_check_2:  #311 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #311 (line in Coconut source)
            _coconut_match_set_name_m = _coconut_sentinel  #311 (line in Coconut source)
            _coconut_match_set_name_t = _coconut_sentinel  #311 (line in Coconut source)
            if TYPE_CHECKING:  #311 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #311 (line in Coconut source)
                m = _coconut_sentinel  #311 (line in Coconut source)
                t = _coconut_sentinel  #311 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("m" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("t" in _coconut_match_kwargs)):  #311 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_args[0]  #311 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("t")  #311 (line in Coconut source)
                _coconut_match_set_name_t = _coconut_match_temp_32  #311 (line in Coconut source)
                if not _coconut_match_kwargs:  #311 (line in Coconut source)
                    _coconut_match_check_2 = True  #311 (line in Coconut source)
            if _coconut_match_check_2:  #311 (line in Coconut source)
                if _coconut_match_set_name_m is not _coconut_sentinel:  #311 (line in Coconut source)
                    m = _coconut_match_set_name_m  #311 (line in Coconut source)
                if _coconut_match_set_name_t is not _coconut_sentinel:  #311 (line in Coconut source)
                    t = _coconut_match_set_name_t  #311 (line in Coconut source)
            if _coconut_match_check_2 and not ((isinstance)(t, (_Duration, Month))):  #311 (line in Coconut source)
                _coconut_match_check_2 = False  #311 (line in Coconut source)

            if _coconut_match_check_2:  #311 (line in Coconut source)

                    if TYPE_CHECKING:  #311 (line in Coconut source)
                        assert (isinstance)(t, (_Duration, Month))  #311 (line in Coconut source)
                    raise ValueError("formatTime: {_coconut_format_0!r} doesn't format a {_coconut_format_1}".format(_coconut_format_0=(m.group(0)), _coconut_format_1=(type(t).__name__.lstrip('_'))))  #312 (line in Coconut source)

        if not _coconut_match_check_2:  #313 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #313 (line in Coconut source)
            _coconut_match_set_name_m = _coconut_sentinel  #313 (line in Coconut source)
            _coconut_match_set_name_parts = _coconut_sentinel  #313 (line in Coconut source)
            if TYPE_CHECKING:  #313 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #313 (line in Coconut source)
                m = _coconut_sentinel  #313 (line in Coconut source)
                parts = _coconut_sentinel  #313 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("m" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("parts" in _coconut_match_kwargs)):  #313 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_args[0]  #313 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("parts")  #313 (line in Coconut source)
                _coconut_match_set_name_parts = _coconut_match_temp_33  #313 (line in Coconut source)
                if not _coconut_match_kwargs:  #313 (line in Coconut source)
                    _coconut_match_check_2 = True  #313 (line in Coconut source)
            if _coconut_match_check_2:  #313 (line in Coconut source)
                if _coconut_match_set_name_m is not _coconut_sentinel:  #313 (line in Coconut source)
                    m = _coconut_match_set_name_m  #313 (line in Coconut source)
                if _coconut_match_set_name_parts is not _coconut_sentinel:  #313 (line in Coconut source)
                    parts = _coconut_match_set_name_parts  #313 (line in Coconut source)
            if _coconut_match_check_2 and not (m.group(3) == "E" and m.group(4) == "z"):  #313 (line in Coconut source)
                _coconut_match_check_2 = False  #313 (line in Coconut source)

            if _coconut_match_check_2:  #313 (line in Coconut source)

                    if TYPE_CHECKING:  #313 (line in Coconut source)
                        assert m.group(3) == "E" and m.group(4) == "z"  #313 (line in Coconut source)
                    return _coconut_tail_call_of(timeZoneOffsetString_)(":", parts.zone)  #313 (line in Coconut source)

        if not _coconut_match_check_2:  #314 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #314 (line in Coconut source)
            _coconut_match_set_name_m = _coconut_sentinel  #314 (line in Coconut source)
            _coconut_match_set_name_locale = _coconut_sentinel  #314 (line in Coconut source)
            _coconut_match_set_name_parts = _coconut_sentinel  #314 (line in Coconut source)
            if TYPE_CHECKING:  #314 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #314 (line in Coconut source)
                m = _coconut_sentinel  #314 (line in Coconut source)
                locale = _coconut_sentinel  #314 (line in Coconut source)
                parts = _coconut_sentinel  #314 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("locale" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("parts" in _coconut_match_kwargs)):  #314 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #314 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("locale")  #314 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("parts")  #314 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_temp_34  #314 (line in Coconut source)
                _coconut_match_set_name_locale = _coconut_match_temp_35  #314 (line in Coconut source)
                _coconut_match_set_name_parts = _coconut_match_temp_36  #314 (line in Coconut source)
                if not _coconut_match_kwargs:  #314 (line in Coconut source)
                    _coconut_match_check_2 = True  #314 (line in Coconut source)
            if _coconut_match_check_2:  #314 (line in Coconut source)
                if _coconut_match_set_name_m is not _coconut_sentinel:  #314 (line in Coconut source)
                    m = _coconut_match_set_name_m  #314 (line in Coconut source)
                if _coconut_match_set_name_locale is not _coconut_sentinel:  #314 (line in Coconut source)
                    locale = _coconut_match_set_name_locale  #314 (line in Coconut source)
                if _coconut_match_set_name_parts is not _coconut_sentinel:  #314 (line in Coconut source)
                    parts = _coconut_match_set_name_parts  #314 (line in Coconut source)
            if _coconut_match_check_2 and not (m.group(4) in _specs):  #314 (line in Coconut source)
                _coconut_match_check_2 = False  #314 (line in Coconut source)

            if _coconut_match_check_2:  #314 (line in Coconut source)

                    if TYPE_CHECKING:  #314 (line in Coconut source)
                        assert m.group(4) in _specs  #314 (line in Coconut source)
                    return _coconut_tail_call_of(_render)(_specs[m.group(4)](parts, locale), m.group(1), m.group(2), locale, parts)  #314 (line in Coconut source)

        if not _coconut_match_check_2:  #317 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #317 (line in Coconut source)
            _coconut_match_set_name_m = _coconut_sentinel  #317 (line in Coconut source)
            if TYPE_CHECKING:  #317 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #317 (line in Coconut source)
                m = _coconut_sentinel  #317 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("m" not in _coconut_match_kwargs):  #317 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_args[0]  #317 (line in Coconut source)
                if not _coconut_match_kwargs:  #317 (line in Coconut source)
                    _coconut_match_check_2 = True  #317 (line in Coconut source)
            if _coconut_match_check_2:  #317 (line in Coconut source)
                if _coconut_match_set_name_m is not _coconut_sentinel:  #317 (line in Coconut source)
                    m = _coconut_match_set_name_m  #317 (line in Coconut source)

            if _coconut_match_check_2:  #317 (line in Coconut source)

                    raise ValueError("formatTime: unknown specifier {_coconut_format_0!r}".format(_coconut_format_0=(m.group(0))))  #318 (line in Coconut source)



        if _coconut_match_check_2 is False:  #295 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _expand:', _coconut_match_args)  #295 (line in Coconut source)




@_coconut_tco  #321 (line in Coconut source)
def _format(locale: TimeLocale, fmt: str, parts: T.Any) -> str:  #321 (line in Coconut source)
    return _coconut_tail_call_of(_spec_re.sub)(lambda m: _expand(m, locale, parts), fmt)  #322 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_format)  #321 (line in Coconut source)


@_coconut_tco  #325 (line in Coconut source)
def formatTime(locale: TimeLocale, fmt: str, t: T.Any) -> str:  #325 (line in Coconut source)
    """
    formatTime :: FormatTime t => TimeLocale -> String -> t -> String
    -- formats a Day, TimeOfDay, LocalTime, TimeZone, ZonedTime, or UTCTime
    --  (a UTCTime is in the UTC zone), a Month, or a DiffTime,
    --  NominalDiffTime, CalendarDiffDays, or CalendarDiffTime (with its own
    --  specifiers; see the top of this module)
    """  #332 (line in Coconut source)
    return _coconut_tail_call_of(_format)(locale, fmt, _parts(t))  #333 (line in Coconut source)


# Parsing:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(formatTime)  #325 (line in Coconut source)


def _names_re(names: _coconut.typing.Iterable[str]) -> str:  #339 (line in Coconut source)
    return "(" + "|".join((_re.escape(n) for n in sorted(names, key=len, reverse=True))) + ")"  #339 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_names_re)  #339 (line in Coconut source)


def _parse_res(locale: TimeLocale) -> T.Dict[str, str]:  #342 (line in Coconut source)
    """The regular expression each specifier matches."""  #343 (line in Coconut source)
    return {"z": r"([+-]\d\d:?\d\d)", "Z": r"([+-]\d\d:?\d\d|[A-Za-z]+)", "P": _names_re((n.lower() for n in locale.amPm)), "p": _names_re(locale.amPm), "H": r"(\d\d?)", "k": r"( ?\d\d?)", "I": r"(\d\d?)", "l": r"( ?\d\d?)", "M": r"(\d\d?)", "S": r"(\d\d?)", "q": r"(\d{1,12})", "Q": r"((?:\.\d*)?)", "s": r"(-?\d+)", "Y": r"(-?\d{1,})", "y": r"(\d\d)", "C": r"(-?\d{1,2})", "G": r"(-?\d{1,})", "g": r"(\d\d)", "f": r"(-?\d{1,2})", "B": _names_re((n for n, _ in locale.months)), "b": _names_re((a for _, a in locale.months)), "h": _names_re((a for _, a in locale.months)), "m": r"(\d\d?)", "d": r"(\d\d?)", "e": r"( ?\d\d?)", "j": r"(\d{1,3})", "V": r"(\d\d?)", "u": r"([1-7])", "a": _names_re((a for _, a in locale.wDays)), "A": _names_re((n for n, _ in locale.wDays)), "U": r"(\d\d?)", "w": r"([0-6])", "W": r"(\d\d?)"}  #344 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_res)  #342 (line in Coconut source)


@_coconut_tco  #369 (line in Coconut source)
def _expand_subs(locale: TimeLocale, fmt: str) -> str:  #369 (line in Coconut source)
    """fmt with %c, %R, %T, %X, %r, %D, %F, and %x replaced by what they stand for."""  #370 (line in Coconut source)
    expanded = _re.sub(r"%([-_0^#]?)(\d*)([cRTXrDFx])", lambda m: _specs[m.group(3)](_Parts(None, None, None, None), locale).fmt, fmt)  #371 (line in Coconut source)
    if expanded == fmt:  #374 (line in Coconut source)
        return expanded  #374 (line in Coconut source)
    return _coconut_tail_call_of(_expand_subs)(locale, expanded)  #374 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_expand_subs)  #369 (line in Coconut source)


def _format_re(locale: TimeLocale, fmt: str) -> (_coconut.typing.Tuple[str, T.List[str]]):  #377 (line in Coconut source)
    """A regular expression for fmt, and the specifier letter of each of its groups."""  #378 (line in Coconut source)
    res = _parse_res(locale)  #379 (line in Coconut source)
    pieces: T.List[(_coconut.typing.Tuple[str, _coconut.typing.Optional[str]])] = [_piece(m, res) for m in _re.finditer(r"%[-_0^#]?\d*E?.|\s+|[^%\s]+", _expand_subs(locale, fmt), _re.DOTALL)]  #380 (line in Coconut source)
    return ("".join((r for r, _ in pieces)), [c for _, c in pieces if c is not None])  #381 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_format_re)  #377 (line in Coconut source)


if TYPE_CHECKING:  #384 (line in Coconut source)
    def _piece(m: _re.Match[str], res: T.Dict[str, str]) -> (_coconut.typing.Tuple[str, _coconut.typing.Optional[str]]):  #384 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #384 (line in Coconut source)
else:  #384 (line in Coconut source)
    @_coconut_match_params('0 m, res', {"m": '_re.Match[str]', "res": 'T.Dict[str, str]', "return": '(_coconut.typing.Tuple[str, _coconut.typing.Optional[str]])'})  #384 (line in Coconut source)
    def _piece(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #384 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #384 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #384 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #384 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #384 (line in Coconut source)
        if TYPE_CHECKING:  #384 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #384 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #384 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #384 (line in Coconut source)
        if not _coconut_match_check_3:  #386 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #386 (line in Coconut source)
            _coconut_match_set_name_m = _coconut_sentinel  #386 (line in Coconut source)
            if TYPE_CHECKING:  #386 (line in Coconut source)
                m = _coconut_sentinel  #386 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("m" not in _coconut_match_kwargs):  #386 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_args[0]  #386 (line in Coconut source)
                if not _coconut_match_kwargs:  #386 (line in Coconut source)
                    _coconut_match_check_3 = True  #386 (line in Coconut source)
            if _coconut_match_check_3:  #386 (line in Coconut source)
                if _coconut_match_set_name_m is not _coconut_sentinel:  #386 (line in Coconut source)
                    m = _coconut_match_set_name_m  #386 (line in Coconut source)
            if _coconut_match_check_3 and not (m.group(0).isspace() or m.group(0) in ("%t", "%n")):  #386 (line in Coconut source)
                _coconut_match_check_3 = False  #386 (line in Coconut source)

            if _coconut_match_check_3:  #386 (line in Coconut source)

                    if TYPE_CHECKING:  #386 (line in Coconut source)
                        assert m.group(0).isspace() or m.group(0) in ("%t", "%n")  #386 (line in Coconut source)
                    return (r"\s*", None)  #386 (line in Coconut source)

        if not _coconut_match_check_3:  #387 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #387 (line in Coconut source)
            _coconut_match_set_name_m = _coconut_sentinel  #387 (line in Coconut source)
            if TYPE_CHECKING:  #387 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #387 (line in Coconut source)
                m = _coconut_sentinel  #387 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("m" not in _coconut_match_kwargs):  #387 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_args[0]  #387 (line in Coconut source)
                if not _coconut_match_kwargs:  #387 (line in Coconut source)
                    _coconut_match_check_3 = True  #387 (line in Coconut source)
            if _coconut_match_check_3:  #387 (line in Coconut source)
                if _coconut_match_set_name_m is not _coconut_sentinel:  #387 (line in Coconut source)
                    m = _coconut_match_set_name_m  #387 (line in Coconut source)
            if _coconut_match_check_3 and not (m.group(0) == "%%"):  #387 (line in Coconut source)
                _coconut_match_check_3 = False  #387 (line in Coconut source)

            if _coconut_match_check_3:  #387 (line in Coconut source)

                    if TYPE_CHECKING:  #387 (line in Coconut source)
                        assert m.group(0) == "%%"  #387 (line in Coconut source)
                    return ("%", None)  #387 (line in Coconut source)

        if not _coconut_match_check_3:  #388 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #388 (line in Coconut source)
            _coconut_match_set_name_m = _coconut_sentinel  #388 (line in Coconut source)
            _coconut_match_set_name_res = _coconut_sentinel  #388 (line in Coconut source)
            if TYPE_CHECKING:  #388 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #388 (line in Coconut source)
                m = _coconut_sentinel  #388 (line in Coconut source)
                res = _coconut_sentinel  #388 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("res" in _coconut_match_kwargs)):  #388 (line in Coconut source)
                _coconut_match_temp_37 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #388 (line in Coconut source)
                _coconut_match_temp_38 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("res")  #388 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_temp_37  #388 (line in Coconut source)
                _coconut_match_set_name_res = _coconut_match_temp_38  #388 (line in Coconut source)
                if not _coconut_match_kwargs:  #388 (line in Coconut source)
                    _coconut_match_check_3 = True  #388 (line in Coconut source)
            if _coconut_match_check_3:  #388 (line in Coconut source)
                if _coconut_match_set_name_m is not _coconut_sentinel:  #388 (line in Coconut source)
                    m = _coconut_match_set_name_m  #388 (line in Coconut source)
                if _coconut_match_set_name_res is not _coconut_sentinel:  #388 (line in Coconut source)
                    res = _coconut_match_set_name_res  #388 (line in Coconut source)
            if _coconut_match_check_3 and not (m.group(0).startswith("%") and m.group(0)[-1] in res):  #388 (line in Coconut source)
                _coconut_match_check_3 = False  #388 (line in Coconut source)

            if _coconut_match_check_3:  #388 (line in Coconut source)

                    if TYPE_CHECKING:  #388 (line in Coconut source)
                        assert m.group(0).startswith("%") and m.group(0)[-1] in res  #388 (line in Coconut source)
                    return (res[m.group(0)[-1]], m.group(0)[-1])  #388 (line in Coconut source)

        if not _coconut_match_check_3:  #389 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #389 (line in Coconut source)
            _coconut_match_set_name_m = _coconut_sentinel  #389 (line in Coconut source)
            if TYPE_CHECKING:  #389 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #389 (line in Coconut source)
                m = _coconut_sentinel  #389 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("m" not in _coconut_match_kwargs):  #389 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_args[0]  #389 (line in Coconut source)
                if not _coconut_match_kwargs:  #389 (line in Coconut source)
                    _coconut_match_check_3 = True  #389 (line in Coconut source)
            if _coconut_match_check_3:  #389 (line in Coconut source)
                if _coconut_match_set_name_m is not _coconut_sentinel:  #389 (line in Coconut source)
                    m = _coconut_match_set_name_m  #389 (line in Coconut source)
            if _coconut_match_check_3 and not (m.group(0).startswith("%")):  #389 (line in Coconut source)
                _coconut_match_check_3 = False  #389 (line in Coconut source)

            if _coconut_match_check_3:  #389 (line in Coconut source)

                    if TYPE_CHECKING:  #389 (line in Coconut source)
                        assert m.group(0).startswith("%")  #389 (line in Coconut source)
                    raise ValueError("parseTimeM: unknown specifier {_coconut_format_0!r}".format(_coconut_format_0=(m.group(0))))  #390 (line in Coconut source)

        if not _coconut_match_check_3:  #391 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #391 (line in Coconut source)
            _coconut_match_set_name_m = _coconut_sentinel  #391 (line in Coconut source)
            if TYPE_CHECKING:  #391 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #391 (line in Coconut source)
                m = _coconut_sentinel  #391 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("m" not in _coconut_match_kwargs):  #391 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_args[0]  #391 (line in Coconut source)
                if not _coconut_match_kwargs:  #391 (line in Coconut source)
                    _coconut_match_check_3 = True  #391 (line in Coconut source)
            if _coconut_match_check_3:  #391 (line in Coconut source)
                if _coconut_match_set_name_m is not _coconut_sentinel:  #391 (line in Coconut source)
                    m = _coconut_match_set_name_m  #391 (line in Coconut source)

            if _coconut_match_check_3:  #391 (line in Coconut source)

                    return (_re.escape(m.group(0)), None)  #391 (line in Coconut source)



        if _coconut_match_check_3 is False:  #384 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _piece:', _coconut_match_args)  #384 (line in Coconut source)




def _lookup(fields: T.Dict[str, str], *letters: str) -> _coconut.typing.Optional[str]:  #394 (line in Coconut source)
    """The text parsed for the first of letters that was parsed."""  #395 (line in Coconut source)
    return next((fields[c] for c in letters if c in fields), None)  #396 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_lookup)  #394 (line in Coconut source)


@_coconut_tco  #399 (line in Coconut source)
def _index_of(name: str, names: _coconut.typing.Iterable[str]) -> int:  #399 (line in Coconut source)
    return _coconut_tail_call_of([n.lower() for n in names].index)(name.lower())  #399 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_index_of)  #399 (line in Coconut source)


if TYPE_CHECKING:  #402 (line in Coconut source)
    @_coconut_tco  #402 (line in Coconut source)
    def _zone(fields: T.Dict[str, str], locale: TimeLocale) -> _coconut.typing.Optional[TimeZone]:  #402 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #402 (line in Coconut source)
else:  #402 (line in Coconut source)
    @_coconut_tco  #402 (line in Coconut source)
    @_coconut_match_params('0 fields, locale', {"fields": 'T.Dict[str, str]', "locale": 'TimeLocale', "return": '_coconut.typing.Optional[TimeZone]'})  #403 (line in Coconut source)
    def _zone(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #402 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #402 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #402 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #402 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #402 (line in Coconut source)
        if TYPE_CHECKING:  #402 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #402 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #402 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #402 (line in Coconut source)
        if not _coconut_match_check_4:  #404 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #404 (line in Coconut source)
            _coconut_match_set_name_fields = _coconut_sentinel  #404 (line in Coconut source)
            if TYPE_CHECKING:  #404 (line in Coconut source)
                fields = _coconut_sentinel  #404 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("fields" not in _coconut_match_kwargs):  #404 (line in Coconut source)
                _coconut_match_set_name_fields = _coconut_match_args[0]  #404 (line in Coconut source)
                if not _coconut_match_kwargs:  #404 (line in Coconut source)
                    _coconut_match_check_4 = True  #404 (line in Coconut source)
            if _coconut_match_check_4:  #404 (line in Coconut source)
                if _coconut_match_set_name_fields is not _coconut_sentinel:  #404 (line in Coconut source)
                    fields = _coconut_match_set_name_fields  #404 (line in Coconut source)
            if _coconut_match_check_4 and not ("z" in fields or ("Z" in fields and fields["Z"][0] in "+-")):  #404 (line in Coconut source)
                _coconut_match_check_4 = False  #404 (line in Coconut source)

            if _coconut_match_check_4:  #404 (line in Coconut source)

                    if TYPE_CHECKING:  #404 (line in Coconut source)
                        assert "z" in fields or ("Z" in fields and fields["Z"][0] in "+-")  #404 (line in Coconut source)
                    text = (fields.get("z") or fields["Z"]).replace(":", "")  #405 (line in Coconut source)
                    return _coconut_tail_call_of(minutesToTimeZone)((-1 if text[0] == "-" else 1) * (int(text[1:3]) * 60 + int(text[3:5])))  #406 (line in Coconut source)

        if not _coconut_match_check_4:  #407 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #407 (line in Coconut source)
            _coconut_match_set_name_fields = _coconut_sentinel  #407 (line in Coconut source)
            _coconut_match_set_name_locale = _coconut_sentinel  #407 (line in Coconut source)
            if TYPE_CHECKING:  #407 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #407 (line in Coconut source)
                fields = _coconut_sentinel  #407 (line in Coconut source)
                locale = _coconut_sentinel  #407 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("fields" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("locale" in _coconut_match_kwargs)):  #407 (line in Coconut source)
                _coconut_match_temp_39 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("fields")  #407 (line in Coconut source)
                _coconut_match_temp_40 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("locale")  #407 (line in Coconut source)
                _coconut_match_set_name_fields = _coconut_match_temp_39  #407 (line in Coconut source)
                _coconut_match_set_name_locale = _coconut_match_temp_40  #407 (line in Coconut source)
                if not _coconut_match_kwargs:  #407 (line in Coconut source)
                    _coconut_match_check_4 = True  #407 (line in Coconut source)
            if _coconut_match_check_4:  #407 (line in Coconut source)
                if _coconut_match_set_name_fields is not _coconut_sentinel:  #407 (line in Coconut source)
                    fields = _coconut_match_set_name_fields  #407 (line in Coconut source)
                if _coconut_match_set_name_locale is not _coconut_sentinel:  #407 (line in Coconut source)
                    locale = _coconut_match_set_name_locale  #407 (line in Coconut source)
            if _coconut_match_check_4 and not ("Z" in fields):  #407 (line in Coconut source)
                _coconut_match_check_4 = False  #407 (line in Coconut source)

            if _coconut_match_check_4:  #407 (line in Coconut source)

                    if TYPE_CHECKING:  #407 (line in Coconut source)
                        assert "Z" in fields  #407 (line in Coconut source)
                    name = fields["Z"]  #408 (line in Coconut source)
                    return utc if name.upper() in ("UTC", "Z") else next((tz for tz in locale.knownTimeZones if tz.timeZoneName == name), None)  #409 (line in Coconut source)

        if not _coconut_match_check_4:  #412 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #412 (line in Coconut source)
            if TYPE_CHECKING:  #412 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #412 (line in Coconut source)
            if _coconut_match_args_len == 2:  #412 (line in Coconut source)
                if not _coconut_match_kwargs:  #412 (line in Coconut source)
                    _coconut_match_check_4 = True  #412 (line in Coconut source)

            if _coconut_match_check_4:  #412 (line in Coconut source)

                    return None  #412 (line in Coconut source)



        if _coconut_match_check_4 is False:  #402 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _zone:', _coconut_match_args)  #402 (line in Coconut source)




if TYPE_CHECKING:  #415 (line in Coconut source)
    def _year(fields: T.Dict[str, str]) -> int:  #415 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #415 (line in Coconut source)
else:  #415 (line in Coconut source)
    @_coconut_match_params('0 fields', {"fields": 'T.Dict[str, str]', "return": 'int'})  #415 (line in Coconut source)
    def _year(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #415 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #415 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #415 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #415 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #415 (line in Coconut source)
        if TYPE_CHECKING:  #415 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #415 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #415 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #415 (line in Coconut source)
        if not _coconut_match_check_5:  #417 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #417 (line in Coconut source)
            _coconut_match_set_name_fields = _coconut_sentinel  #417 (line in Coconut source)
            if TYPE_CHECKING:  #417 (line in Coconut source)
                fields = _coconut_sentinel  #417 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("fields" in _coconut_match_kwargs)):  #417 (line in Coconut source)
                _coconut_match_temp_41 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("fields")  #417 (line in Coconut source)
                _coconut_match_set_name_fields = _coconut_match_temp_41  #417 (line in Coconut source)
                if not _coconut_match_kwargs:  #417 (line in Coconut source)
                    _coconut_match_check_5 = True  #417 (line in Coconut source)
            if _coconut_match_check_5:  #417 (line in Coconut source)
                if _coconut_match_set_name_fields is not _coconut_sentinel:  #417 (line in Coconut source)
                    fields = _coconut_match_set_name_fields  #417 (line in Coconut source)
            if _coconut_match_check_5 and not ("Y" in fields):  #417 (line in Coconut source)
                _coconut_match_check_5 = False  #417 (line in Coconut source)

            if _coconut_match_check_5:  #417 (line in Coconut source)

                    if TYPE_CHECKING:  #417 (line in Coconut source)
                        assert "Y" in fields  #417 (line in Coconut source)
                    return int(fields["Y"])  #417 (line in Coconut source)

        if not _coconut_match_check_5:  #418 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #418 (line in Coconut source)
            _coconut_match_set_name_fields = _coconut_sentinel  #418 (line in Coconut source)
            if TYPE_CHECKING:  #418 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #418 (line in Coconut source)
                fields = _coconut_sentinel  #418 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("fields" in _coconut_match_kwargs)):  #418 (line in Coconut source)
                _coconut_match_temp_42 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("fields")  #418 (line in Coconut source)
                _coconut_match_set_name_fields = _coconut_match_temp_42  #418 (line in Coconut source)
                if not _coconut_match_kwargs:  #418 (line in Coconut source)
                    _coconut_match_check_5 = True  #418 (line in Coconut source)
            if _coconut_match_check_5:  #418 (line in Coconut source)
                if _coconut_match_set_name_fields is not _coconut_sentinel:  #418 (line in Coconut source)
                    fields = _coconut_match_set_name_fields  #418 (line in Coconut source)
            if _coconut_match_check_5 and not ("y" in fields):  #418 (line in Coconut source)
                _coconut_match_check_5 = False  #418 (line in Coconut source)

            if _coconut_match_check_5:  #418 (line in Coconut source)

                    if TYPE_CHECKING:  #418 (line in Coconut source)
                        assert "y" in fields  #418 (line in Coconut source)
                    return int(fields.get("C", "19" if int(fields["y"]) >= 69 else "20")) * 100 + int(fields["y"])  #418 (line in Coconut source)

        if not _coconut_match_check_5:  #421 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #421 (line in Coconut source)
            _coconut_match_set_name_fields = _coconut_sentinel  #421 (line in Coconut source)
            if TYPE_CHECKING:  #421 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #421 (line in Coconut source)
                fields = _coconut_sentinel  #421 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("fields" in _coconut_match_kwargs)):  #421 (line in Coconut source)
                _coconut_match_temp_43 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("fields")  #421 (line in Coconut source)
                _coconut_match_set_name_fields = _coconut_match_temp_43  #421 (line in Coconut source)
                if not _coconut_match_kwargs:  #421 (line in Coconut source)
                    _coconut_match_check_5 = True  #421 (line in Coconut source)
            if _coconut_match_check_5:  #421 (line in Coconut source)
                if _coconut_match_set_name_fields is not _coconut_sentinel:  #421 (line in Coconut source)
                    fields = _coconut_match_set_name_fields  #421 (line in Coconut source)
            if _coconut_match_check_5 and not ("C" in fields):  #421 (line in Coconut source)
                _coconut_match_check_5 = False  #421 (line in Coconut source)

            if _coconut_match_check_5:  #421 (line in Coconut source)

                    if TYPE_CHECKING:  #421 (line in Coconut source)
                        assert "C" in fields  #421 (line in Coconut source)
                    return int(fields["C"]) * 100  #421 (line in Coconut source)

        if not _coconut_match_check_5:  #422 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #422 (line in Coconut source)
            if TYPE_CHECKING:  #422 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #422 (line in Coconut source)
            if _coconut_match_args_len == 1:  #422 (line in Coconut source)
                if not _coconut_match_kwargs:  #422 (line in Coconut source)
                    _coconut_match_check_5 = True  #422 (line in Coconut source)

            if _coconut_match_check_5:  #422 (line in Coconut source)

                    return 1970  #422 (line in Coconut source)



        if _coconut_match_check_5 is False:  #415 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _year:', _coconut_match_args)  #415 (line in Coconut source)




if TYPE_CHECKING:  #425 (line in Coconut source)
    @_coconut_tco  #425 (line in Coconut source)
    def _day(fields: T.Dict[str, str], locale: TimeLocale) -> Maybe:  #425 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #425 (line in Coconut source)
else:  #425 (line in Coconut source)
    @_coconut_tco  #425 (line in Coconut source)
    @_coconut_match_params('0 fields, locale', {"fields": 'T.Dict[str, str]', "locale": 'TimeLocale', "return": 'Maybe'})  #426 (line in Coconut source)
    def _day(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #425 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #425 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #425 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #425 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #425 (line in Coconut source)
        if TYPE_CHECKING:  #425 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #425 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #425 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #425 (line in Coconut source)
        if not _coconut_match_check_6:  #427 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #427 (line in Coconut source)
            _coconut_match_set_name_fields = _coconut_sentinel  #427 (line in Coconut source)
            if TYPE_CHECKING:  #427 (line in Coconut source)
                fields = _coconut_sentinel  #427 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("fields" not in _coconut_match_kwargs):  #427 (line in Coconut source)
                _coconut_match_set_name_fields = _coconut_match_args[0]  #427 (line in Coconut source)
                if not _coconut_match_kwargs:  #427 (line in Coconut source)
                    _coconut_match_check_6 = True  #427 (line in Coconut source)
            if _coconut_match_check_6:  #427 (line in Coconut source)
                if _coconut_match_set_name_fields is not _coconut_sentinel:  #427 (line in Coconut source)
                    fields = _coconut_match_set_name_fields  #427 (line in Coconut source)
            if _coconut_match_check_6 and not ("G" in fields or "V" in fields):  #427 (line in Coconut source)
                _coconut_match_check_6 = False  #427 (line in Coconut source)

            if _coconut_match_check_6:  #427 (line in Coconut source)

                    if TYPE_CHECKING:  #427 (line in Coconut source)
                        assert "G" in fields or "V" in fields  #427 (line in Coconut source)
                    year = (int(fields["G"]) if "G" in fields else int(fields.get("f", "19" if int(fields.get("g", "70")) >= 69 else "20")) * 100 + int(fields.get("g", "70")))  #428 (line in Coconut source)
                    return _coconut_tail_call_of(Just)(fromWeekDate(year, int(fields.get("V", "1")), int(fields.get("u", "1"))))  #434 (line in Coconut source)

        if not _coconut_match_check_6:  #435 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #435 (line in Coconut source)
            _coconut_match_set_name_fields = _coconut_sentinel  #435 (line in Coconut source)
            if TYPE_CHECKING:  #435 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #435 (line in Coconut source)
                fields = _coconut_sentinel  #435 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("fields" not in _coconut_match_kwargs):  #435 (line in Coconut source)
                _coconut_match_set_name_fields = _coconut_match_args[0]  #435 (line in Coconut source)
                if not _coconut_match_kwargs:  #435 (line in Coconut source)
                    _coconut_match_check_6 = True  #435 (line in Coconut source)
            if _coconut_match_check_6:  #435 (line in Coconut source)
                if _coconut_match_set_name_fields is not _coconut_sentinel:  #435 (line in Coconut source)
                    fields = _coconut_match_set_name_fields  #435 (line in Coconut source)
            if _coconut_match_check_6 and not ("j" in fields):  #435 (line in Coconut source)
                _coconut_match_check_6 = False  #435 (line in Coconut source)

            if _coconut_match_check_6:  #435 (line in Coconut source)

                    if TYPE_CHECKING:  #435 (line in Coconut source)
                        assert "j" in fields  #435 (line in Coconut source)
                    return _coconut_tail_call_of(fromOrdinalDateValid)(_year(fields), int(fields["j"]))  #435 (line in Coconut source)

        if not _coconut_match_check_6:  #436 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #436 (line in Coconut source)
            _coconut_match_set_name_fields = _coconut_sentinel  #436 (line in Coconut source)
            _coconut_match_set_name_locale = _coconut_sentinel  #436 (line in Coconut source)
            if TYPE_CHECKING:  #436 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #436 (line in Coconut source)
                fields = _coconut_sentinel  #436 (line in Coconut source)
                locale = _coconut_sentinel  #436 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("fields" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("locale" in _coconut_match_kwargs)):  #436 (line in Coconut source)
                _coconut_match_temp_44 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("fields")  #436 (line in Coconut source)
                _coconut_match_temp_45 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("locale")  #436 (line in Coconut source)
                _coconut_match_set_name_fields = _coconut_match_temp_44  #436 (line in Coconut source)
                _coconut_match_set_name_locale = _coconut_match_temp_45  #436 (line in Coconut source)
                if not _coconut_match_kwargs:  #436 (line in Coconut source)
                    _coconut_match_check_6 = True  #436 (line in Coconut source)
            if _coconut_match_check_6:  #436 (line in Coconut source)
                if _coconut_match_set_name_fields is not _coconut_sentinel:  #436 (line in Coconut source)
                    fields = _coconut_match_set_name_fields  #436 (line in Coconut source)
                if _coconut_match_set_name_locale is not _coconut_sentinel:  #436 (line in Coconut source)
                    locale = _coconut_match_set_name_locale  #436 (line in Coconut source)

            if _coconut_match_check_6:  #436 (line in Coconut source)

                    month = (_index_of(fields["B"], [n for n, _ in locale.months]) + 1 if "B" in fields else _index_of(_lookup(fields, "b", "h") or "", [a for _, a in locale.months]) + 1 if "b" in fields or "h" in fields else int(fields.get("m", "1")))  #437 (line in Coconut source)
                    return _coconut_tail_call_of(fromGregorianValid)(_year(fields), month, int(_lookup(fields, "d", "e") or "1"))  #444 (line in Coconut source)



        if _coconut_match_check_6 is False:  #425 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _day:', _coconut_match_args)  #425 (line in Coconut source)




def _seconds(fields: T.Dict[str, str]) -> _Fraction:  #447 (line in Coconut source)
    _coconut_where_digits_0 = fields["q"] if "q" in fields else fields.get("Q", "").lstrip(".")  #449 (line in Coconut source)
    _coconut_where_fraction_0 = _Fraction(int(_coconut_where_digits_0[:12].ljust(12, "0")), _PICO) if _coconut_where_digits_0 else _Fraction(0)  #450 (line in Coconut source)


    return _Fraction(int(fields.get("S", "0"))) + _coconut_where_fraction_0  #448 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_seconds)  #447 (line in Coconut source)


if TYPE_CHECKING:  #453 (line in Coconut source)
    @_coconut_tco  #453 (line in Coconut source)
    def _time_of_day(fields: T.Dict[str, str], locale: TimeLocale) -> Maybe:  #453 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #453 (line in Coconut source)
else:  #453 (line in Coconut source)
    @_coconut_tco  #453 (line in Coconut source)
    @_coconut_match_params('0 fields, locale', {"fields": 'T.Dict[str, str]', "locale": 'TimeLocale', "return": 'Maybe'})  #454 (line in Coconut source)
    def _time_of_day(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #453 (line in Coconut source)

        _coconut_match_check_7 = False  # type: _coconut.bool  #453 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #453 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #453 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #453 (line in Coconut source)
        if TYPE_CHECKING:  #453 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #453 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #453 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #453 (line in Coconut source)
        if not _coconut_match_check_7:  #455 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #455 (line in Coconut source)
            _coconut_match_set_name_fields = _coconut_sentinel  #455 (line in Coconut source)
            _coconut_match_set_name_locale = _coconut_sentinel  #455 (line in Coconut source)
            if TYPE_CHECKING:  #455 (line in Coconut source)
                fields = _coconut_sentinel  #455 (line in Coconut source)
                locale = _coconut_sentinel  #455 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("fields" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("locale" in _coconut_match_kwargs)):  #455 (line in Coconut source)
                _coconut_match_temp_46 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("fields")  #455 (line in Coconut source)
                _coconut_match_temp_47 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("locale")  #455 (line in Coconut source)
                _coconut_match_set_name_fields = _coconut_match_temp_46  #455 (line in Coconut source)
                _coconut_match_set_name_locale = _coconut_match_temp_47  #455 (line in Coconut source)
                if not _coconut_match_kwargs:  #455 (line in Coconut source)
                    _coconut_match_check_7 = True  #455 (line in Coconut source)
            if _coconut_match_check_7:  #455 (line in Coconut source)
                if _coconut_match_set_name_fields is not _coconut_sentinel:  #455 (line in Coconut source)
                    fields = _coconut_match_set_name_fields  #455 (line in Coconut source)
                if _coconut_match_set_name_locale is not _coconut_sentinel:  #455 (line in Coconut source)
                    locale = _coconut_match_set_name_locale  #455 (line in Coconut source)
            if _coconut_match_check_7 and not ("p" in fields or "P" in fields):  #455 (line in Coconut source)
                _coconut_match_check_7 = False  #455 (line in Coconut source)

            if _coconut_match_check_7:  #455 (line in Coconut source)

                    if TYPE_CHECKING:  #455 (line in Coconut source)
                        assert "p" in fields or "P" in fields  #455 (line in Coconut source)
                    pm = _index_of(_lookup(fields, "p", "P") or "", locale.amPm) == 1  #456 (line in Coconut source)
                    hour12 = int(_lookup(fields, "I", "l", "H", "k") or "12")  #457 (line in Coconut source)
                    if 1 <= hour12 <= 12:  #458 (line in Coconut source)
                        return _coconut_tail_call_of(_valid_time_of_day)(hour12 % 12 + (12 if pm else 0), int(fields.get("M", "0")), _seconds(fields))  #458 (line in Coconut source)
                    return nothing  #458 (line in Coconut source)

        if not _coconut_match_check_7:  #461 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #461 (line in Coconut source)
            _coconut_match_set_name_fields = _coconut_sentinel  #461 (line in Coconut source)
            if TYPE_CHECKING:  #461 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #461 (line in Coconut source)
                fields = _coconut_sentinel  #461 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("fields" not in _coconut_match_kwargs):  #461 (line in Coconut source)
                _coconut_match_set_name_fields = _coconut_match_args[0]  #461 (line in Coconut source)
                if not _coconut_match_kwargs:  #461 (line in Coconut source)
                    _coconut_match_check_7 = True  #461 (line in Coconut source)
            if _coconut_match_check_7:  #461 (line in Coconut source)
                if _coconut_match_set_name_fields is not _coconut_sentinel:  #461 (line in Coconut source)
                    fields = _coconut_match_set_name_fields  #461 (line in Coconut source)

            if _coconut_match_check_7:  #461 (line in Coconut source)

                    return _coconut_tail_call_of(_valid_time_of_day)(int(_lookup(fields, "H", "k", "I", "l") or "0"), int(fields.get("M", "0")), _seconds(fields))  #461 (line in Coconut source)



        if _coconut_match_check_7 is False:  #453 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _time_of_day:', _coconut_match_args)  #453 (line in Coconut source)




@_coconut_tco  #466 (line in Coconut source)
def _valid_time_of_day(h: int, m: int, s: _Fraction) -> Maybe:  #466 (line in Coconut source)
    if 0 <= h <= 23 and 0 <= m <= 59 and 0 <= s < 61:  #467 (line in Coconut source)
        return _coconut_tail_call_of(Just)(TimeOfDay(h, m, s if s.denominator != 1 else int(s)))  #467 (line in Coconut source)
    return nothing  #467 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_valid_time_of_day)  #466 (line in Coconut source)


@_coconut_tco  #472 (line in Coconut source)
def _local_time(fields: T.Dict[str, str], locale: TimeLocale) -> Maybe:  #472 (line in Coconut source)
    return _coconut_tail_call_of((bind))(_day(fields, locale), (lambda day: (fmap)(_coconut_partial(LocalTime, day), _time_of_day(fields, locale))))  #473 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_local_time)  #472 (line in Coconut source)


if TYPE_CHECKING:  #476 (line in Coconut source)
    @_coconut_tco  #476 (line in Coconut source)
    def _build(tp: T.Any, fields: T.Dict[str, str], locale: TimeLocale) -> Maybe:  #476 (line in Coconut source)
        """The value of type tp that the parsed fields describe, or Nothing."""  #476 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #476 (line in Coconut source)
else:  #476 (line in Coconut source)
    @_coconut_tco  #476 (line in Coconut source)
    @_coconut_match_params('0 tp, fields, locale', {"tp": 'T.Any', "fields": 'T.Dict[str, str]', "locale": 'TimeLocale', "return": 'Maybe'})  #477 (line in Coconut source)
    def _build(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #476 (line in Coconut source)
        """The value of type tp that the parsed fields describe, or Nothing."""  #476 (line in Coconut source)

        _coconut_match_check_8 = False  # type: _coconut.bool  #476 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #476 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #476 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #476 (line in Coconut source)
        if TYPE_CHECKING:  #476 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #476 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #476 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #476 (line in Coconut source)
        if not _coconut_match_check_8:  #479 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #479 (line in Coconut source)
            _coconut_match_set_name_fields = _coconut_sentinel  #479 (line in Coconut source)
            _coconut_match_set_name_locale = _coconut_sentinel  #479 (line in Coconut source)
            if TYPE_CHECKING:  #479 (line in Coconut source)
                fields = _coconut_sentinel  #479 (line in Coconut source)
                locale = _coconut_sentinel  #479 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("fields" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("locale" in _coconut_match_kwargs)):  #479 (line in Coconut source)
                if _coconut_match_args[0] == Day:  #479 (line in Coconut source)
                    _coconut_match_temp_48 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("fields")  #479 (line in Coconut source)
                    _coconut_match_temp_49 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("locale")  #479 (line in Coconut source)
                    _coconut_match_set_name_fields = _coconut_match_temp_48  #479 (line in Coconut source)
                    _coconut_match_set_name_locale = _coconut_match_temp_49  #479 (line in Coconut source)
                    if not _coconut_match_kwargs:  #479 (line in Coconut source)
                        _coconut_match_check_8 = True  #479 (line in Coconut source)
            if _coconut_match_check_8:  #479 (line in Coconut source)
                if _coconut_match_set_name_fields is not _coconut_sentinel:  #479 (line in Coconut source)
                    fields = _coconut_match_set_name_fields  #479 (line in Coconut source)
                if _coconut_match_set_name_locale is not _coconut_sentinel:  #479 (line in Coconut source)
                    locale = _coconut_match_set_name_locale  #479 (line in Coconut source)

            if _coconut_match_check_8:  #479 (line in Coconut source)

                    return _coconut_tail_call_of(_day)(fields, locale)  #479 (line in Coconut source)

        if not _coconut_match_check_8:  #480 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #480 (line in Coconut source)
            _coconut_match_set_name_fields = _coconut_sentinel  #480 (line in Coconut source)
            _coconut_match_set_name_locale = _coconut_sentinel  #480 (line in Coconut source)
            if TYPE_CHECKING:  #480 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #480 (line in Coconut source)
                fields = _coconut_sentinel  #480 (line in Coconut source)
                locale = _coconut_sentinel  #480 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("fields" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("locale" in _coconut_match_kwargs)):  #480 (line in Coconut source)
                if _coconut_match_args[0] == TimeOfDay:  #480 (line in Coconut source)
                    _coconut_match_temp_50 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("fields")  #480 (line in Coconut source)
                    _coconut_match_temp_51 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("locale")  #480 (line in Coconut source)
                    _coconut_match_set_name_fields = _coconut_match_temp_50  #480 (line in Coconut source)
                    _coconut_match_set_name_locale = _coconut_match_temp_51  #480 (line in Coconut source)
                    if not _coconut_match_kwargs:  #480 (line in Coconut source)
                        _coconut_match_check_8 = True  #480 (line in Coconut source)
            if _coconut_match_check_8:  #480 (line in Coconut source)
                if _coconut_match_set_name_fields is not _coconut_sentinel:  #480 (line in Coconut source)
                    fields = _coconut_match_set_name_fields  #480 (line in Coconut source)
                if _coconut_match_set_name_locale is not _coconut_sentinel:  #480 (line in Coconut source)
                    locale = _coconut_match_set_name_locale  #480 (line in Coconut source)

            if _coconut_match_check_8:  #480 (line in Coconut source)

                    return _coconut_tail_call_of(_time_of_day)(fields, locale)  #480 (line in Coconut source)

        if not _coconut_match_check_8:  #481 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #481 (line in Coconut source)
            _coconut_match_set_name_fields = _coconut_sentinel  #481 (line in Coconut source)
            _coconut_match_set_name_locale = _coconut_sentinel  #481 (line in Coconut source)
            if TYPE_CHECKING:  #481 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #481 (line in Coconut source)
                fields = _coconut_sentinel  #481 (line in Coconut source)
                locale = _coconut_sentinel  #481 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("fields" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("locale" in _coconut_match_kwargs)):  #481 (line in Coconut source)
                if _coconut_match_args[0] == LocalTime:  #481 (line in Coconut source)
                    _coconut_match_temp_52 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("fields")  #481 (line in Coconut source)
                    _coconut_match_temp_53 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("locale")  #481 (line in Coconut source)
                    _coconut_match_set_name_fields = _coconut_match_temp_52  #481 (line in Coconut source)
                    _coconut_match_set_name_locale = _coconut_match_temp_53  #481 (line in Coconut source)
                    if not _coconut_match_kwargs:  #481 (line in Coconut source)
                        _coconut_match_check_8 = True  #481 (line in Coconut source)
            if _coconut_match_check_8:  #481 (line in Coconut source)
                if _coconut_match_set_name_fields is not _coconut_sentinel:  #481 (line in Coconut source)
                    fields = _coconut_match_set_name_fields  #481 (line in Coconut source)
                if _coconut_match_set_name_locale is not _coconut_sentinel:  #481 (line in Coconut source)
                    locale = _coconut_match_set_name_locale  #481 (line in Coconut source)

            if _coconut_match_check_8:  #481 (line in Coconut source)

                    return _coconut_tail_call_of(_local_time)(fields, locale)  #481 (line in Coconut source)

        if not _coconut_match_check_8:  #482 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #482 (line in Coconut source)
            _coconut_match_set_name_fields = _coconut_sentinel  #482 (line in Coconut source)
            _coconut_match_set_name_locale = _coconut_sentinel  #482 (line in Coconut source)
            if TYPE_CHECKING:  #482 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #482 (line in Coconut source)
                fields = _coconut_sentinel  #482 (line in Coconut source)
                locale = _coconut_sentinel  #482 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("fields" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("locale" in _coconut_match_kwargs)):  #482 (line in Coconut source)
                if _coconut_match_args[0] == TimeZone:  #482 (line in Coconut source)
                    _coconut_match_temp_54 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("fields")  #482 (line in Coconut source)
                    _coconut_match_temp_55 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("locale")  #482 (line in Coconut source)
                    _coconut_match_set_name_fields = _coconut_match_temp_54  #482 (line in Coconut source)
                    _coconut_match_set_name_locale = _coconut_match_temp_55  #482 (line in Coconut source)
                    if not _coconut_match_kwargs:  #482 (line in Coconut source)
                        _coconut_match_check_8 = True  #482 (line in Coconut source)
            if _coconut_match_check_8:  #482 (line in Coconut source)
                if _coconut_match_set_name_fields is not _coconut_sentinel:  #482 (line in Coconut source)
                    fields = _coconut_match_set_name_fields  #482 (line in Coconut source)
                if _coconut_match_set_name_locale is not _coconut_sentinel:  #482 (line in Coconut source)
                    locale = _coconut_match_set_name_locale  #482 (line in Coconut source)

            if _coconut_match_check_8:  #482 (line in Coconut source)

                    zone = _zone(fields, locale)  #483 (line in Coconut source)
                    if zone is not None:  #484 (line in Coconut source)
                        return _coconut_tail_call_of(Just)(zone)  #484 (line in Coconut source)
                    return nothing  #484 (line in Coconut source)

        if not _coconut_match_check_8:  #485 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #485 (line in Coconut source)
            _coconut_match_set_name_fields = _coconut_sentinel  #485 (line in Coconut source)
            _coconut_match_set_name_locale = _coconut_sentinel  #485 (line in Coconut source)
            if TYPE_CHECKING:  #485 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #485 (line in Coconut source)
                fields = _coconut_sentinel  #485 (line in Coconut source)
                locale = _coconut_sentinel  #485 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("fields" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("locale" in _coconut_match_kwargs)):  #485 (line in Coconut source)
                if _coconut_match_args[0] == UTCTime:  #485 (line in Coconut source)
                    _coconut_match_temp_56 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("fields")  #485 (line in Coconut source)
                    _coconut_match_temp_57 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("locale")  #485 (line in Coconut source)
                    _coconut_match_set_name_fields = _coconut_match_temp_56  #485 (line in Coconut source)
                    _coconut_match_set_name_locale = _coconut_match_temp_57  #485 (line in Coconut source)
                    if not _coconut_match_kwargs:  #485 (line in Coconut source)
                        _coconut_match_check_8 = True  #485 (line in Coconut source)
            if _coconut_match_check_8:  #485 (line in Coconut source)
                if _coconut_match_set_name_fields is not _coconut_sentinel:  #485 (line in Coconut source)
                    fields = _coconut_match_set_name_fields  #485 (line in Coconut source)
                if _coconut_match_set_name_locale is not _coconut_sentinel:  #485 (line in Coconut source)
                    locale = _coconut_match_set_name_locale  #485 (line in Coconut source)

            if _coconut_match_check_8:  #485 (line in Coconut source)

                    if "s" in fields:  #485 (line in Coconut source)
                        return _coconut_tail_call_of(Just)(posixSecondsToUTCTime(int(fields["s"]) + _seconds({"Q": fields["Q"]} if "Q" in fields else {})))  #485 (line in Coconut source)
                    return (fmap)(lambda zt: localTimeToUTC(zt.zonedTimeZone, zt.zonedTimeToLocalTime), _build(ZonedTime, fields, locale))  #485 (line in Coconut source)

        if not _coconut_match_check_8:  #493 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #493 (line in Coconut source)
            _coconut_match_set_name_fields = _coconut_sentinel  #493 (line in Coconut source)
            _coconut_match_set_name_locale = _coconut_sentinel  #493 (line in Coconut source)
            if TYPE_CHECKING:  #493 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #493 (line in Coconut source)
                fields = _coconut_sentinel  #493 (line in Coconut source)
                locale = _coconut_sentinel  #493 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("fields" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("locale" in _coconut_match_kwargs)):  #493 (line in Coconut source)
                if _coconut_match_args[0] == ZonedTime:  #493 (line in Coconut source)
                    _coconut_match_temp_58 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("fields")  #493 (line in Coconut source)
                    _coconut_match_temp_59 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("locale")  #493 (line in Coconut source)
                    _coconut_match_set_name_fields = _coconut_match_temp_58  #493 (line in Coconut source)
                    _coconut_match_set_name_locale = _coconut_match_temp_59  #493 (line in Coconut source)
                    if not _coconut_match_kwargs:  #493 (line in Coconut source)
                        _coconut_match_check_8 = True  #493 (line in Coconut source)
            if _coconut_match_check_8:  #493 (line in Coconut source)
                if _coconut_match_set_name_fields is not _coconut_sentinel:  #493 (line in Coconut source)
                    fields = _coconut_match_set_name_fields  #493 (line in Coconut source)
                if _coconut_match_set_name_locale is not _coconut_sentinel:  #493 (line in Coconut source)
                    locale = _coconut_match_set_name_locale  #493 (line in Coconut source)

            if _coconut_match_check_8:  #493 (line in Coconut source)

                    zone = _zone(fields, locale)  #494 (line in Coconut source)
                    return nothing if zone is None and ("Z" in fields or "z" in fields) else (fmap)(lambda lt: ZonedTime(lt, zone or utc), _local_time(fields, locale))  #495 (line in Coconut source)

        if not _coconut_match_check_8:  #498 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #498 (line in Coconut source)
            _coconut_match_set_name_tp = _coconut_sentinel  #498 (line in Coconut source)
            if TYPE_CHECKING:  #498 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #498 (line in Coconut source)
                tp = _coconut_sentinel  #498 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("tp" not in _coconut_match_kwargs):  #498 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_args[0]  #498 (line in Coconut source)
                if not _coconut_match_kwargs:  #498 (line in Coconut source)
                    _coconut_match_check_8 = True  #498 (line in Coconut source)
            if _coconut_match_check_8:  #498 (line in Coconut source)
                if _coconut_match_set_name_tp is not _coconut_sentinel:  #498 (line in Coconut source)
                    tp = _coconut_match_set_name_tp  #498 (line in Coconut source)

            if _coconut_match_check_8:  #498 (line in Coconut source)

                    raise TypeError("parseTimeM: can't parse a {_coconut_format_0!r}".format(_coconut_format_0=(tp)))  #499 (line in Coconut source)



        if _coconut_match_check_8 is False:  #476 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _build:', _coconut_match_args)  #476 (line in Coconut source)




@_coconut_tco  #502 (line in Coconut source)
def _fields(accept_ws: bool, locale: TimeLocale, fmt: str, s: str) -> Maybe[T.Dict[str, str]]:  #502 (line in Coconut source)
    """The text that each specifier in fmt parsed."""  #503 (line in Coconut source)
    regex, letters = _format_re(locale, fmt)  #504 (line in Coconut source)
    found = _re.fullmatch((r"\s*" if accept_ws else "") + regex + (r"\s*" if accept_ws else ""), s, _re.IGNORECASE)  #505 (line in Coconut source)
    if found is not None:  #506 (line in Coconut source)
        return _coconut_tail_call_of(Just)({c: text.strip() for c, text in zip(letters, found.groups())})  #506 (line in Coconut source)
    return nothing  #506 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fields)  #502 (line in Coconut source)


@_coconut_tco  #509 (line in Coconut source)
def _parse(tp: T.Any, accept_ws: bool, locale: TimeLocale, pairs: _coconut.typing.Iterable[(_coconut.typing.Tuple[str, str])]) -> Maybe:  #509 (line in Coconut source)
    """What all the formats and the strings they parse describe together."""  #510 (line in Coconut source)
    return _coconut_tail_call_of((bind))(_coconut_lambda_partial(traverse, lambda pair: _fields(accept_ws, locale, *pair))(list(pairs)), (lambda found: _build(unalias(tp), dict(flatten((fields.items() for fields in found))), locale)))  #511 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse)  #509 (line in Coconut source)


@_coconut_tco  #516 (line in Coconut source)
def parseTimeM(tp: T.Any, accept_ws: bool, locale: TimeLocale, fmt: str, s: str) -> T.Any:  #516 (line in Coconut source)
    """
    parseTimeM :: (MonadFail m, ParseTime t) => Bool -> TimeLocale -> String -> String -> m t
    -- parses s with fmt as a tp (Day, TimeOfDay, LocalTime, TimeZone,
    --  ZonedTime, or UTCTime), giving pure(value) or fail(message); with
    --  accept_ws, s can have leading and trailing whitespace
    """  #522 (line in Coconut source)
    result = _parse(tp, accept_ws, locale, [(fmt, s),])  #523 (line in Coconut source)
    if (isinstance)(result, Just):  #524 (line in Coconut source)
        return _coconut_tail_call_of(pure)(result.x)  #524 (line in Coconut source)
    return _coconut_tail_call_of(fail)("parseTimeM: no parse of {_coconut_format_0!r}".format(_coconut_format_0=(s)))  #524 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseTimeM)  #516 (line in Coconut source)


@_coconut_tco  #527 (line in Coconut source)
def parseTimeOrError(tp: T.Any, accept_ws: bool, locale: TimeLocale, fmt: str, s: str) -> T.Any:  #527 (line in Coconut source)
    """
    parseTimeOrError :: ParseTime t => Bool -> TimeLocale -> String -> String -> t
    -- parseTimeM, raising ValueError when s doesn't parse
    """  #531 (line in Coconut source)
    result = _parse(tp, accept_ws, locale, [(fmt, s),])  #532 (line in Coconut source)
    if (isinstance)(result, Just):  #533 (line in Coconut source)
        return result.x  #533 (line in Coconut source)
    return _coconut_tail_call_of(_no_parse)(s)  #533 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseTimeOrError)  #527 (line in Coconut source)


def _no_parse(s: str) -> T.NoReturn:  #536 (line in Coconut source)
    raise ValueError("parseTimeOrError: no parse of {_coconut_format_0!r}".format(_coconut_format_0=(s)))  #537 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_no_parse)  #536 (line in Coconut source)


@_coconut_tco  #540 (line in Coconut source)
def parseTimeMultipleM(tp: T.Any, accept_ws: bool, locale: TimeLocale, pairs: _coconut.typing.Iterable[(_coconut.typing.Tuple[str, str])]) -> T.Any:  #540 (line in Coconut source)
    """
    parseTimeMultipleM :: (MonadFail m, ParseTime t) => Bool -> TimeLocale -> [(String, String)] -> m t
    -- parses several (format, input) pairs that each give part of the time
    """  #544 (line in Coconut source)
    result = _parse(tp, accept_ws, locale, pairs)  #545 (line in Coconut source)
    if (isinstance)(result, Just):  #546 (line in Coconut source)
        return _coconut_tail_call_of(pure)(result.x)  #546 (line in Coconut source)
    return _coconut_tail_call_of(fail)("parseTimeMultipleM: no parse")  #546 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseTimeMultipleM)  #540 (line in Coconut source)


def readSTime(tp: T.Any, accept_ws: bool, locale: TimeLocale, fmt: str, s: str) -> T.List[(_coconut.typing.Tuple[T.Any, str])]:  #549 (line in Coconut source)
    """
    readSTime :: ParseTime t => Bool -> TimeLocale -> String -> ReadS t
    -- parses the start of s (with leading whitespace, if accept_ws), giving
    --  each result with what's left
    """  #554 (line in Coconut source)
    start = len(s) - len(s.lstrip()) if accept_ws else 0  #555 (line in Coconut source)
    results = [(_parse(tp, False, locale, [(fmt, s[start:end]),]), s[end:]) for end in range(start, len(s) + 1)]  #556 (line in Coconut source)
    return [(r.x, rest) for r, rest in results if (isinstance)(r, Just)]  #557 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readSTime)  #549 (line in Coconut source)


@_coconut_tco  #560 (line in Coconut source)
def readPTime(tp: T.Any, accept_ws: bool, locale: TimeLocale, fmt: str) -> ReadP:  #560 (line in Coconut source)
    """
    readPTime :: ParseTime t => Bool -> TimeLocale -> String -> ReadP t
    """  #563 (line in Coconut source)
    return _coconut_tail_call_of(readS_to_P)(_coconut_partial(readSTime, tp, accept_ws, locale, fmt))  #564 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readPTime)  #560 (line in Coconut source)


def iso8601DateFormat(time_format: Maybe[str]) -> str:  #567 (line in Coconut source)
    """
    iso8601DateFormat :: Maybe String -> String
    -- %Y-%m-%d, and T and time_format if there is one
    """  #571 (line in Coconut source)
    return "%Y-%m-%d" + maybe("", (_coconut_left_section(_coconut.operator.add, "T")), time_format)  #572 (line in Coconut source)


#: rfc822DateFormat :: String
if not TYPE_CHECKING: _coconut_lazy_annotate_def(iso8601DateFormat)  #567 (line in Coconut source)


rfc822DateFormat: str = "%a, %_d %b %Y %H:%M:%S %Z"  #576 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #576 (line in Coconut source)


__all__ = ["TimeLocale", "defaultTimeLocale", "formatTime", "parseTimeM", "parseTimeOrError", "parseTimeMultipleM", "readSTime", "readPTime", "iso8601DateFormat", "rfc822DateFormat"]  #579 (line in Coconut source)
