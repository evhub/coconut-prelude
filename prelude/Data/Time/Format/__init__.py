#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x77c8c45d

# Compiled with Coconut version 3.3.1-post_dev14
# This file was compiled from ../../../../prelude-source/Data/Time/Format/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Time.Format: formatting and parsing times with strftime-style
format strings (the time package), and Data.Time.Format.ISO8601's
iso8601Show and iso8601ParseM.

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
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.3.1-post_dev14', '39', True)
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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



if TYPE_CHECKING:  #22 (line in Coconut source)
    import typing as T  #22 (line in Coconut source)
else:  #22 (line in Coconut source)
    try:  #22 (line in Coconut source)
        T = _coconut.typing  #22 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #22 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #22 (line in Coconut source)
import re as _re  #23 (line in Coconut source)
from fractions import Fraction as _Fraction  #24 (line in Coconut source)

from prelude.base.types import Maybe  #26 (line in Coconut source)
from prelude.base.types import Just  #26 (line in Coconut source)
from prelude.base.types import nothing  #26 (line in Coconut source)
from prelude.base.classes import pure  #27 (line in Coconut source)
from prelude.base.classes import bind  #27 (line in Coconut source)
from prelude.base.classes import fail  #27 (line in Coconut source)
from prelude.util import unalias  #28 (line in Coconut source)
from prelude.Data.Time.Calendar import Day  #29 (line in Coconut source)
from prelude.Data.Time.Calendar import toGregorian  #29 (line in Coconut source)
from prelude.Data.Time.Calendar import toOrdinalDate  #29 (line in Coconut source)
from prelude.Data.Time.Calendar import fromGregorianValid  #29 (line in Coconut source)
from prelude.Data.Time.Calendar import fromOrdinalDateValid  #29 (line in Coconut source)
from prelude.Data.Time.Calendar import fromWeekDate  #29 (line in Coconut source)
from prelude.Data.Time.Calendar import toWeekDate  #29 (line in Coconut source)
from prelude.Data.Time.Calendar import sundayStartWeek  #29 (line in Coconut source)
from prelude.Data.Time.Calendar import mondayStartWeek  #29 (line in Coconut source)
from prelude.Data.Time.Clock import UTCTime  #40 (line in Coconut source)
from prelude.Data.Time.Clock import _PICO  #40 (line in Coconut source)
from prelude.Data.Time.Clock import _to_pico  #40 (line in Coconut source)
from prelude.Data.Time.Clock import posixSecondsToUTCTime  #40 (line in Coconut source)
from prelude.Data.Time.Clock import utcTimeToPOSIXSeconds  #40 (line in Coconut source)
from prelude.Data.Time.Clock import NominalDiffTime  #40 (line in Coconut source)
from prelude.Data.Time.LocalTime import TimeOfDay  #48 (line in Coconut source)
from prelude.Data.Time.LocalTime import LocalTime  #48 (line in Coconut source)
from prelude.Data.Time.LocalTime import TimeZone  #48 (line in Coconut source)
from prelude.Data.Time.LocalTime import ZonedTime  #48 (line in Coconut source)
from prelude.Data.Time.LocalTime import utc  #48 (line in Coconut source)
from prelude.Data.Time.LocalTime import localTimeToUTC  #48 (line in Coconut source)
from prelude.Data.Time.LocalTime import utcToZonedTime  #48 (line in Coconut source)
from prelude.Data.Time.LocalTime import timeZoneOffsetString_  #48 (line in Coconut source)
from prelude.Data.Time.LocalTime import minutesToTimeZone  #48 (line in Coconut source)


class TimeLocale(_coconut.typing.NamedTuple("TimeLocale", [("wDays", 'T.List[(_coconut.typing.Tuple[str, str])]'), ("months", 'T.List[(_coconut.typing.Tuple[str, str])]'), ("amPm", '(_coconut.typing.Tuple[str, str])'), ("dateTimeFmt", 'str'), ("dateFmt", 'str'), ("timeFmt", 'str'), ("time12Fmt", 'str'), ("knownTimeZones", 'T.List[TimeZone]')])):  #61 (line in Coconut source)
    """
    data TimeLocale = TimeLocale {wDays :: [(String, String)], months :: [(String, String)], amPm :: (String, String),
                                  dateTimeFmt, dateFmt, timeFmt, time12Fmt :: String, knownTimeZones :: [TimeZone]}
    -- the names (full and abbreviated) of the days from Sunday and of the
    --  months, and the formats that %c, %x, %X, and %r stand for
    """  #76 (line in Coconut source)
    __slots__ = ()  #61 (line in Coconut source)
    _coconut_is_data = True  #61 (line in Coconut source)
    __match_args__ = ('wDays', 'months', 'amPm', 'dateTimeFmt', 'dateFmt', 'timeFmt', 'time12Fmt', 'knownTimeZones')  #61 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #61 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #61 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #61 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #61 (line in Coconut source)
    def __eq__(self, other):  #61 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #61 (line in Coconut source)
    def __hash__(self):  #61 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #61 (line in Coconut source)
    if not TYPE_CHECKING:  #61 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #61 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #61 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #61 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #61 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (wDays, months, amPm, dateTimeFmt, dateFmt, timeFmt, time12Fmt, knownTimeZones,) = _coconut.data_field_getters(8)  #61 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #61 (line in Coconut source)
    __record_syntax__ = True  #77 (line in Coconut source)


#: defaultTimeLocale :: TimeLocale
defaultTimeLocale: TimeLocale = TimeLocale([(d, d[:3]) for d in ("Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday")], [(m, m[:3]) for m in ("January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December")], ("AM", "PM"), "%a %b %e %H:%M:%S %Z %Y", "%m/%d/%y", "%H:%M:%S", "%I:%M:%S %p", [TimeZone(-5 * 60, False, "EST"), TimeZone(-4 * 60, True, "EDT"), TimeZone(-6 * 60, False, "CST"), TimeZone(-5 * 60, True, "CDT"), TimeZone(-7 * 60, False, "MST"), TimeZone(-6 * 60, True, "MDT"), TimeZone(-8 * 60, False, "PST"), TimeZone(-7 * 60, True, "PDT"), TimeZone(0, False, "UT"), TimeZone(0, False, "GMT")])  #81 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #81 (line in Coconut source)


# Formatting:


class _Parts(_coconut.typing.NamedTuple("_Parts", [("day_", '_coconut.typing.Optional[Day]'), ("tod_", '_coconut.typing.Optional[TimeOfDay]'), ("zone_", '_coconut.typing.Optional[TimeZone]'), ("posix_", '_coconut.typing.Optional[NominalDiffTime]')])):  #117 (line in Coconut source)
    """The parts of a time that the specifiers can show (a specifier for a part that's missing raises TypeError)."""  #118 (line in Coconut source)
    __slots__ = ()  #117 (line in Coconut source)
    _coconut_is_data = True  #117 (line in Coconut source)
    __match_args__ = ('day_', 'tod_', 'zone_', 'posix_')  #117 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #117 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #117 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #117 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #117 (line in Coconut source)
    def __eq__(self, other):  #117 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #117 (line in Coconut source)
    def __hash__(self):  #117 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #117 (line in Coconut source)
    if not TYPE_CHECKING:  #117 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #117 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #117 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #117 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #117 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (day_, tod_, zone_, posix_,) = _coconut.data_field_getters(4)  #117 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #117 (line in Coconut source)

    @property  #119 (line in Coconut source)
    @_coconut_tco  #120 (line in Coconut source)
    def day(self) -> Day:  #120 (line in Coconut source)
        if self.day_ is not None:  #120 (line in Coconut source)
            return self.day_  #120 (line in Coconut source)
        return _coconut_tail_call_of(_missing)("day")  #120 (line in Coconut source)


    @property  #122 (line in Coconut source)
    @_coconut_tco  #123 (line in Coconut source)
    def tod(self) -> TimeOfDay:  #123 (line in Coconut source)
        if self.tod_ is not None:  #123 (line in Coconut source)
            return self.tod_  #123 (line in Coconut source)
        return _coconut_tail_call_of(_missing)("time of day")  #123 (line in Coconut source)


    @property  #125 (line in Coconut source)
    @_coconut_tco  #126 (line in Coconut source)
    def zone(self) -> TimeZone:  #126 (line in Coconut source)
        if self.zone_ is not None:  #126 (line in Coconut source)
            return self.zone_  #126 (line in Coconut source)
        return _coconut_tail_call_of(_missing)("time zone")  #126 (line in Coconut source)


    @property  #128 (line in Coconut source)
    @_coconut_tco  #129 (line in Coconut source)
    def posix(self) -> NominalDiffTime:  #129 (line in Coconut source)
        if self.posix_ is not None:  #129 (line in Coconut source)
            return self.posix_  #129 (line in Coconut source)
        return _coconut_tail_call_of(_missing)("POSIX time")  #129 (line in Coconut source)



def _missing(part: str) -> T.NoReturn:  #132 (line in Coconut source)
    raise TypeError("formatTime: the format needs a {_coconut_format_0}, which the value doesn't have".format(_coconut_format_0=(part)))  #133 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_missing)  #132 (line in Coconut source)


if TYPE_CHECKING:  #136 (line in Coconut source)
    @_coconut_tco  #136 (line in Coconut source)
    def _parts(t: T.Any) -> _Parts:  #136 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #136 (line in Coconut source)
else:  #136 (line in Coconut source)
    @_coconut_tco  #136 (line in Coconut source)
    @_coconut_mark_as_match  #137 (line in Coconut source)
    def _parts(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #136 (line in Coconut source)

        def _coconut_mock_0(_coconut_match_first_arg=_coconut_sentinel, *_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #136 (line in Coconut source)
            if _coconut_match_first_arg is _coconut_sentinel: _coconut_match_first_arg = _coconut_recursive_func_0._coconut_tco_func.__defaults__[0]  # type: ignore  #136 (line in Coconut source)
            return (_coconut_match_first_arg, _coconut_match_args, _coconut_match_kwargs,)  #136 (line in Coconut source)
        while True:  #136 (line in Coconut source)
            _coconut_match_check_0 = False  # type: _coconut.bool  #136 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error()  #136 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #136 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #136 (line in Coconut source)
            if TYPE_CHECKING:  #136 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #136 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #136 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #136 (line in Coconut source)
            if not _coconut_match_check_0:  #138 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #138 (line in Coconut source)
                _coconut_match_set_name_t = _coconut_sentinel  #138 (line in Coconut source)
                if TYPE_CHECKING:  #138 (line in Coconut source)
                    t = _coconut_sentinel  #138 (line in Coconut source)
                if (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("t" in _coconut_match_kwargs)):  #138 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("t")  #138 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_0, Day):  #138 (line in Coconut source)
                        _coconut_match_set_name_t = _coconut_match_temp_0  #138 (line in Coconut source)
                        if not _coconut_match_kwargs:  #138 (line in Coconut source)
                            _coconut_match_check_0 = True  #138 (line in Coconut source)
                if _coconut_match_check_0:  #138 (line in Coconut source)
                    if _coconut_match_set_name_t is not _coconut_sentinel:  #138 (line in Coconut source)
                        t = _coconut_match_set_name_t  #138 (line in Coconut source)

                if _coconut_match_check_0:  #138 (line in Coconut source)

                        return _coconut_tail_call_of(_Parts)(t, None, None, None)  #138 (line in Coconut source)

            if not _coconut_match_check_0:  #139 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #139 (line in Coconut source)
                _coconut_match_set_name_t = _coconut_sentinel  #139 (line in Coconut source)
                if TYPE_CHECKING:  #139 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #139 (line in Coconut source)
                    t = _coconut_sentinel  #139 (line in Coconut source)
                if (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("t" in _coconut_match_kwargs)):  #139 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("t")  #139 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_1, TimeOfDay):  #139 (line in Coconut source)
                        _coconut_match_set_name_t = _coconut_match_temp_1  #139 (line in Coconut source)
                        if not _coconut_match_kwargs:  #139 (line in Coconut source)
                            _coconut_match_check_0 = True  #139 (line in Coconut source)
                if _coconut_match_check_0:  #139 (line in Coconut source)
                    if _coconut_match_set_name_t is not _coconut_sentinel:  #139 (line in Coconut source)
                        t = _coconut_match_set_name_t  #139 (line in Coconut source)

                if _coconut_match_check_0:  #139 (line in Coconut source)

                        return _coconut_tail_call_of(_Parts)(None, t, None, None)  #139 (line in Coconut source)

            if not _coconut_match_check_0:  #140 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #140 (line in Coconut source)
                _coconut_match_set_name_t = _coconut_sentinel  #140 (line in Coconut source)
                if TYPE_CHECKING:  #140 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #140 (line in Coconut source)
                    t = _coconut_sentinel  #140 (line in Coconut source)
                if (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("t" in _coconut_match_kwargs)):  #140 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("t")  #140 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_2, LocalTime):  #140 (line in Coconut source)
                        _coconut_match_set_name_t = _coconut_match_temp_2  #140 (line in Coconut source)
                        if not _coconut_match_kwargs:  #140 (line in Coconut source)
                            _coconut_match_check_0 = True  #140 (line in Coconut source)
                if _coconut_match_check_0:  #140 (line in Coconut source)
                    if _coconut_match_set_name_t is not _coconut_sentinel:  #140 (line in Coconut source)
                        t = _coconut_match_set_name_t  #140 (line in Coconut source)

                if _coconut_match_check_0:  #140 (line in Coconut source)

                        return _coconut_tail_call_of(_Parts)(t.localDay, t.localTimeOfDay, None, None)  #140 (line in Coconut source)

            if not _coconut_match_check_0:  #141 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #141 (line in Coconut source)
                _coconut_match_set_name_t = _coconut_sentinel  #141 (line in Coconut source)
                if TYPE_CHECKING:  #141 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #141 (line in Coconut source)
                    t = _coconut_sentinel  #141 (line in Coconut source)
                if (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("t" in _coconut_match_kwargs)):  #141 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("t")  #141 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_3, TimeZone):  #141 (line in Coconut source)
                        _coconut_match_set_name_t = _coconut_match_temp_3  #141 (line in Coconut source)
                        if not _coconut_match_kwargs:  #141 (line in Coconut source)
                            _coconut_match_check_0 = True  #141 (line in Coconut source)
                if _coconut_match_check_0:  #141 (line in Coconut source)
                    if _coconut_match_set_name_t is not _coconut_sentinel:  #141 (line in Coconut source)
                        t = _coconut_match_set_name_t  #141 (line in Coconut source)

                if _coconut_match_check_0:  #141 (line in Coconut source)

                        return _coconut_tail_call_of(_Parts)(None, None, t, None)  #141 (line in Coconut source)

            if not _coconut_match_check_0:  #142 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #142 (line in Coconut source)
                _coconut_match_set_name_t = _coconut_sentinel  #142 (line in Coconut source)
                if TYPE_CHECKING:  #142 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #142 (line in Coconut source)
                    t = _coconut_sentinel  #142 (line in Coconut source)
                if (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("t" in _coconut_match_kwargs)):  #142 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("t")  #142 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_4, ZonedTime):  #142 (line in Coconut source)
                        _coconut_match_set_name_t = _coconut_match_temp_4  #142 (line in Coconut source)
                        if not _coconut_match_kwargs:  #142 (line in Coconut source)
                            _coconut_match_check_0 = True  #142 (line in Coconut source)
                if _coconut_match_check_0:  #142 (line in Coconut source)
                    if _coconut_match_set_name_t is not _coconut_sentinel:  #142 (line in Coconut source)
                        t = _coconut_match_set_name_t  #142 (line in Coconut source)

                if _coconut_match_check_0:  #142 (line in Coconut source)

                        return _coconut_tail_call_of(_Parts)(t.zonedTimeToLocalTime.localDay, t.zonedTimeToLocalTime.localTimeOfDay, t.zonedTimeZone, utcTimeToPOSIXSeconds(localTimeToUTC(t.zonedTimeZone, t.zonedTimeToLocalTime)))  #142 (line in Coconut source)

            if not _coconut_match_check_0:  #148 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #148 (line in Coconut source)
                _coconut_match_set_name_t = _coconut_sentinel  #148 (line in Coconut source)
                if TYPE_CHECKING:  #148 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #148 (line in Coconut source)
                    t = _coconut_sentinel  #148 (line in Coconut source)
                if (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("t" in _coconut_match_kwargs)):  #148 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("t")  #148 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_5, UTCTime):  #148 (line in Coconut source)
                        _coconut_match_set_name_t = _coconut_match_temp_5  #148 (line in Coconut source)
                        if not _coconut_match_kwargs:  #148 (line in Coconut source)
                            _coconut_match_check_0 = True  #148 (line in Coconut source)
                if _coconut_match_check_0:  #148 (line in Coconut source)
                    if _coconut_match_set_name_t is not _coconut_sentinel:  #148 (line in Coconut source)
                        t = _coconut_match_set_name_t  #148 (line in Coconut source)

                if _coconut_match_check_0:  #148 (line in Coconut source)

                        try:  #148 (line in Coconut source)
                            _coconut_tre_check_0 = _parts is _coconut_recursive_func_0  #148 (line in Coconut source)
                        except _coconut.NameError:  #148 (line in Coconut source)
                            _coconut_tre_check_0 = False  #148 (line in Coconut source)
                        if _coconut_tre_check_0:  #148 (line in Coconut source)
                            (_coconut_match_first_arg, _coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(utcToZonedTime(utc, t))  #148 (line in Coconut source)
                            continue  #148 (line in Coconut source)
                        else:  #148 (line in Coconut source)
                            return _coconut_tail_call_of(_parts)(utcToZonedTime(utc, t))  #148 (line in Coconut source)


            if not _coconut_match_check_0:  #149 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #149 (line in Coconut source)
                _coconut_match_set_name_t = _coconut_sentinel  #149 (line in Coconut source)
                if TYPE_CHECKING:  #149 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #149 (line in Coconut source)
                    t = _coconut_sentinel  #149 (line in Coconut source)
                if (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("t" in _coconut_match_kwargs)):  #149 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("t")  #149 (line in Coconut source)
                    _coconut_match_set_name_t = _coconut_match_temp_6  #149 (line in Coconut source)
                    if not _coconut_match_kwargs:  #149 (line in Coconut source)
                        _coconut_match_check_0 = True  #149 (line in Coconut source)
                if _coconut_match_check_0:  #149 (line in Coconut source)
                    if _coconut_match_set_name_t is not _coconut_sentinel:  #149 (line in Coconut source)
                        t = _coconut_match_set_name_t  #149 (line in Coconut source)

                if _coconut_match_check_0:  #149 (line in Coconut source)

                        raise TypeError("formatTime: can't format a {_coconut_format_0}".format(_coconut_format_0=(type(t).__name__)))  #150 (line in Coconut source)



            if _coconut_match_check_0 is False:  #136 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _parts:', _coconut_match_args)  #136 (line in Coconut source)
            return None  #136 (line in Coconut source)

    _coconut_recursive_func_0 = _parts  #136 (line in Coconut source)



class _Num(_coconut.typing.NamedTuple("_Num", [("value", 'int'), ("pad", 'str'), ("width", 'int')])):  #153 (line in Coconut source)
    """A number, padded by default with pad to width."""  #154 (line in Coconut source)


    __slots__ = ()  #153 (line in Coconut source)
    _coconut_is_data = True  #153 (line in Coconut source)
    __match_args__ = ('value', 'pad', 'width')  #153 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #153 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #153 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #153 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #153 (line in Coconut source)
    def __eq__(self, other):  #153 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #153 (line in Coconut source)
    def __hash__(self):  #153 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #153 (line in Coconut source)
    if not TYPE_CHECKING:  #153 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #153 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #153 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #153 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #153 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (value, pad, width,) = _coconut.data_field_getters(3)  #153 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #153 (line in Coconut source)

class _Text(_coconut.typing.NamedTuple("_Text", [("text", 'str')])):  #157 (line in Coconut source)
    """Text, which the padding modifiers don't change."""  #158 (line in Coconut source)


    __slots__ = ()  #157 (line in Coconut source)
    _coconut_is_data = True  #157 (line in Coconut source)
    __match_args__ = ('text',)  #157 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #157 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #157 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #157 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #157 (line in Coconut source)
    def __eq__(self, other):  #157 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #157 (line in Coconut source)
    def __hash__(self):  #157 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #157 (line in Coconut source)
    if not TYPE_CHECKING:  #157 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #157 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #157 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #157 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #157 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (text,) = _coconut.data_field_getters(1)  #157 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #157 (line in Coconut source)

class _Sub(_coconut.typing.NamedTuple("_Sub", [("fmt", 'str')])):  #161 (line in Coconut source)
    """A format that the specifier stands for."""  #162 (line in Coconut source)


    __slots__ = ()  #161 (line in Coconut source)
    _coconut_is_data = True  #161 (line in Coconut source)
    __match_args__ = ('fmt',)  #161 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #161 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #161 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #161 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #161 (line in Coconut source)
    def __eq__(self, other):  #161 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #161 (line in Coconut source)
    def __hash__(self):  #161 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #161 (line in Coconut source)
    if not TYPE_CHECKING:  #161 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #161 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #161 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #161 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #161 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (fmt,) = _coconut.data_field_getters(1)  #161 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #161 (line in Coconut source)

def _hour12(tod: TimeOfDay) -> int:  #165 (line in Coconut source)
    return (tod.todHour - 1) % 12 + 1  #165 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_hour12)  #165 (line in Coconut source)


@_coconut_tco  #168 (line in Coconut source)
def _sec_fraction(tod: TimeOfDay) -> str:  #168 (line in Coconut source)
    """The 12 digits of picoseconds of the second."""  #169 (line in Coconut source)
    return _coconut_tail_call_of(str(_to_pico(tod.todSec) % _PICO).zfill)(12)  #170 (line in Coconut source)


#: the specifiers, by letter, and what each gives for a time's parts and the locale
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sec_fraction)  #168 (line in Coconut source)


_specs: T.Dict[str, _coconut.typing.Callable[[_Parts, TimeLocale], T.Any]] = {"z": lambda p, _l: _Text(timeZoneOffsetString_(None, p.zone)), "Z": lambda p, _l: _Text(p.zone.timeZoneName or timeZoneOffsetString_(None, p.zone)), "c": lambda _p, loc: _Sub(loc.dateTimeFmt), "R": lambda _p, _l: _Sub("%H:%M"), "T": lambda _p, _l: _Sub("%H:%M:%S"), "X": lambda _p, loc: _Sub(loc.timeFmt), "r": lambda _p, loc: _Sub(loc.time12Fmt), "P": lambda p, loc: _Text(loc.amPm[p.tod.todHour >= 12].lower()), "p": lambda p, loc: _Text(loc.amPm[p.tod.todHour >= 12]), "H": lambda p, _l: _Num(p.tod.todHour, "0", 2), "k": lambda p, _l: _Num(p.tod.todHour, " ", 2), "I": lambda p, _l: _Num(_hour12(p.tod), "0", 2), "l": lambda p, _l: _Num(_hour12(p.tod), " ", 2), "M": lambda p, _l: _Num(p.tod.todMin, "0", 2), "S": lambda p, _l: _Num(_to_pico(p.tod.todSec) // _PICO, "0", 2), "q": lambda p, _l: _Text(_sec_fraction(p.tod)), "Q": lambda p, _l: _Text(("." + _sec_fraction(p.tod)).rstrip("0").rstrip(".")), "s": lambda p, _l: _Num(_to_pico(p.posix) // _PICO, "0", 1), "D": lambda _p, _l: _Sub("%m/%d/%y"), "F": lambda _p, _l: _Sub("%Y-%m-%d"), "x": lambda _p, loc: _Sub(loc.dateFmt), "Y": lambda p, _l: _Num(toGregorian(p.day)[0], "0", 4), "y": lambda p, _l: _Num(toGregorian(p.day)[0] % 100, "0", 2), "C": lambda p, _l: _Num(toGregorian(p.day)[0] // 100, "0", 2), "B": lambda p, loc: _Text(loc.months[toGregorian(p.day)[1] - 1][0]), "b": lambda p, loc: _Text(loc.months[toGregorian(p.day)[1] - 1][1]), "h": lambda p, loc: _Text(loc.months[toGregorian(p.day)[1] - 1][1]), "m": lambda p, _l: _Num(toGregorian(p.day)[1], "0", 2), "d": lambda p, _l: _Num(toGregorian(p.day)[2], "0", 2), "e": lambda p, _l: _Num(toGregorian(p.day)[2], " ", 2), "j": lambda p, _l: _Num(toOrdinalDate(p.day)[1], "0", 3), "G": lambda p, _l: _Num(toWeekDate(p.day)[0], "0", 4), "g": lambda p, _l: _Num(toWeekDate(p.day)[0] % 100, "0", 2), "f": lambda p, _l: _Num(toWeekDate(p.day)[0] // 100, "0", 2), "V": lambda p, _l: _Num(toWeekDate(p.day)[1], "0", 2), "u": lambda p, _l: _Num(toWeekDate(p.day)[2], "0", 1), "a": lambda p, loc: _Text(loc.wDays[sundayStartWeek(p.day)[1]][1]), "A": lambda p, loc: _Text(loc.wDays[sundayStartWeek(p.day)[1]][0]), "U": lambda p, _l: _Num(sundayStartWeek(p.day)[0], "0", 2), "w": lambda p, _l: _Num(sundayStartWeek(p.day)[1], "0", 1), "W": lambda p, _l: _Num(mondayStartWeek(p.day)[0], "0", 2)}  #174 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #174 (line in Coconut source)

_spec_re = _re.compile(r"%([-_0^#]?)(\d*)(E?)(.)", _re.DOTALL)  #221 (line in Coconut source)


if TYPE_CHECKING:  #224 (line in Coconut source)
    @_coconut_tco  #224 (line in Coconut source)
    def _render(value: _coconut.typing.Union[_Num, _Text, _Sub], modifier: str, width: str, locale: TimeLocale, parts: _Parts) -> str:  #224 (line in Coconut source)
        """The text of a specifier's value, with the modifier and width applied."""  #224 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #224 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_0(value: _coconut.typing.Union[_Num, _Text, _Sub], modifier: str, width: str, locale: TimeLocale, parts: _Parts) -> None:  #224 (line in Coconut source)
        if _coconut.isinstance(value, _Sub):  #224 (line in Coconut source)
            pass  #224 (line in Coconut source)
        elif _coconut.isinstance(value, _Text):  #224 (line in Coconut source)
            if modifier == "^":  #224 (line in Coconut source)
                pass  #224 (line in Coconut source)
            elif modifier == "#":  #224 (line in Coconut source)
                pass  #224 (line in Coconut source)
            else:  #224 (line in Coconut source)
                _coconut.match_unhandled(modifier)  #224 (line in Coconut source)
                pass  #224 (line in Coconut source)
        elif _coconut.isinstance(value, _Num):  #224 (line in Coconut source)
            pass  #224 (line in Coconut source)
        else:  #224 (line in Coconut source)
            _coconut.match_must_be_total(value)  #224 (line in Coconut source)

else:  #224 (line in Coconut source)
    @_coconut_tco  #224 (line in Coconut source)
    @_coconut_mark_as_match  #225 (line in Coconut source)
    def _render(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #224 (line in Coconut source)
        """The text of a specifier's value, with the modifier and width applied."""  #224 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #224 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #224 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #224 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #224 (line in Coconut source)
        if TYPE_CHECKING:  #224 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #224 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #224 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #224 (line in Coconut source)
        if not _coconut_match_check_1:  #227 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #227 (line in Coconut source)
            _coconut_match_set_name_locale = _coconut_sentinel  #227 (line in Coconut source)
            _coconut_match_set_name_parts = _coconut_sentinel  #227 (line in Coconut source)
            if TYPE_CHECKING:  #227 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_sentinel  #227 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_sentinel  #227 (line in Coconut source)
                locale = _coconut_sentinel  #227 (line in Coconut source)
                parts = _coconut_sentinel  #227 (line in Coconut source)
                fmt = _coconut_sentinel  #227 (line in Coconut source)
            if (3 <= _coconut_match_args_len <= 5) and ((_coconut_match_args_len > 3) != ("locale" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 4) != ("parts" in _coconut_match_kwargs)):  #227 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[0]  #227 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("locale")  #227 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("parts")  #227 (line in Coconut source)
                _coconut_match_temp_11 = _Sub  #227 (line in Coconut source)
                _coconut_match_set_name_locale = _coconut_match_temp_9  #227 (line in Coconut source)
                _coconut_match_set_name_parts = _coconut_match_temp_10  #227 (line in Coconut source)
                if (TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_7, _coconut_match_temp_11)):  #227 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut.getattr(_coconut_match_temp_11, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_11, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_11)  #227 (line in Coconut source)
                    if not _coconut_match_kwargs:  #227 (line in Coconut source)
                        _coconut_match_check_1 = True  #227 (line in Coconut source)
            if _coconut_match_check_1:  #227 (line in Coconut source)
                _coconut_match_check_1 = False  #227 (line in Coconut source)
                if not _coconut_match_check_1:  #227 (line in Coconut source)
                    _coconut_match_set_name_fmt = _coconut_sentinel  #227 (line in Coconut source)
                    if _coconut_match_temp_8:  #227 (line in Coconut source)
                        if TYPE_CHECKING:  #227 (line in Coconut source)
                            assert _coconut.isinstance(_coconut_match_temp_7, _Sub)  #227 (line in Coconut source)
                            _coconut_match_temp_12 = _coconut_match_temp_7  #227 (line in Coconut source)
                        else:  #227 (line in Coconut source)
                            _coconut_match_temp_12 = _coconut_tuple_getitem(_coconut_match_temp_7, _coconut_all_fields)  #227 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_12) >= 1:  #227 (line in Coconut source)
                            _coconut_match_set_name_fmt = _coconut_match_temp_12[0]  #227 (line in Coconut source)
                            _coconut_match_temp_13 = (_coconut.len(_coconut_match_temp_12) <= 1 if _coconut.len(_coconut.getattr(_coconut_match_temp_7, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_12) <= _coconut.len(_coconut.getattr(_coconut_match_temp_7, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_match_temp_7, "_coconut_data_defaults", {}) and _coconut_match_temp_12[i] == _coconut.getattr(_coconut_match_temp_7, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_match_temp_7, "__match_args__"))))) if _coconut.hasattr(_coconut_match_temp_7, "__match_args__") else _coconut.len(_coconut_match_temp_12) == 1  #227 (line in Coconut source)
                            if _coconut_match_temp_13:  #227 (line in Coconut source)
                                _coconut_match_check_1 = True  #227 (line in Coconut source)
                    if _coconut_match_check_1:  #227 (line in Coconut source)
                        if _coconut_match_set_name_fmt is not _coconut_sentinel:  #227 (line in Coconut source)
                            fmt = _coconut_match_set_name_fmt  #227 (line in Coconut source)

                if not _coconut_match_check_1 and not TYPE_CHECKING:  #227 (line in Coconut source)
                    if not _coconut_match_temp_8:  #227 (line in Coconut source)
                        _coconut_match_temp_14 = _coconut_self_match(_Sub, _coconut_match_temp_7)  #227 (line in Coconut source)
                        _coconut_match_check_1 = True  #227 (line in Coconut source)
                    if _coconut_match_check_1:  #227 (line in Coconut source)
                        _coconut_match_check_1 = False  #227 (line in Coconut source)
                        if not _coconut_match_check_1 and not TYPE_CHECKING:  #227 (line in Coconut source)
                            _coconut_match_set_name_fmt = _coconut_sentinel  #227 (line in Coconut source)
                            if _coconut_match_temp_14:  #227 (line in Coconut source)
                                _coconut_match_set_name_fmt = _coconut_match_temp_7  #227 (line in Coconut source)
                                _coconut_match_check_1 = True  #227 (line in Coconut source)
                            if _coconut_match_check_1:  #227 (line in Coconut source)
                                if _coconut_match_set_name_fmt is not _coconut_sentinel:  #227 (line in Coconut source)
                                    fmt = _coconut_match_set_name_fmt  #227 (line in Coconut source)

                        if not _coconut_match_check_1:  #227 (line in Coconut source)
                            _coconut_match_set_name_fmt = _coconut_sentinel  #227 (line in Coconut source)
                            if not _coconut_match_temp_14:  #227 (line in Coconut source)
                                _coconut_match_temp_15 = _coconut.getattr(_Sub, '__match_args__', ())  # type: _coconut.typing.Any  #227 (line in Coconut source)
                                if _coconut_type(_coconut_match_temp_15) is not _coconut.tuple:  #227 (line in Coconut source)
                                    raise _coconut.TypeError("_Sub.__match_args__ must be a tuple")  #227 (line in Coconut source)
                                if _coconut.len(_coconut_match_temp_15) < 1:  #227 (line in Coconut source)
                                    raise _coconut.TypeError("too many positional args in class match (pattern requires 1; '_Sub' only supports %s)" % (_coconut.len(_coconut_match_temp_15),))  #227 (line in Coconut source)
                                _coconut_match_temp_16 = _coconut.getattr(_coconut_match_temp_7, _coconut_match_temp_15[0], _coconut_sentinel)  #227 (line in Coconut source)
                                if _coconut_match_temp_16 is not _coconut_sentinel:  #227 (line in Coconut source)
                                    _coconut_match_set_name_fmt = _coconut_match_temp_16  #227 (line in Coconut source)
                                    _coconut_match_check_1 = True  #227 (line in Coconut source)
                            if _coconut_match_check_1:  #227 (line in Coconut source)
                                if _coconut_match_set_name_fmt is not _coconut_sentinel:  #227 (line in Coconut source)
                                    fmt = _coconut_match_set_name_fmt  #227 (line in Coconut source)




            if _coconut_match_check_1:  #227 (line in Coconut source)
                if _coconut_match_set_name_locale is not _coconut_sentinel:  #227 (line in Coconut source)
                    locale = _coconut_match_set_name_locale  #227 (line in Coconut source)
                if _coconut_match_set_name_parts is not _coconut_sentinel:  #227 (line in Coconut source)
                    parts = _coconut_match_set_name_parts  #227 (line in Coconut source)

            if _coconut_match_check_1:  #227 (line in Coconut source)

                    return _coconut_tail_call_of(_format)(locale, fmt, parts)  #227 (line in Coconut source)

        if not _coconut_match_check_1:  #228 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #228 (line in Coconut source)
            _coconut_match_set_name_width = _coconut_sentinel  #228 (line in Coconut source)
            if TYPE_CHECKING:  #228 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #228 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_sentinel  #228 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_sentinel  #228 (line in Coconut source)
                width = _coconut_sentinel  #228 (line in Coconut source)
                text = _coconut_sentinel  #228 (line in Coconut source)
            if (_coconut_match_args_len == 5) and ("width" not in _coconut_match_kwargs):  #228 (line in Coconut source)
                if _coconut_match_args[1] == "^":  #228 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_args[0]  #228 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("width")  #228 (line in Coconut source)
                    _coconut_match_temp_20 = _Text  #228 (line in Coconut source)
                    _coconut_match_set_name_width = _coconut_match_temp_19  #228 (line in Coconut source)
                    if (TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_17, _coconut_match_temp_20)):  #228 (line in Coconut source)
                        _coconut_match_temp_18 = _coconut.getattr(_coconut_match_temp_20, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_20, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_20)  #228 (line in Coconut source)
                        if not _coconut_match_kwargs:  #228 (line in Coconut source)
                            _coconut_match_check_1 = True  #228 (line in Coconut source)
            if _coconut_match_check_1:  #228 (line in Coconut source)
                _coconut_match_check_1 = False  #228 (line in Coconut source)
                if not _coconut_match_check_1:  #228 (line in Coconut source)
                    _coconut_match_set_name_text = _coconut_sentinel  #228 (line in Coconut source)
                    if _coconut_match_temp_18:  #228 (line in Coconut source)
                        if TYPE_CHECKING:  #228 (line in Coconut source)
                            assert _coconut.isinstance(_coconut_match_temp_17, _Text)  #228 (line in Coconut source)
                            _coconut_match_temp_21 = _coconut_match_temp_17  #228 (line in Coconut source)
                        else:  #228 (line in Coconut source)
                            _coconut_match_temp_21 = _coconut_tuple_getitem(_coconut_match_temp_17, _coconut_all_fields)  #228 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_21) >= 1:  #228 (line in Coconut source)
                            _coconut_match_set_name_text = _coconut_match_temp_21[0]  #228 (line in Coconut source)
                            _coconut_match_temp_22 = (_coconut.len(_coconut_match_temp_21) <= 1 if _coconut.len(_coconut.getattr(_coconut_match_temp_17, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_21) <= _coconut.len(_coconut.getattr(_coconut_match_temp_17, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_match_temp_17, "_coconut_data_defaults", {}) and _coconut_match_temp_21[i] == _coconut.getattr(_coconut_match_temp_17, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_match_temp_17, "__match_args__"))))) if _coconut.hasattr(_coconut_match_temp_17, "__match_args__") else _coconut.len(_coconut_match_temp_21) == 1  #228 (line in Coconut source)
                            if _coconut_match_temp_22:  #228 (line in Coconut source)
                                _coconut_match_check_1 = True  #228 (line in Coconut source)
                    if _coconut_match_check_1:  #228 (line in Coconut source)
                        if _coconut_match_set_name_text is not _coconut_sentinel:  #228 (line in Coconut source)
                            text = _coconut_match_set_name_text  #228 (line in Coconut source)

                if not _coconut_match_check_1 and not TYPE_CHECKING:  #228 (line in Coconut source)
                    if not _coconut_match_temp_18:  #228 (line in Coconut source)
                        _coconut_match_temp_23 = _coconut_self_match(_Text, _coconut_match_temp_17)  #228 (line in Coconut source)
                        _coconut_match_check_1 = True  #228 (line in Coconut source)
                    if _coconut_match_check_1:  #228 (line in Coconut source)
                        _coconut_match_check_1 = False  #228 (line in Coconut source)
                        if not _coconut_match_check_1 and not TYPE_CHECKING:  #228 (line in Coconut source)
                            _coconut_match_set_name_text = _coconut_sentinel  #228 (line in Coconut source)
                            if _coconut_match_temp_23:  #228 (line in Coconut source)
                                _coconut_match_set_name_text = _coconut_match_temp_17  #228 (line in Coconut source)
                                _coconut_match_check_1 = True  #228 (line in Coconut source)
                            if _coconut_match_check_1:  #228 (line in Coconut source)
                                if _coconut_match_set_name_text is not _coconut_sentinel:  #228 (line in Coconut source)
                                    text = _coconut_match_set_name_text  #228 (line in Coconut source)

                        if not _coconut_match_check_1:  #228 (line in Coconut source)
                            _coconut_match_set_name_text = _coconut_sentinel  #228 (line in Coconut source)
                            if not _coconut_match_temp_23:  #228 (line in Coconut source)
                                _coconut_match_temp_24 = _coconut.getattr(_Text, '__match_args__', ())  # type: _coconut.typing.Any  #228 (line in Coconut source)
                                if _coconut_type(_coconut_match_temp_24) is not _coconut.tuple:  #228 (line in Coconut source)
                                    raise _coconut.TypeError("_Text.__match_args__ must be a tuple")  #228 (line in Coconut source)
                                if _coconut.len(_coconut_match_temp_24) < 1:  #228 (line in Coconut source)
                                    raise _coconut.TypeError("too many positional args in class match (pattern requires 1; '_Text' only supports %s)" % (_coconut.len(_coconut_match_temp_24),))  #228 (line in Coconut source)
                                _coconut_match_temp_25 = _coconut.getattr(_coconut_match_temp_17, _coconut_match_temp_24[0], _coconut_sentinel)  #228 (line in Coconut source)
                                if _coconut_match_temp_25 is not _coconut_sentinel:  #228 (line in Coconut source)
                                    _coconut_match_set_name_text = _coconut_match_temp_25  #228 (line in Coconut source)
                                    _coconut_match_check_1 = True  #228 (line in Coconut source)
                            if _coconut_match_check_1:  #228 (line in Coconut source)
                                if _coconut_match_set_name_text is not _coconut_sentinel:  #228 (line in Coconut source)
                                    text = _coconut_match_set_name_text  #228 (line in Coconut source)




            if _coconut_match_check_1:  #228 (line in Coconut source)
                if _coconut_match_set_name_width is not _coconut_sentinel:  #228 (line in Coconut source)
                    width = _coconut_match_set_name_width  #228 (line in Coconut source)

            if _coconut_match_check_1:  #228 (line in Coconut source)

                    return _coconut_tail_call_of(text.upper().rjust)(int(width or 0))  #228 (line in Coconut source)

        if not _coconut_match_check_1:  #229 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #229 (line in Coconut source)
            _coconut_match_set_name_width = _coconut_sentinel  #229 (line in Coconut source)
            if TYPE_CHECKING:  #229 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #229 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_sentinel  #229 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_sentinel  #229 (line in Coconut source)
                width = _coconut_sentinel  #229 (line in Coconut source)
                text = _coconut_sentinel  #229 (line in Coconut source)
            if (_coconut_match_args_len == 5) and ("width" not in _coconut_match_kwargs):  #229 (line in Coconut source)
                if _coconut_match_args[1] == "#":  #229 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_args[0]  #229 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("width")  #229 (line in Coconut source)
                    _coconut_match_temp_29 = _Text  #229 (line in Coconut source)
                    _coconut_match_set_name_width = _coconut_match_temp_28  #229 (line in Coconut source)
                    if (TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_26, _coconut_match_temp_29)):  #229 (line in Coconut source)
                        _coconut_match_temp_27 = _coconut.getattr(_coconut_match_temp_29, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_29, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_29)  #229 (line in Coconut source)
                        if not _coconut_match_kwargs:  #229 (line in Coconut source)
                            _coconut_match_check_1 = True  #229 (line in Coconut source)
            if _coconut_match_check_1:  #229 (line in Coconut source)
                _coconut_match_check_1 = False  #229 (line in Coconut source)
                if not _coconut_match_check_1:  #229 (line in Coconut source)
                    _coconut_match_set_name_text = _coconut_sentinel  #229 (line in Coconut source)
                    if _coconut_match_temp_27:  #229 (line in Coconut source)
                        if TYPE_CHECKING:  #229 (line in Coconut source)
                            assert _coconut.isinstance(_coconut_match_temp_26, _Text)  #229 (line in Coconut source)
                            _coconut_match_temp_30 = _coconut_match_temp_26  #229 (line in Coconut source)
                        else:  #229 (line in Coconut source)
                            _coconut_match_temp_30 = _coconut_tuple_getitem(_coconut_match_temp_26, _coconut_all_fields)  #229 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_30) >= 1:  #229 (line in Coconut source)
                            _coconut_match_set_name_text = _coconut_match_temp_30[0]  #229 (line in Coconut source)
                            _coconut_match_temp_31 = (_coconut.len(_coconut_match_temp_30) <= 1 if _coconut.len(_coconut.getattr(_coconut_match_temp_26, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_30) <= _coconut.len(_coconut.getattr(_coconut_match_temp_26, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_match_temp_26, "_coconut_data_defaults", {}) and _coconut_match_temp_30[i] == _coconut.getattr(_coconut_match_temp_26, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_match_temp_26, "__match_args__"))))) if _coconut.hasattr(_coconut_match_temp_26, "__match_args__") else _coconut.len(_coconut_match_temp_30) == 1  #229 (line in Coconut source)
                            if _coconut_match_temp_31:  #229 (line in Coconut source)
                                _coconut_match_check_1 = True  #229 (line in Coconut source)
                    if _coconut_match_check_1:  #229 (line in Coconut source)
                        if _coconut_match_set_name_text is not _coconut_sentinel:  #229 (line in Coconut source)
                            text = _coconut_match_set_name_text  #229 (line in Coconut source)

                if not _coconut_match_check_1 and not TYPE_CHECKING:  #229 (line in Coconut source)
                    if not _coconut_match_temp_27:  #229 (line in Coconut source)
                        _coconut_match_temp_32 = _coconut_self_match(_Text, _coconut_match_temp_26)  #229 (line in Coconut source)
                        _coconut_match_check_1 = True  #229 (line in Coconut source)
                    if _coconut_match_check_1:  #229 (line in Coconut source)
                        _coconut_match_check_1 = False  #229 (line in Coconut source)
                        if not _coconut_match_check_1 and not TYPE_CHECKING:  #229 (line in Coconut source)
                            _coconut_match_set_name_text = _coconut_sentinel  #229 (line in Coconut source)
                            if _coconut_match_temp_32:  #229 (line in Coconut source)
                                _coconut_match_set_name_text = _coconut_match_temp_26  #229 (line in Coconut source)
                                _coconut_match_check_1 = True  #229 (line in Coconut source)
                            if _coconut_match_check_1:  #229 (line in Coconut source)
                                if _coconut_match_set_name_text is not _coconut_sentinel:  #229 (line in Coconut source)
                                    text = _coconut_match_set_name_text  #229 (line in Coconut source)

                        if not _coconut_match_check_1:  #229 (line in Coconut source)
                            _coconut_match_set_name_text = _coconut_sentinel  #229 (line in Coconut source)
                            if not _coconut_match_temp_32:  #229 (line in Coconut source)
                                _coconut_match_temp_33 = _coconut.getattr(_Text, '__match_args__', ())  # type: _coconut.typing.Any  #229 (line in Coconut source)
                                if _coconut_type(_coconut_match_temp_33) is not _coconut.tuple:  #229 (line in Coconut source)
                                    raise _coconut.TypeError("_Text.__match_args__ must be a tuple")  #229 (line in Coconut source)
                                if _coconut.len(_coconut_match_temp_33) < 1:  #229 (line in Coconut source)
                                    raise _coconut.TypeError("too many positional args in class match (pattern requires 1; '_Text' only supports %s)" % (_coconut.len(_coconut_match_temp_33),))  #229 (line in Coconut source)
                                _coconut_match_temp_34 = _coconut.getattr(_coconut_match_temp_26, _coconut_match_temp_33[0], _coconut_sentinel)  #229 (line in Coconut source)
                                if _coconut_match_temp_34 is not _coconut_sentinel:  #229 (line in Coconut source)
                                    _coconut_match_set_name_text = _coconut_match_temp_34  #229 (line in Coconut source)
                                    _coconut_match_check_1 = True  #229 (line in Coconut source)
                            if _coconut_match_check_1:  #229 (line in Coconut source)
                                if _coconut_match_set_name_text is not _coconut_sentinel:  #229 (line in Coconut source)
                                    text = _coconut_match_set_name_text  #229 (line in Coconut source)




            if _coconut_match_check_1:  #229 (line in Coconut source)
                if _coconut_match_set_name_width is not _coconut_sentinel:  #229 (line in Coconut source)
                    width = _coconut_match_set_name_width  #229 (line in Coconut source)

            if _coconut_match_check_1:  #229 (line in Coconut source)

                    return _coconut_tail_call_of(text.lower().rjust)(int(width or 0))  #229 (line in Coconut source)

        if not _coconut_match_check_1:  #230 (line in Coconut source)
            if not TYPE_CHECKING:  #230 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut_match_args_len == 5) and ("width" not in _coconut_match_kwargs_store)  #230 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 and (_coconut.isinstance(_coconut_match_args[0], _Text)):  #230 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #230 (line in Coconut source)
                _coconut_match_set_name_width = _coconut_sentinel  #230 (line in Coconut source)
                if TYPE_CHECKING:  #230 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #230 (line in Coconut source)
                    _coconut_match_temp_35 = _coconut_sentinel  #230 (line in Coconut source)
                    _coconut_match_temp_36 = _coconut_sentinel  #230 (line in Coconut source)
                    width = _coconut_sentinel  #230 (line in Coconut source)
                    text = _coconut_sentinel  #230 (line in Coconut source)
                if (_coconut_match_args_len == 5) and ("width" not in _coconut_match_kwargs):  #230 (line in Coconut source)
                    _coconut_match_temp_35 = _coconut_match_args[0]  #230 (line in Coconut source)
                    _coconut_match_temp_37 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("width")  #230 (line in Coconut source)
                    _coconut_match_temp_38 = _Text  #230 (line in Coconut source)
                    _coconut_match_set_name_width = _coconut_match_temp_37  #230 (line in Coconut source)
                    if (TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_35, _coconut_match_temp_38)):  #230 (line in Coconut source)
                        _coconut_match_temp_36 = _coconut.getattr(_coconut_match_temp_38, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_38, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_38)  #230 (line in Coconut source)
                        if not _coconut_match_kwargs:  #230 (line in Coconut source)
                            _coconut_match_check_1 = True  #230 (line in Coconut source)
                if _coconut_match_check_1:  #230 (line in Coconut source)
                    _coconut_match_check_1 = False  #230 (line in Coconut source)
                    if not _coconut_match_check_1:  #230 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_sentinel  #230 (line in Coconut source)
                        if _coconut_match_temp_36:  #230 (line in Coconut source)
                            if TYPE_CHECKING:  #230 (line in Coconut source)
                                assert _coconut.isinstance(_coconut_match_temp_35, _Text)  #230 (line in Coconut source)
                                _coconut_match_temp_39 = _coconut_match_temp_35  #230 (line in Coconut source)
                            else:  #230 (line in Coconut source)
                                _coconut_match_temp_39 = _coconut_tuple_getitem(_coconut_match_temp_35, _coconut_all_fields)  #230 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_39) >= 1:  #230 (line in Coconut source)
                                _coconut_match_set_name_text = _coconut_match_temp_39[0]  #230 (line in Coconut source)
                                _coconut_match_temp_40 = (_coconut.len(_coconut_match_temp_39) <= 1 if _coconut.len(_coconut.getattr(_coconut_match_temp_35, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_39) <= _coconut.len(_coconut.getattr(_coconut_match_temp_35, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_match_temp_35, "_coconut_data_defaults", {}) and _coconut_match_temp_39[i] == _coconut.getattr(_coconut_match_temp_35, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_match_temp_35, "__match_args__"))))) if _coconut.hasattr(_coconut_match_temp_35, "__match_args__") else _coconut.len(_coconut_match_temp_39) == 1  #230 (line in Coconut source)
                                if _coconut_match_temp_40:  #230 (line in Coconut source)
                                    _coconut_match_check_1 = True  #230 (line in Coconut source)
                        if _coconut_match_check_1:  #230 (line in Coconut source)
                            if _coconut_match_set_name_text is not _coconut_sentinel:  #230 (line in Coconut source)
                                text = _coconut_match_set_name_text  #230 (line in Coconut source)

                    if not _coconut_match_check_1 and not TYPE_CHECKING:  #230 (line in Coconut source)
                        if not _coconut_match_temp_36:  #230 (line in Coconut source)
                            _coconut_match_temp_41 = _coconut_self_match(_Text, _coconut_match_temp_35)  #230 (line in Coconut source)
                            _coconut_match_check_1 = True  #230 (line in Coconut source)
                        if _coconut_match_check_1:  #230 (line in Coconut source)
                            _coconut_match_check_1 = False  #230 (line in Coconut source)
                            if not _coconut_match_check_1 and not TYPE_CHECKING:  #230 (line in Coconut source)
                                _coconut_match_set_name_text = _coconut_sentinel  #230 (line in Coconut source)
                                if _coconut_match_temp_41:  #230 (line in Coconut source)
                                    _coconut_match_set_name_text = _coconut_match_temp_35  #230 (line in Coconut source)
                                    _coconut_match_check_1 = True  #230 (line in Coconut source)
                                if _coconut_match_check_1:  #230 (line in Coconut source)
                                    if _coconut_match_set_name_text is not _coconut_sentinel:  #230 (line in Coconut source)
                                        text = _coconut_match_set_name_text  #230 (line in Coconut source)

                            if not _coconut_match_check_1:  #230 (line in Coconut source)
                                _coconut_match_set_name_text = _coconut_sentinel  #230 (line in Coconut source)
                                if not _coconut_match_temp_41:  #230 (line in Coconut source)
                                    _coconut_match_temp_42 = _coconut.getattr(_Text, '__match_args__', ())  # type: _coconut.typing.Any  #230 (line in Coconut source)
                                    if _coconut_type(_coconut_match_temp_42) is not _coconut.tuple:  #230 (line in Coconut source)
                                        raise _coconut.TypeError("_Text.__match_args__ must be a tuple")  #230 (line in Coconut source)
                                    if _coconut.len(_coconut_match_temp_42) < 1:  #230 (line in Coconut source)
                                        raise _coconut.TypeError("too many positional args in class match (pattern requires 1; '_Text' only supports %s)" % (_coconut.len(_coconut_match_temp_42),))  #230 (line in Coconut source)
                                    _coconut_match_temp_43 = _coconut.getattr(_coconut_match_temp_35, _coconut_match_temp_42[0], _coconut_sentinel)  #230 (line in Coconut source)
                                    if _coconut_match_temp_43 is not _coconut_sentinel:  #230 (line in Coconut source)
                                        _coconut_match_set_name_text = _coconut_match_temp_43  #230 (line in Coconut source)
                                        _coconut_match_check_1 = True  #230 (line in Coconut source)
                                if _coconut_match_check_1:  #230 (line in Coconut source)
                                    if _coconut_match_set_name_text is not _coconut_sentinel:  #230 (line in Coconut source)
                                        text = _coconut_match_set_name_text  #230 (line in Coconut source)




                if _coconut_match_check_1:  #230 (line in Coconut source)
                    if _coconut_match_set_name_width is not _coconut_sentinel:  #230 (line in Coconut source)
                        width = _coconut_match_set_name_width  #230 (line in Coconut source)

            if _coconut_match_check_1:  #230 (line in Coconut source)

                    return _coconut_tail_call_of(text.rjust)(int(width or 0))  #230 (line in Coconut source)

        if not _coconut_match_check_1:  #231 (line in Coconut source)
            if TYPE_CHECKING or ((_coconut_match_args_len == 5) and ("modifier" not in _coconut_match_kwargs_store) and ("width" not in _coconut_match_kwargs_store)) and (_coconut.isinstance(_coconut_match_args[0], _Num)):  #231 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #231 (line in Coconut source)
                _coconut_match_set_name_modifier = _coconut_sentinel  #231 (line in Coconut source)
                _coconut_match_set_name_width = _coconut_sentinel  #231 (line in Coconut source)
                if TYPE_CHECKING:  #231 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #231 (line in Coconut source)
                    _coconut_match_temp_44 = _coconut_sentinel  #231 (line in Coconut source)
                    _coconut_match_temp_45 = _coconut_sentinel  #231 (line in Coconut source)
                    modifier = _coconut_sentinel  #231 (line in Coconut source)
                    width = _coconut_sentinel  #231 (line in Coconut source)
                    n = _coconut_sentinel  #231 (line in Coconut source)
                    pad = _coconut_sentinel  #231 (line in Coconut source)
                    default_width = _coconut_sentinel  #231 (line in Coconut source)
                if (_coconut_match_args_len == 5) and ("modifier" not in _coconut_match_kwargs) and ("width" not in _coconut_match_kwargs):  #231 (line in Coconut source)
                    _coconut_match_temp_44 = _coconut_match_args[0]  #231 (line in Coconut source)
                    _coconut_match_temp_46 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("modifier")  #231 (line in Coconut source)
                    _coconut_match_temp_47 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("width")  #231 (line in Coconut source)
                    _coconut_match_temp_48 = _Num  #231 (line in Coconut source)
                    _coconut_match_set_name_modifier = _coconut_match_temp_46  #231 (line in Coconut source)
                    _coconut_match_set_name_width = _coconut_match_temp_47  #231 (line in Coconut source)
                    if (TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_44, _coconut_match_temp_48)):  #231 (line in Coconut source)
                        _coconut_match_temp_45 = _coconut.getattr(_coconut_match_temp_48, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_48, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_48)  #231 (line in Coconut source)
                        if not _coconut_match_kwargs:  #231 (line in Coconut source)
                            _coconut_match_check_1 = True  #231 (line in Coconut source)
                if _coconut_match_check_1:  #231 (line in Coconut source)
                    _coconut_match_check_1 = False  #231 (line in Coconut source)
                    if not _coconut_match_check_1:  #231 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_sentinel  #231 (line in Coconut source)
                        _coconut_match_set_name_pad = _coconut_sentinel  #231 (line in Coconut source)
                        _coconut_match_set_name_default_width = _coconut_sentinel  #231 (line in Coconut source)
                        if _coconut_match_temp_45:  #231 (line in Coconut source)
                            if TYPE_CHECKING:  #231 (line in Coconut source)
                                assert _coconut.isinstance(_coconut_match_temp_44, _Num)  #231 (line in Coconut source)
                                _coconut_match_temp_49 = _coconut_match_temp_44  #231 (line in Coconut source)
                            else:  #231 (line in Coconut source)
                                _coconut_match_temp_49 = _coconut_tuple_getitem(_coconut_match_temp_44, _coconut_all_fields)  #231 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_49) >= 3:  #231 (line in Coconut source)
                                _coconut_match_set_name_n = _coconut_match_temp_49[0]  #231 (line in Coconut source)
                                _coconut_match_set_name_pad = _coconut_match_temp_49[1]  #231 (line in Coconut source)
                                _coconut_match_set_name_default_width = _coconut_match_temp_49[2]  #231 (line in Coconut source)
                                _coconut_match_temp_50 = (_coconut.len(_coconut_match_temp_49) <= 3 if _coconut.len(_coconut.getattr(_coconut_match_temp_44, "__match_args__")) <= 3 else _coconut.len(_coconut_match_temp_49) <= _coconut.len(_coconut.getattr(_coconut_match_temp_44, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_match_temp_44, "_coconut_data_defaults", {}) and _coconut_match_temp_49[i] == _coconut.getattr(_coconut_match_temp_44, "_coconut_data_defaults", {})[i] for i in _coconut.range(3, _coconut.len(_coconut.getattr(_coconut_match_temp_44, "__match_args__"))))) if _coconut.hasattr(_coconut_match_temp_44, "__match_args__") else _coconut.len(_coconut_match_temp_49) == 3  #231 (line in Coconut source)
                                if _coconut_match_temp_50:  #231 (line in Coconut source)
                                    _coconut_match_check_1 = True  #231 (line in Coconut source)
                        if _coconut_match_check_1:  #231 (line in Coconut source)
                            if _coconut_match_set_name_n is not _coconut_sentinel:  #231 (line in Coconut source)
                                n = _coconut_match_set_name_n  #231 (line in Coconut source)
                            if _coconut_match_set_name_pad is not _coconut_sentinel:  #231 (line in Coconut source)
                                pad = _coconut_match_set_name_pad  #231 (line in Coconut source)
                            if _coconut_match_set_name_default_width is not _coconut_sentinel:  #231 (line in Coconut source)
                                default_width = _coconut_match_set_name_default_width  #231 (line in Coconut source)

                    if not _coconut_match_check_1 and not TYPE_CHECKING:  #231 (line in Coconut source)
                        if not _coconut_match_temp_45:  #231 (line in Coconut source)
                            _coconut_match_temp_51 = _coconut_self_match(_Num, _coconut_match_temp_44)  #231 (line in Coconut source)
                            _coconut_match_check_1 = True  #231 (line in Coconut source)
                        if _coconut_match_check_1:  #231 (line in Coconut source)
                            _coconut_match_check_1 = False  #231 (line in Coconut source)
                            if not _coconut_match_check_1 and not TYPE_CHECKING:  #231 (line in Coconut source)
                                if _coconut_match_temp_51:  #231 (line in Coconut source)
                                    raise _coconut.TypeError("too many positional args in class match (pattern requires 3; '_Num' only supports 1)")  #231 (line in Coconut source)
                                    _coconut_match_check_1 = True  #231 (line in Coconut source)

                            if not _coconut_match_check_1:  #231 (line in Coconut source)
                                _coconut_match_set_name_n = _coconut_sentinel  #231 (line in Coconut source)
                                _coconut_match_set_name_pad = _coconut_sentinel  #231 (line in Coconut source)
                                _coconut_match_set_name_default_width = _coconut_sentinel  #231 (line in Coconut source)
                                if not _coconut_match_temp_51:  #231 (line in Coconut source)
                                    _coconut_match_temp_52 = _coconut.getattr(_Num, '__match_args__', ())  # type: _coconut.typing.Any  #231 (line in Coconut source)
                                    if _coconut_type(_coconut_match_temp_52) is not _coconut.tuple:  #231 (line in Coconut source)
                                        raise _coconut.TypeError("_Num.__match_args__ must be a tuple")  #231 (line in Coconut source)
                                    if _coconut.len(_coconut_match_temp_52) < 3:  #231 (line in Coconut source)
                                        raise _coconut.TypeError("too many positional args in class match (pattern requires 3; '_Num' only supports %s)" % (_coconut.len(_coconut_match_temp_52),))  #231 (line in Coconut source)
                                    _coconut_match_temp_53 = _coconut.getattr(_coconut_match_temp_44, _coconut_match_temp_52[0], _coconut_sentinel)  #231 (line in Coconut source)
                                    _coconut_match_temp_54 = _coconut.getattr(_coconut_match_temp_44, _coconut_match_temp_52[1], _coconut_sentinel)  #231 (line in Coconut source)
                                    _coconut_match_temp_55 = _coconut.getattr(_coconut_match_temp_44, _coconut_match_temp_52[2], _coconut_sentinel)  #231 (line in Coconut source)
                                    if (_coconut_match_temp_53 is not _coconut_sentinel) and (_coconut_match_temp_54 is not _coconut_sentinel) and (_coconut_match_temp_55 is not _coconut_sentinel):  #231 (line in Coconut source)
                                        _coconut_match_set_name_n = _coconut_match_temp_53  #231 (line in Coconut source)
                                        _coconut_match_set_name_pad = _coconut_match_temp_54  #231 (line in Coconut source)
                                        _coconut_match_set_name_default_width = _coconut_match_temp_55  #231 (line in Coconut source)
                                        _coconut_match_check_1 = True  #231 (line in Coconut source)
                                if _coconut_match_check_1:  #231 (line in Coconut source)
                                    if _coconut_match_set_name_n is not _coconut_sentinel:  #231 (line in Coconut source)
                                        n = _coconut_match_set_name_n  #231 (line in Coconut source)
                                    if _coconut_match_set_name_pad is not _coconut_sentinel:  #231 (line in Coconut source)
                                        pad = _coconut_match_set_name_pad  #231 (line in Coconut source)
                                    if _coconut_match_set_name_default_width is not _coconut_sentinel:  #231 (line in Coconut source)
                                        default_width = _coconut_match_set_name_default_width  #231 (line in Coconut source)




                if _coconut_match_check_1:  #231 (line in Coconut source)
                    if _coconut_match_set_name_modifier is not _coconut_sentinel:  #231 (line in Coconut source)
                        modifier = _coconut_match_set_name_modifier  #231 (line in Coconut source)
                    if _coconut_match_set_name_width is not _coconut_sentinel:  #231 (line in Coconut source)
                        width = _coconut_match_set_name_width  #231 (line in Coconut source)

            if _coconut_match_check_1:  #231 (line in Coconut source)

                    digits = str(abs(n))  #232 (line in Coconut source)
                    padded = (digits if modifier == "-" else digits.rjust(int(width or default_width), " " if modifier == "_" else "0" if modifier == "0" else pad))  #233 (line in Coconut source)
                    return ("-" if n < 0 else "") + padded  #238 (line in Coconut source)



        if _coconut_match_check_1 is False:  #224 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _render:', _coconut_match_args)  #224 (line in Coconut source)




if TYPE_CHECKING:  #241 (line in Coconut source)
    @_coconut_tco  #241 (line in Coconut source)
    def _expand(m: _re.Match[str], locale: TimeLocale, parts: _Parts) -> str:  #241 (line in Coconut source)
        """The text that a match of _spec_re stands for."""  #241 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #241 (line in Coconut source)
else:  #241 (line in Coconut source)
    @_coconut_tco  #241 (line in Coconut source)
    @_coconut_mark_as_match  #242 (line in Coconut source)
    def _expand(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #241 (line in Coconut source)
        """The text that a match of _spec_re stands for."""  #241 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #241 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #241 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #241 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #241 (line in Coconut source)
        if TYPE_CHECKING:  #241 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #241 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #241 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #241 (line in Coconut source)
        if not _coconut_match_check_2:  #244 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #244 (line in Coconut source)
            _coconut_match_set_name_m = _coconut_sentinel  #244 (line in Coconut source)
            if TYPE_CHECKING:  #244 (line in Coconut source)
                m = _coconut_sentinel  #244 (line in Coconut source)
            if (_coconut_match_args_len == 3) and ("m" not in _coconut_match_kwargs):  #244 (line in Coconut source)
                _coconut_match_temp_56 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #244 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_temp_56  #244 (line in Coconut source)
                if not _coconut_match_kwargs:  #244 (line in Coconut source)
                    _coconut_match_check_2 = True  #244 (line in Coconut source)
            if _coconut_match_check_2:  #244 (line in Coconut source)
                if _coconut_match_set_name_m is not _coconut_sentinel:  #244 (line in Coconut source)
                    m = _coconut_match_set_name_m  #244 (line in Coconut source)
            if _coconut_match_check_2 and not (m.group(4) == "%"):  #244 (line in Coconut source)
                _coconut_match_check_2 = False  #244 (line in Coconut source)

            if _coconut_match_check_2:  #244 (line in Coconut source)

                    if TYPE_CHECKING:  #244 (line in Coconut source)
                        assert m.group(4) == "%"  #244 (line in Coconut source)
                    return "%"  #244 (line in Coconut source)

        if not _coconut_match_check_2:  #245 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #245 (line in Coconut source)
            _coconut_match_set_name_m = _coconut_sentinel  #245 (line in Coconut source)
            if TYPE_CHECKING:  #245 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #245 (line in Coconut source)
                m = _coconut_sentinel  #245 (line in Coconut source)
            if (_coconut_match_args_len == 3) and ("m" not in _coconut_match_kwargs):  #245 (line in Coconut source)
                _coconut_match_temp_57 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #245 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_temp_57  #245 (line in Coconut source)
                if not _coconut_match_kwargs:  #245 (line in Coconut source)
                    _coconut_match_check_2 = True  #245 (line in Coconut source)
            if _coconut_match_check_2:  #245 (line in Coconut source)
                if _coconut_match_set_name_m is not _coconut_sentinel:  #245 (line in Coconut source)
                    m = _coconut_match_set_name_m  #245 (line in Coconut source)
            if _coconut_match_check_2 and not (m.group(4) == "t"):  #245 (line in Coconut source)
                _coconut_match_check_2 = False  #245 (line in Coconut source)

            if _coconut_match_check_2:  #245 (line in Coconut source)

                    if TYPE_CHECKING:  #245 (line in Coconut source)
                        assert m.group(4) == "t"  #245 (line in Coconut source)
                    return "\t"  #245 (line in Coconut source)

        if not _coconut_match_check_2:  #246 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #246 (line in Coconut source)
            _coconut_match_set_name_m = _coconut_sentinel  #246 (line in Coconut source)
            if TYPE_CHECKING:  #246 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #246 (line in Coconut source)
                m = _coconut_sentinel  #246 (line in Coconut source)
            if (_coconut_match_args_len == 3) and ("m" not in _coconut_match_kwargs):  #246 (line in Coconut source)
                _coconut_match_temp_58 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #246 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_temp_58  #246 (line in Coconut source)
                if not _coconut_match_kwargs:  #246 (line in Coconut source)
                    _coconut_match_check_2 = True  #246 (line in Coconut source)
            if _coconut_match_check_2:  #246 (line in Coconut source)
                if _coconut_match_set_name_m is not _coconut_sentinel:  #246 (line in Coconut source)
                    m = _coconut_match_set_name_m  #246 (line in Coconut source)
            if _coconut_match_check_2 and not (m.group(4) == "n"):  #246 (line in Coconut source)
                _coconut_match_check_2 = False  #246 (line in Coconut source)

            if _coconut_match_check_2:  #246 (line in Coconut source)

                    if TYPE_CHECKING:  #246 (line in Coconut source)
                        assert m.group(4) == "n"  #246 (line in Coconut source)
                    return "\n"  #246 (line in Coconut source)

        if not _coconut_match_check_2:  #247 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #247 (line in Coconut source)
            _coconut_match_set_name_m = _coconut_sentinel  #247 (line in Coconut source)
            _coconut_match_set_name_parts = _coconut_sentinel  #247 (line in Coconut source)
            if TYPE_CHECKING:  #247 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #247 (line in Coconut source)
                m = _coconut_sentinel  #247 (line in Coconut source)
                parts = _coconut_sentinel  #247 (line in Coconut source)
            if (2 <= _coconut_match_args_len <= 3) and ("m" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("parts" in _coconut_match_kwargs)):  #247 (line in Coconut source)
                _coconut_match_temp_59 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #247 (line in Coconut source)
                _coconut_match_temp_60 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("parts")  #247 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_temp_59  #247 (line in Coconut source)
                _coconut_match_set_name_parts = _coconut_match_temp_60  #247 (line in Coconut source)
                if not _coconut_match_kwargs:  #247 (line in Coconut source)
                    _coconut_match_check_2 = True  #247 (line in Coconut source)
            if _coconut_match_check_2:  #247 (line in Coconut source)
                if _coconut_match_set_name_m is not _coconut_sentinel:  #247 (line in Coconut source)
                    m = _coconut_match_set_name_m  #247 (line in Coconut source)
                if _coconut_match_set_name_parts is not _coconut_sentinel:  #247 (line in Coconut source)
                    parts = _coconut_match_set_name_parts  #247 (line in Coconut source)
            if _coconut_match_check_2 and not (m.group(3) == "E" and m.group(4) == "z"):  #247 (line in Coconut source)
                _coconut_match_check_2 = False  #247 (line in Coconut source)

            if _coconut_match_check_2:  #247 (line in Coconut source)

                    if TYPE_CHECKING:  #247 (line in Coconut source)
                        assert m.group(3) == "E" and m.group(4) == "z"  #247 (line in Coconut source)
                    return _coconut_tail_call_of(timeZoneOffsetString_)(":", parts.zone)  #247 (line in Coconut source)

        if not _coconut_match_check_2:  #248 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #248 (line in Coconut source)
            _coconut_match_set_name_m = _coconut_sentinel  #248 (line in Coconut source)
            _coconut_match_set_name_locale = _coconut_sentinel  #248 (line in Coconut source)
            _coconut_match_set_name_parts = _coconut_sentinel  #248 (line in Coconut source)
            if TYPE_CHECKING:  #248 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #248 (line in Coconut source)
                m = _coconut_sentinel  #248 (line in Coconut source)
                locale = _coconut_sentinel  #248 (line in Coconut source)
                parts = _coconut_sentinel  #248 (line in Coconut source)
            if (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("locale" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("parts" in _coconut_match_kwargs)):  #248 (line in Coconut source)
                _coconut_match_temp_61 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #248 (line in Coconut source)
                _coconut_match_temp_62 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("locale")  #248 (line in Coconut source)
                _coconut_match_temp_63 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("parts")  #248 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_temp_61  #248 (line in Coconut source)
                _coconut_match_set_name_locale = _coconut_match_temp_62  #248 (line in Coconut source)
                _coconut_match_set_name_parts = _coconut_match_temp_63  #248 (line in Coconut source)
                if not _coconut_match_kwargs:  #248 (line in Coconut source)
                    _coconut_match_check_2 = True  #248 (line in Coconut source)
            if _coconut_match_check_2:  #248 (line in Coconut source)
                if _coconut_match_set_name_m is not _coconut_sentinel:  #248 (line in Coconut source)
                    m = _coconut_match_set_name_m  #248 (line in Coconut source)
                if _coconut_match_set_name_locale is not _coconut_sentinel:  #248 (line in Coconut source)
                    locale = _coconut_match_set_name_locale  #248 (line in Coconut source)
                if _coconut_match_set_name_parts is not _coconut_sentinel:  #248 (line in Coconut source)
                    parts = _coconut_match_set_name_parts  #248 (line in Coconut source)
            if _coconut_match_check_2 and not (m.group(4) in _specs):  #248 (line in Coconut source)
                _coconut_match_check_2 = False  #248 (line in Coconut source)

            if _coconut_match_check_2:  #248 (line in Coconut source)

                    if TYPE_CHECKING:  #248 (line in Coconut source)
                        assert m.group(4) in _specs  #248 (line in Coconut source)
                    return _coconut_tail_call_of(_render)(_specs[m.group(4)](parts, locale), m.group(1), m.group(2), locale, parts)  #248 (line in Coconut source)

        if not _coconut_match_check_2:  #251 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #251 (line in Coconut source)
            _coconut_match_set_name_m = _coconut_sentinel  #251 (line in Coconut source)
            if TYPE_CHECKING:  #251 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #251 (line in Coconut source)
                m = _coconut_sentinel  #251 (line in Coconut source)
            if (_coconut_match_args_len == 3) and ("m" not in _coconut_match_kwargs):  #251 (line in Coconut source)
                _coconut_match_temp_64 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #251 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_temp_64  #251 (line in Coconut source)
                if not _coconut_match_kwargs:  #251 (line in Coconut source)
                    _coconut_match_check_2 = True  #251 (line in Coconut source)
            if _coconut_match_check_2:  #251 (line in Coconut source)
                if _coconut_match_set_name_m is not _coconut_sentinel:  #251 (line in Coconut source)
                    m = _coconut_match_set_name_m  #251 (line in Coconut source)

            if _coconut_match_check_2:  #251 (line in Coconut source)

                    raise ValueError("formatTime: unknown specifier {_coconut_format_0!r}".format(_coconut_format_0=(m.group(0))))  #252 (line in Coconut source)



        if _coconut_match_check_2 is False:  #241 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _expand:', _coconut_match_args)  #241 (line in Coconut source)




@_coconut_tco  #255 (line in Coconut source)
def _format(locale: TimeLocale, fmt: str, parts: _Parts) -> str:  #255 (line in Coconut source)
    return _coconut_tail_call_of(_spec_re.sub)(lambda m: _expand(m, locale, parts), fmt)  #256 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_format)  #255 (line in Coconut source)


@_coconut_tco  #259 (line in Coconut source)
def formatTime(locale: TimeLocale, fmt: str, t: T.Any) -> str:  #259 (line in Coconut source)
    """
    formatTime :: FormatTime t => TimeLocale -> String -> t -> String
    -- formats a Day, TimeOfDay, LocalTime, TimeZone, ZonedTime, or UTCTime
    --  (a UTCTime is in the UTC zone)
    """  #264 (line in Coconut source)
    return _coconut_tail_call_of(_format)(locale, fmt, _parts(t))  #265 (line in Coconut source)


# Parsing:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(formatTime)  #259 (line in Coconut source)


def _names_re(names: _coconut.typing.Iterable[str]) -> str:  #271 (line in Coconut source)
    return "(" + "|".join((_re.escape(n) for n in sorted(names, key=len, reverse=True))) + ")"  #271 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_names_re)  #271 (line in Coconut source)


def _parse_res(locale: TimeLocale) -> T.Dict[str, str]:  #274 (line in Coconut source)
    """The regular expression each specifier matches."""  #275 (line in Coconut source)
    return {"z": r"([+-]\d\d:?\d\d)", "Z": r"([+-]\d\d:?\d\d|[A-Za-z]+)", "P": _names_re((n.lower() for n in locale.amPm)), "p": _names_re(locale.amPm), "H": r"(\d\d?)", "k": r"( ?\d\d?)", "I": r"(\d\d?)", "l": r"( ?\d\d?)", "M": r"(\d\d?)", "S": r"(\d\d?)", "q": r"(\d{1,12})", "Q": r"((?:\.\d*)?)", "s": r"(-?\d+)", "Y": r"(-?\d{1,})", "y": r"(\d\d)", "C": r"(-?\d{1,2})", "G": r"(-?\d{1,})", "g": r"(\d\d)", "f": r"(-?\d{1,2})", "B": _names_re((n for n, _ in locale.months)), "b": _names_re((a for _, a in locale.months)), "h": _names_re((a for _, a in locale.months)), "m": r"(\d\d?)", "d": r"(\d\d?)", "e": r"( ?\d\d?)", "j": r"(\d{1,3})", "V": r"(\d\d?)", "u": r"([1-7])", "a": _names_re((a for _, a in locale.wDays)), "A": _names_re((n for n, _ in locale.wDays)), "U": r"(\d\d?)", "w": r"([0-6])", "W": r"(\d\d?)"}  #276 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_res)  #274 (line in Coconut source)


@_coconut_tco  #301 (line in Coconut source)
def _expand_subs(locale: TimeLocale, fmt: str) -> str:  #301 (line in Coconut source)
    """fmt with %c, %R, %T, %X, %r, %D, %F, and %x replaced by what they stand for."""  #302 (line in Coconut source)
    expanded = _re.sub(r"%([-_0^#]?)(\d*)([cRTXrDFx])", lambda m: _specs[m.group(3)](_Parts(None, None, None, None), locale).fmt, fmt)  #303 (line in Coconut source)
    if expanded == fmt:  #306 (line in Coconut source)
        return expanded  #306 (line in Coconut source)
    return _coconut_tail_call_of(_expand_subs)(locale, expanded)  #306 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_expand_subs)  #301 (line in Coconut source)


def _format_re(locale: TimeLocale, fmt: str) -> (_coconut.typing.Tuple[str, T.List[str]]):  #309 (line in Coconut source)
    """A regular expression for fmt, and the specifier letter of each of its groups."""  #310 (line in Coconut source)
    res = _parse_res(locale)  #311 (line in Coconut source)
    pieces: T.List[(_coconut.typing.Tuple[str, _coconut.typing.Optional[str]])] = [_piece(m, res) for m in _re.finditer(r"%[-_0^#]?\d*E?.|\s+|[^%\s]+", _expand_subs(locale, fmt), _re.DOTALL)]  #312 (line in Coconut source)
    return ("".join((r for r, _ in pieces)), [c for _, c in pieces if c is not None])  #313 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_format_re)  #309 (line in Coconut source)


if TYPE_CHECKING:  #316 (line in Coconut source)
    def _piece(m: _re.Match[str], res: T.Dict[str, str]) -> (_coconut.typing.Tuple[str, _coconut.typing.Optional[str]]):  #316 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #316 (line in Coconut source)
else:  #316 (line in Coconut source)
    @_coconut_mark_as_match  #316 (line in Coconut source)
    def _piece(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #316 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #316 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #316 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #316 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #316 (line in Coconut source)
        if TYPE_CHECKING:  #316 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #316 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #316 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #316 (line in Coconut source)
        if not _coconut_match_check_3:  #318 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #318 (line in Coconut source)
            _coconut_match_set_name_m = _coconut_sentinel  #318 (line in Coconut source)
            if TYPE_CHECKING:  #318 (line in Coconut source)
                m = _coconut_sentinel  #318 (line in Coconut source)
            if (_coconut_match_args_len == 2) and ("m" not in _coconut_match_kwargs):  #318 (line in Coconut source)
                _coconut_match_temp_65 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #318 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_temp_65  #318 (line in Coconut source)
                if not _coconut_match_kwargs:  #318 (line in Coconut source)
                    _coconut_match_check_3 = True  #318 (line in Coconut source)
            if _coconut_match_check_3:  #318 (line in Coconut source)
                if _coconut_match_set_name_m is not _coconut_sentinel:  #318 (line in Coconut source)
                    m = _coconut_match_set_name_m  #318 (line in Coconut source)
            if _coconut_match_check_3 and not (m.group(0).isspace() or m.group(0) in ("%t", "%n")):  #318 (line in Coconut source)
                _coconut_match_check_3 = False  #318 (line in Coconut source)

            if _coconut_match_check_3:  #318 (line in Coconut source)

                    if TYPE_CHECKING:  #318 (line in Coconut source)
                        assert m.group(0).isspace() or m.group(0) in ("%t", "%n")  #318 (line in Coconut source)
                    return (r"\s*", None)  #318 (line in Coconut source)

        if not _coconut_match_check_3:  #319 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #319 (line in Coconut source)
            _coconut_match_set_name_m = _coconut_sentinel  #319 (line in Coconut source)
            if TYPE_CHECKING:  #319 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #319 (line in Coconut source)
                m = _coconut_sentinel  #319 (line in Coconut source)
            if (_coconut_match_args_len == 2) and ("m" not in _coconut_match_kwargs):  #319 (line in Coconut source)
                _coconut_match_temp_66 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #319 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_temp_66  #319 (line in Coconut source)
                if not _coconut_match_kwargs:  #319 (line in Coconut source)
                    _coconut_match_check_3 = True  #319 (line in Coconut source)
            if _coconut_match_check_3:  #319 (line in Coconut source)
                if _coconut_match_set_name_m is not _coconut_sentinel:  #319 (line in Coconut source)
                    m = _coconut_match_set_name_m  #319 (line in Coconut source)
            if _coconut_match_check_3 and not (m.group(0) == "%%"):  #319 (line in Coconut source)
                _coconut_match_check_3 = False  #319 (line in Coconut source)

            if _coconut_match_check_3:  #319 (line in Coconut source)

                    if TYPE_CHECKING:  #319 (line in Coconut source)
                        assert m.group(0) == "%%"  #319 (line in Coconut source)
                    return ("%", None)  #319 (line in Coconut source)

        if not _coconut_match_check_3:  #320 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #320 (line in Coconut source)
            _coconut_match_set_name_m = _coconut_sentinel  #320 (line in Coconut source)
            _coconut_match_set_name_res = _coconut_sentinel  #320 (line in Coconut source)
            if TYPE_CHECKING:  #320 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #320 (line in Coconut source)
                m = _coconut_sentinel  #320 (line in Coconut source)
                res = _coconut_sentinel  #320 (line in Coconut source)
            if (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("res" in _coconut_match_kwargs)):  #320 (line in Coconut source)
                _coconut_match_temp_67 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #320 (line in Coconut source)
                _coconut_match_temp_68 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("res")  #320 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_temp_67  #320 (line in Coconut source)
                _coconut_match_set_name_res = _coconut_match_temp_68  #320 (line in Coconut source)
                if not _coconut_match_kwargs:  #320 (line in Coconut source)
                    _coconut_match_check_3 = True  #320 (line in Coconut source)
            if _coconut_match_check_3:  #320 (line in Coconut source)
                if _coconut_match_set_name_m is not _coconut_sentinel:  #320 (line in Coconut source)
                    m = _coconut_match_set_name_m  #320 (line in Coconut source)
                if _coconut_match_set_name_res is not _coconut_sentinel:  #320 (line in Coconut source)
                    res = _coconut_match_set_name_res  #320 (line in Coconut source)
            if _coconut_match_check_3 and not (m.group(0).startswith("%") and m.group(0)[-1] in res):  #320 (line in Coconut source)
                _coconut_match_check_3 = False  #320 (line in Coconut source)

            if _coconut_match_check_3:  #320 (line in Coconut source)

                    if TYPE_CHECKING:  #320 (line in Coconut source)
                        assert m.group(0).startswith("%") and m.group(0)[-1] in res  #320 (line in Coconut source)
                    return (res[m.group(0)[-1]], m.group(0)[-1])  #320 (line in Coconut source)

        if not _coconut_match_check_3:  #321 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #321 (line in Coconut source)
            _coconut_match_set_name_m = _coconut_sentinel  #321 (line in Coconut source)
            if TYPE_CHECKING:  #321 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #321 (line in Coconut source)
                m = _coconut_sentinel  #321 (line in Coconut source)
            if (_coconut_match_args_len == 2) and ("m" not in _coconut_match_kwargs):  #321 (line in Coconut source)
                _coconut_match_temp_69 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #321 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_temp_69  #321 (line in Coconut source)
                if not _coconut_match_kwargs:  #321 (line in Coconut source)
                    _coconut_match_check_3 = True  #321 (line in Coconut source)
            if _coconut_match_check_3:  #321 (line in Coconut source)
                if _coconut_match_set_name_m is not _coconut_sentinel:  #321 (line in Coconut source)
                    m = _coconut_match_set_name_m  #321 (line in Coconut source)
            if _coconut_match_check_3 and not (m.group(0).startswith("%")):  #321 (line in Coconut source)
                _coconut_match_check_3 = False  #321 (line in Coconut source)

            if _coconut_match_check_3:  #321 (line in Coconut source)

                    if TYPE_CHECKING:  #321 (line in Coconut source)
                        assert m.group(0).startswith("%")  #321 (line in Coconut source)
                    raise ValueError("parseTimeM: unknown specifier {_coconut_format_0!r}".format(_coconut_format_0=(m.group(0))))  #322 (line in Coconut source)

        if not _coconut_match_check_3:  #323 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #323 (line in Coconut source)
            _coconut_match_set_name_m = _coconut_sentinel  #323 (line in Coconut source)
            if TYPE_CHECKING:  #323 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #323 (line in Coconut source)
                m = _coconut_sentinel  #323 (line in Coconut source)
            if (_coconut_match_args_len == 2) and ("m" not in _coconut_match_kwargs):  #323 (line in Coconut source)
                _coconut_match_temp_70 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #323 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_temp_70  #323 (line in Coconut source)
                if not _coconut_match_kwargs:  #323 (line in Coconut source)
                    _coconut_match_check_3 = True  #323 (line in Coconut source)
            if _coconut_match_check_3:  #323 (line in Coconut source)
                if _coconut_match_set_name_m is not _coconut_sentinel:  #323 (line in Coconut source)
                    m = _coconut_match_set_name_m  #323 (line in Coconut source)

            if _coconut_match_check_3:  #323 (line in Coconut source)

                    return (_re.escape(m.group(0)), None)  #323 (line in Coconut source)



        if _coconut_match_check_3 is False:  #316 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _piece:', _coconut_match_args)  #316 (line in Coconut source)




def _lookup(fields: T.Dict[str, str], *letters: str) -> _coconut.typing.Optional[str]:  #326 (line in Coconut source)
    """The text parsed for the first of letters that was parsed."""  #327 (line in Coconut source)
    return next((fields[c] for c in letters if c in fields), None)  #328 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_lookup)  #326 (line in Coconut source)


@_coconut_tco  #331 (line in Coconut source)
def _index_of(name: str, names: _coconut.typing.Iterable[str]) -> int:  #331 (line in Coconut source)
    return _coconut_tail_call_of([n.lower() for n in names].index)(name.lower())  #331 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_index_of)  #331 (line in Coconut source)


if TYPE_CHECKING:  #334 (line in Coconut source)
    @_coconut_tco  #334 (line in Coconut source)
    def _zone(fields: T.Dict[str, str], locale: TimeLocale) -> _coconut.typing.Optional[TimeZone]:  #334 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #334 (line in Coconut source)
else:  #334 (line in Coconut source)
    @_coconut_tco  #334 (line in Coconut source)
    @_coconut_mark_as_match  #335 (line in Coconut source)
    def _zone(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #334 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #334 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #334 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #334 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #334 (line in Coconut source)
        if TYPE_CHECKING:  #334 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #334 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #334 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #334 (line in Coconut source)
        if not _coconut_match_check_4:  #336 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #336 (line in Coconut source)
            _coconut_match_set_name_fields = _coconut_sentinel  #336 (line in Coconut source)
            if TYPE_CHECKING:  #336 (line in Coconut source)
                fields = _coconut_sentinel  #336 (line in Coconut source)
            if (_coconut_match_args_len == 2) and ("fields" not in _coconut_match_kwargs):  #336 (line in Coconut source)
                _coconut_match_temp_71 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("fields")  #336 (line in Coconut source)
                _coconut_match_set_name_fields = _coconut_match_temp_71  #336 (line in Coconut source)
                if not _coconut_match_kwargs:  #336 (line in Coconut source)
                    _coconut_match_check_4 = True  #336 (line in Coconut source)
            if _coconut_match_check_4:  #336 (line in Coconut source)
                if _coconut_match_set_name_fields is not _coconut_sentinel:  #336 (line in Coconut source)
                    fields = _coconut_match_set_name_fields  #336 (line in Coconut source)
            if _coconut_match_check_4 and not ("z" in fields or ("Z" in fields and fields["Z"][0] in "+-")):  #336 (line in Coconut source)
                _coconut_match_check_4 = False  #336 (line in Coconut source)

            if _coconut_match_check_4:  #336 (line in Coconut source)

                    if TYPE_CHECKING:  #336 (line in Coconut source)
                        assert "z" in fields or ("Z" in fields and fields["Z"][0] in "+-")  #336 (line in Coconut source)
                    text = (fields.get("z") or fields["Z"]).replace(":", "")  #337 (line in Coconut source)
                    return _coconut_tail_call_of(minutesToTimeZone)((-1 if text[0] == "-" else 1) * (int(text[1:3]) * 60 + int(text[3:5])))  #338 (line in Coconut source)

        if not _coconut_match_check_4:  #339 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #339 (line in Coconut source)
            _coconut_match_set_name_fields = _coconut_sentinel  #339 (line in Coconut source)
            _coconut_match_set_name_locale = _coconut_sentinel  #339 (line in Coconut source)
            if TYPE_CHECKING:  #339 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #339 (line in Coconut source)
                fields = _coconut_sentinel  #339 (line in Coconut source)
                locale = _coconut_sentinel  #339 (line in Coconut source)
            if (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("fields" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("locale" in _coconut_match_kwargs)):  #339 (line in Coconut source)
                _coconut_match_temp_72 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("fields")  #339 (line in Coconut source)
                _coconut_match_temp_73 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("locale")  #339 (line in Coconut source)
                _coconut_match_set_name_fields = _coconut_match_temp_72  #339 (line in Coconut source)
                _coconut_match_set_name_locale = _coconut_match_temp_73  #339 (line in Coconut source)
                if not _coconut_match_kwargs:  #339 (line in Coconut source)
                    _coconut_match_check_4 = True  #339 (line in Coconut source)
            if _coconut_match_check_4:  #339 (line in Coconut source)
                if _coconut_match_set_name_fields is not _coconut_sentinel:  #339 (line in Coconut source)
                    fields = _coconut_match_set_name_fields  #339 (line in Coconut source)
                if _coconut_match_set_name_locale is not _coconut_sentinel:  #339 (line in Coconut source)
                    locale = _coconut_match_set_name_locale  #339 (line in Coconut source)
            if _coconut_match_check_4 and not ("Z" in fields):  #339 (line in Coconut source)
                _coconut_match_check_4 = False  #339 (line in Coconut source)

            if _coconut_match_check_4:  #339 (line in Coconut source)

                    if TYPE_CHECKING:  #339 (line in Coconut source)
                        assert "Z" in fields  #339 (line in Coconut source)
                    name = fields["Z"]  #340 (line in Coconut source)
                    return utc if name.upper() in ("UTC", "Z") else next((tz for tz in locale.knownTimeZones if tz.timeZoneName == name), None)  #341 (line in Coconut source)

        if not _coconut_match_check_4:  #344 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #344 (line in Coconut source)
            if TYPE_CHECKING:  #344 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #344 (line in Coconut source)
            if _coconut_match_args_len == 2:  #344 (line in Coconut source)
                if not _coconut_match_kwargs:  #344 (line in Coconut source)
                    _coconut_match_check_4 = True  #344 (line in Coconut source)

            if _coconut_match_check_4:  #344 (line in Coconut source)

                    return None  #344 (line in Coconut source)



        if _coconut_match_check_4 is False:  #334 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _zone:', _coconut_match_args)  #334 (line in Coconut source)




if TYPE_CHECKING:  #347 (line in Coconut source)
    def _year(fields: T.Dict[str, str]) -> int:  #347 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #347 (line in Coconut source)
else:  #347 (line in Coconut source)
    @_coconut_mark_as_match  #347 (line in Coconut source)
    def _year(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #347 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #347 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #347 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #347 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #347 (line in Coconut source)
        if TYPE_CHECKING:  #347 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #347 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #347 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #347 (line in Coconut source)
        if not _coconut_match_check_5:  #349 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #349 (line in Coconut source)
            _coconut_match_set_name_fields = _coconut_sentinel  #349 (line in Coconut source)
            if TYPE_CHECKING:  #349 (line in Coconut source)
                fields = _coconut_sentinel  #349 (line in Coconut source)
            if (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("fields" in _coconut_match_kwargs)):  #349 (line in Coconut source)
                _coconut_match_temp_74 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("fields")  #349 (line in Coconut source)
                _coconut_match_set_name_fields = _coconut_match_temp_74  #349 (line in Coconut source)
                if not _coconut_match_kwargs:  #349 (line in Coconut source)
                    _coconut_match_check_5 = True  #349 (line in Coconut source)
            if _coconut_match_check_5:  #349 (line in Coconut source)
                if _coconut_match_set_name_fields is not _coconut_sentinel:  #349 (line in Coconut source)
                    fields = _coconut_match_set_name_fields  #349 (line in Coconut source)
            if _coconut_match_check_5 and not ("Y" in fields):  #349 (line in Coconut source)
                _coconut_match_check_5 = False  #349 (line in Coconut source)

            if _coconut_match_check_5:  #349 (line in Coconut source)

                    if TYPE_CHECKING:  #349 (line in Coconut source)
                        assert "Y" in fields  #349 (line in Coconut source)
                    return int(fields["Y"])  #349 (line in Coconut source)

        if not _coconut_match_check_5:  #350 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #350 (line in Coconut source)
            _coconut_match_set_name_fields = _coconut_sentinel  #350 (line in Coconut source)
            if TYPE_CHECKING:  #350 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #350 (line in Coconut source)
                fields = _coconut_sentinel  #350 (line in Coconut source)
            if (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("fields" in _coconut_match_kwargs)):  #350 (line in Coconut source)
                _coconut_match_temp_75 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("fields")  #350 (line in Coconut source)
                _coconut_match_set_name_fields = _coconut_match_temp_75  #350 (line in Coconut source)
                if not _coconut_match_kwargs:  #350 (line in Coconut source)
                    _coconut_match_check_5 = True  #350 (line in Coconut source)
            if _coconut_match_check_5:  #350 (line in Coconut source)
                if _coconut_match_set_name_fields is not _coconut_sentinel:  #350 (line in Coconut source)
                    fields = _coconut_match_set_name_fields  #350 (line in Coconut source)
            if _coconut_match_check_5 and not ("y" in fields):  #350 (line in Coconut source)
                _coconut_match_check_5 = False  #350 (line in Coconut source)

            if _coconut_match_check_5:  #350 (line in Coconut source)

                    if TYPE_CHECKING:  #350 (line in Coconut source)
                        assert "y" in fields  #350 (line in Coconut source)
                    return int(fields.get("C", "19" if int(fields["y"]) >= 69 else "20")) * 100 + int(fields["y"])  #350 (line in Coconut source)

        if not _coconut_match_check_5:  #353 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #353 (line in Coconut source)
            _coconut_match_set_name_fields = _coconut_sentinel  #353 (line in Coconut source)
            if TYPE_CHECKING:  #353 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #353 (line in Coconut source)
                fields = _coconut_sentinel  #353 (line in Coconut source)
            if (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("fields" in _coconut_match_kwargs)):  #353 (line in Coconut source)
                _coconut_match_temp_76 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("fields")  #353 (line in Coconut source)
                _coconut_match_set_name_fields = _coconut_match_temp_76  #353 (line in Coconut source)
                if not _coconut_match_kwargs:  #353 (line in Coconut source)
                    _coconut_match_check_5 = True  #353 (line in Coconut source)
            if _coconut_match_check_5:  #353 (line in Coconut source)
                if _coconut_match_set_name_fields is not _coconut_sentinel:  #353 (line in Coconut source)
                    fields = _coconut_match_set_name_fields  #353 (line in Coconut source)
            if _coconut_match_check_5 and not ("C" in fields):  #353 (line in Coconut source)
                _coconut_match_check_5 = False  #353 (line in Coconut source)

            if _coconut_match_check_5:  #353 (line in Coconut source)

                    if TYPE_CHECKING:  #353 (line in Coconut source)
                        assert "C" in fields  #353 (line in Coconut source)
                    return int(fields["C"]) * 100  #353 (line in Coconut source)

        if not _coconut_match_check_5:  #354 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #354 (line in Coconut source)
            if TYPE_CHECKING:  #354 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #354 (line in Coconut source)
            if _coconut_match_args_len == 1:  #354 (line in Coconut source)
                if not _coconut_match_kwargs:  #354 (line in Coconut source)
                    _coconut_match_check_5 = True  #354 (line in Coconut source)

            if _coconut_match_check_5:  #354 (line in Coconut source)

                    return 1970  #354 (line in Coconut source)



        if _coconut_match_check_5 is False:  #347 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _year:', _coconut_match_args)  #347 (line in Coconut source)




if TYPE_CHECKING:  #357 (line in Coconut source)
    @_coconut_tco  #357 (line in Coconut source)
    def _day(fields: T.Dict[str, str], locale: TimeLocale) -> Maybe:  #357 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #357 (line in Coconut source)
else:  #357 (line in Coconut source)
    @_coconut_tco  #357 (line in Coconut source)
    @_coconut_mark_as_match  #358 (line in Coconut source)
    def _day(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #357 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #357 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #357 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #357 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #357 (line in Coconut source)
        if TYPE_CHECKING:  #357 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #357 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #357 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #357 (line in Coconut source)
        if not _coconut_match_check_6:  #359 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #359 (line in Coconut source)
            _coconut_match_set_name_fields = _coconut_sentinel  #359 (line in Coconut source)
            if TYPE_CHECKING:  #359 (line in Coconut source)
                fields = _coconut_sentinel  #359 (line in Coconut source)
            if (_coconut_match_args_len == 2) and ("fields" not in _coconut_match_kwargs):  #359 (line in Coconut source)
                _coconut_match_temp_77 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("fields")  #359 (line in Coconut source)
                _coconut_match_set_name_fields = _coconut_match_temp_77  #359 (line in Coconut source)
                if not _coconut_match_kwargs:  #359 (line in Coconut source)
                    _coconut_match_check_6 = True  #359 (line in Coconut source)
            if _coconut_match_check_6:  #359 (line in Coconut source)
                if _coconut_match_set_name_fields is not _coconut_sentinel:  #359 (line in Coconut source)
                    fields = _coconut_match_set_name_fields  #359 (line in Coconut source)
            if _coconut_match_check_6 and not ("G" in fields or "V" in fields):  #359 (line in Coconut source)
                _coconut_match_check_6 = False  #359 (line in Coconut source)

            if _coconut_match_check_6:  #359 (line in Coconut source)

                    if TYPE_CHECKING:  #359 (line in Coconut source)
                        assert "G" in fields or "V" in fields  #359 (line in Coconut source)
                    year = (int(fields["G"]) if "G" in fields else int(fields.get("f", "19" if int(fields.get("g", "70")) >= 69 else "20")) * 100 + int(fields.get("g", "70")))  #360 (line in Coconut source)
                    return _coconut_tail_call_of(Just)(fromWeekDate(year, int(fields.get("V", "1")), int(fields.get("u", "1"))))  #366 (line in Coconut source)

        if not _coconut_match_check_6:  #367 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #367 (line in Coconut source)
            _coconut_match_set_name_fields = _coconut_sentinel  #367 (line in Coconut source)
            if TYPE_CHECKING:  #367 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #367 (line in Coconut source)
                fields = _coconut_sentinel  #367 (line in Coconut source)
            if (_coconut_match_args_len == 2) and ("fields" not in _coconut_match_kwargs):  #367 (line in Coconut source)
                _coconut_match_temp_78 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("fields")  #367 (line in Coconut source)
                _coconut_match_set_name_fields = _coconut_match_temp_78  #367 (line in Coconut source)
                if not _coconut_match_kwargs:  #367 (line in Coconut source)
                    _coconut_match_check_6 = True  #367 (line in Coconut source)
            if _coconut_match_check_6:  #367 (line in Coconut source)
                if _coconut_match_set_name_fields is not _coconut_sentinel:  #367 (line in Coconut source)
                    fields = _coconut_match_set_name_fields  #367 (line in Coconut source)
            if _coconut_match_check_6 and not ("j" in fields):  #367 (line in Coconut source)
                _coconut_match_check_6 = False  #367 (line in Coconut source)

            if _coconut_match_check_6:  #367 (line in Coconut source)

                    if TYPE_CHECKING:  #367 (line in Coconut source)
                        assert "j" in fields  #367 (line in Coconut source)
                    return _coconut_tail_call_of(fromOrdinalDateValid)(_year(fields), int(fields["j"]))  #367 (line in Coconut source)

        if not _coconut_match_check_6:  #368 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #368 (line in Coconut source)
            _coconut_match_set_name_fields = _coconut_sentinel  #368 (line in Coconut source)
            _coconut_match_set_name_locale = _coconut_sentinel  #368 (line in Coconut source)
            if TYPE_CHECKING:  #368 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #368 (line in Coconut source)
                fields = _coconut_sentinel  #368 (line in Coconut source)
                locale = _coconut_sentinel  #368 (line in Coconut source)
            if (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("fields" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("locale" in _coconut_match_kwargs)):  #368 (line in Coconut source)
                _coconut_match_temp_79 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("fields")  #368 (line in Coconut source)
                _coconut_match_temp_80 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("locale")  #368 (line in Coconut source)
                _coconut_match_set_name_fields = _coconut_match_temp_79  #368 (line in Coconut source)
                _coconut_match_set_name_locale = _coconut_match_temp_80  #368 (line in Coconut source)
                if not _coconut_match_kwargs:  #368 (line in Coconut source)
                    _coconut_match_check_6 = True  #368 (line in Coconut source)
            if _coconut_match_check_6:  #368 (line in Coconut source)
                if _coconut_match_set_name_fields is not _coconut_sentinel:  #368 (line in Coconut source)
                    fields = _coconut_match_set_name_fields  #368 (line in Coconut source)
                if _coconut_match_set_name_locale is not _coconut_sentinel:  #368 (line in Coconut source)
                    locale = _coconut_match_set_name_locale  #368 (line in Coconut source)

            if _coconut_match_check_6:  #368 (line in Coconut source)

                    month = (_index_of(fields["B"], [n for n, _ in locale.months]) + 1 if "B" in fields else _index_of(_lookup(fields, "b", "h") or "", [a for _, a in locale.months]) + 1 if "b" in fields or "h" in fields else int(fields.get("m", "1")))  #369 (line in Coconut source)
                    return _coconut_tail_call_of(fromGregorianValid)(_year(fields), month, int(_lookup(fields, "d", "e") or "1"))  #376 (line in Coconut source)



        if _coconut_match_check_6 is False:  #357 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _day:', _coconut_match_args)  #357 (line in Coconut source)




def _seconds(fields: T.Dict[str, str]) -> _Fraction:  #379 (line in Coconut source)
    _coconut_where_digits_0 = fields["q"] if "q" in fields else fields.get("Q", "").lstrip(".")  #381 (line in Coconut source)
    _coconut_where_fraction_0 = _Fraction(int(_coconut_where_digits_0[:12].ljust(12, "0")), _PICO) if _coconut_where_digits_0 else _Fraction(0)  #382 (line in Coconut source)


    return _Fraction(int(fields.get("S", "0"))) + _coconut_where_fraction_0  #380 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_seconds)  #379 (line in Coconut source)


if TYPE_CHECKING:  #385 (line in Coconut source)
    @_coconut_tco  #385 (line in Coconut source)
    def _time_of_day(fields: T.Dict[str, str], locale: TimeLocale) -> Maybe:  #385 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #385 (line in Coconut source)
else:  #385 (line in Coconut source)
    @_coconut_tco  #385 (line in Coconut source)
    @_coconut_mark_as_match  #386 (line in Coconut source)
    def _time_of_day(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #385 (line in Coconut source)

        _coconut_match_check_7 = False  # type: _coconut.bool  #385 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #385 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #385 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #385 (line in Coconut source)
        if TYPE_CHECKING:  #385 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #385 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #385 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #385 (line in Coconut source)
        if not _coconut_match_check_7:  #387 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #387 (line in Coconut source)
            _coconut_match_set_name_fields = _coconut_sentinel  #387 (line in Coconut source)
            _coconut_match_set_name_locale = _coconut_sentinel  #387 (line in Coconut source)
            if TYPE_CHECKING:  #387 (line in Coconut source)
                fields = _coconut_sentinel  #387 (line in Coconut source)
                locale = _coconut_sentinel  #387 (line in Coconut source)
            if (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("fields" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("locale" in _coconut_match_kwargs)):  #387 (line in Coconut source)
                _coconut_match_temp_81 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("fields")  #387 (line in Coconut source)
                _coconut_match_temp_82 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("locale")  #387 (line in Coconut source)
                _coconut_match_set_name_fields = _coconut_match_temp_81  #387 (line in Coconut source)
                _coconut_match_set_name_locale = _coconut_match_temp_82  #387 (line in Coconut source)
                if not _coconut_match_kwargs:  #387 (line in Coconut source)
                    _coconut_match_check_7 = True  #387 (line in Coconut source)
            if _coconut_match_check_7:  #387 (line in Coconut source)
                if _coconut_match_set_name_fields is not _coconut_sentinel:  #387 (line in Coconut source)
                    fields = _coconut_match_set_name_fields  #387 (line in Coconut source)
                if _coconut_match_set_name_locale is not _coconut_sentinel:  #387 (line in Coconut source)
                    locale = _coconut_match_set_name_locale  #387 (line in Coconut source)
            if _coconut_match_check_7 and not ("p" in fields or "P" in fields):  #387 (line in Coconut source)
                _coconut_match_check_7 = False  #387 (line in Coconut source)

            if _coconut_match_check_7:  #387 (line in Coconut source)

                    if TYPE_CHECKING:  #387 (line in Coconut source)
                        assert "p" in fields or "P" in fields  #387 (line in Coconut source)
                    pm = _index_of(_lookup(fields, "p", "P") or "", locale.amPm) == 1  #388 (line in Coconut source)
                    hour12 = int(_lookup(fields, "I", "l", "H", "k") or "12")  #389 (line in Coconut source)
                    if 1 <= hour12 <= 12:  #390 (line in Coconut source)
                        return _coconut_tail_call_of(_valid_time_of_day)(hour12 % 12 + (12 if pm else 0), int(fields.get("M", "0")), _seconds(fields))  #390 (line in Coconut source)
                    return nothing  #390 (line in Coconut source)

        if not _coconut_match_check_7:  #393 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #393 (line in Coconut source)
            _coconut_match_set_name_fields = _coconut_sentinel  #393 (line in Coconut source)
            if TYPE_CHECKING:  #393 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #393 (line in Coconut source)
                fields = _coconut_sentinel  #393 (line in Coconut source)
            if (_coconut_match_args_len == 2) and ("fields" not in _coconut_match_kwargs):  #393 (line in Coconut source)
                _coconut_match_temp_83 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("fields")  #393 (line in Coconut source)
                _coconut_match_set_name_fields = _coconut_match_temp_83  #393 (line in Coconut source)
                if not _coconut_match_kwargs:  #393 (line in Coconut source)
                    _coconut_match_check_7 = True  #393 (line in Coconut source)
            if _coconut_match_check_7:  #393 (line in Coconut source)
                if _coconut_match_set_name_fields is not _coconut_sentinel:  #393 (line in Coconut source)
                    fields = _coconut_match_set_name_fields  #393 (line in Coconut source)

            if _coconut_match_check_7:  #393 (line in Coconut source)

                    return _coconut_tail_call_of(_valid_time_of_day)(int(_lookup(fields, "H", "k", "I", "l") or "0"), int(fields.get("M", "0")), _seconds(fields))  #393 (line in Coconut source)



        if _coconut_match_check_7 is False:  #385 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _time_of_day:', _coconut_match_args)  #385 (line in Coconut source)




@_coconut_tco  #398 (line in Coconut source)
def _valid_time_of_day(h: int, m: int, s: _Fraction) -> Maybe:  #398 (line in Coconut source)
    if 0 <= h <= 23 and 0 <= m <= 59 and 0 <= s < 61:  #399 (line in Coconut source)
        return _coconut_tail_call_of(Just)(TimeOfDay(h, m, s if s.denominator != 1 else int(s)))  #399 (line in Coconut source)
    return nothing  #399 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_valid_time_of_day)  #398 (line in Coconut source)


@_coconut_tco  #404 (line in Coconut source)
def _local_time(fields: T.Dict[str, str], locale: TimeLocale) -> Maybe:  #404 (line in Coconut source)
    return _coconut_tail_call_of((bind))(_day(fields, locale), (lambda day: (fmap)(_coconut_partial(LocalTime, day), _time_of_day(fields, locale))))  #405 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_local_time)  #404 (line in Coconut source)


if TYPE_CHECKING:  #408 (line in Coconut source)
    @_coconut_tco  #408 (line in Coconut source)
    def _build(tp: T.Any, fields: T.Dict[str, str], locale: TimeLocale) -> Maybe:  #408 (line in Coconut source)
        """The value of type tp that the parsed fields describe, or Nothing."""  #408 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #408 (line in Coconut source)
else:  #408 (line in Coconut source)
    @_coconut_tco  #408 (line in Coconut source)
    @_coconut_mark_as_match  #409 (line in Coconut source)
    def _build(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #408 (line in Coconut source)
        """The value of type tp that the parsed fields describe, or Nothing."""  #408 (line in Coconut source)

        _coconut_match_check_8 = False  # type: _coconut.bool  #408 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #408 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #408 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #408 (line in Coconut source)
        if TYPE_CHECKING:  #408 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #408 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #408 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #408 (line in Coconut source)
        if not _coconut_match_check_8:  #411 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #411 (line in Coconut source)
            _coconut_match_set_name_fields = _coconut_sentinel  #411 (line in Coconut source)
            _coconut_match_set_name_locale = _coconut_sentinel  #411 (line in Coconut source)
            if TYPE_CHECKING:  #411 (line in Coconut source)
                fields = _coconut_sentinel  #411 (line in Coconut source)
                locale = _coconut_sentinel  #411 (line in Coconut source)
            if (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("fields" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("locale" in _coconut_match_kwargs)):  #411 (line in Coconut source)
                if _coconut_match_args[0] == Day:  #411 (line in Coconut source)
                    _coconut_match_temp_84 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("fields")  #411 (line in Coconut source)
                    _coconut_match_temp_85 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("locale")  #411 (line in Coconut source)
                    _coconut_match_set_name_fields = _coconut_match_temp_84  #411 (line in Coconut source)
                    _coconut_match_set_name_locale = _coconut_match_temp_85  #411 (line in Coconut source)
                    if not _coconut_match_kwargs:  #411 (line in Coconut source)
                        _coconut_match_check_8 = True  #411 (line in Coconut source)
            if _coconut_match_check_8:  #411 (line in Coconut source)
                if _coconut_match_set_name_fields is not _coconut_sentinel:  #411 (line in Coconut source)
                    fields = _coconut_match_set_name_fields  #411 (line in Coconut source)
                if _coconut_match_set_name_locale is not _coconut_sentinel:  #411 (line in Coconut source)
                    locale = _coconut_match_set_name_locale  #411 (line in Coconut source)

            if _coconut_match_check_8:  #411 (line in Coconut source)

                    return _coconut_tail_call_of(_day)(fields, locale)  #411 (line in Coconut source)

        if not _coconut_match_check_8:  #412 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #412 (line in Coconut source)
            _coconut_match_set_name_fields = _coconut_sentinel  #412 (line in Coconut source)
            _coconut_match_set_name_locale = _coconut_sentinel  #412 (line in Coconut source)
            if TYPE_CHECKING:  #412 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #412 (line in Coconut source)
                fields = _coconut_sentinel  #412 (line in Coconut source)
                locale = _coconut_sentinel  #412 (line in Coconut source)
            if (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("fields" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("locale" in _coconut_match_kwargs)):  #412 (line in Coconut source)
                if _coconut_match_args[0] == TimeOfDay:  #412 (line in Coconut source)
                    _coconut_match_temp_86 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("fields")  #412 (line in Coconut source)
                    _coconut_match_temp_87 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("locale")  #412 (line in Coconut source)
                    _coconut_match_set_name_fields = _coconut_match_temp_86  #412 (line in Coconut source)
                    _coconut_match_set_name_locale = _coconut_match_temp_87  #412 (line in Coconut source)
                    if not _coconut_match_kwargs:  #412 (line in Coconut source)
                        _coconut_match_check_8 = True  #412 (line in Coconut source)
            if _coconut_match_check_8:  #412 (line in Coconut source)
                if _coconut_match_set_name_fields is not _coconut_sentinel:  #412 (line in Coconut source)
                    fields = _coconut_match_set_name_fields  #412 (line in Coconut source)
                if _coconut_match_set_name_locale is not _coconut_sentinel:  #412 (line in Coconut source)
                    locale = _coconut_match_set_name_locale  #412 (line in Coconut source)

            if _coconut_match_check_8:  #412 (line in Coconut source)

                    return _coconut_tail_call_of(_time_of_day)(fields, locale)  #412 (line in Coconut source)

        if not _coconut_match_check_8:  #413 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #413 (line in Coconut source)
            _coconut_match_set_name_fields = _coconut_sentinel  #413 (line in Coconut source)
            _coconut_match_set_name_locale = _coconut_sentinel  #413 (line in Coconut source)
            if TYPE_CHECKING:  #413 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #413 (line in Coconut source)
                fields = _coconut_sentinel  #413 (line in Coconut source)
                locale = _coconut_sentinel  #413 (line in Coconut source)
            if (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("fields" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("locale" in _coconut_match_kwargs)):  #413 (line in Coconut source)
                if _coconut_match_args[0] == LocalTime:  #413 (line in Coconut source)
                    _coconut_match_temp_88 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("fields")  #413 (line in Coconut source)
                    _coconut_match_temp_89 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("locale")  #413 (line in Coconut source)
                    _coconut_match_set_name_fields = _coconut_match_temp_88  #413 (line in Coconut source)
                    _coconut_match_set_name_locale = _coconut_match_temp_89  #413 (line in Coconut source)
                    if not _coconut_match_kwargs:  #413 (line in Coconut source)
                        _coconut_match_check_8 = True  #413 (line in Coconut source)
            if _coconut_match_check_8:  #413 (line in Coconut source)
                if _coconut_match_set_name_fields is not _coconut_sentinel:  #413 (line in Coconut source)
                    fields = _coconut_match_set_name_fields  #413 (line in Coconut source)
                if _coconut_match_set_name_locale is not _coconut_sentinel:  #413 (line in Coconut source)
                    locale = _coconut_match_set_name_locale  #413 (line in Coconut source)

            if _coconut_match_check_8:  #413 (line in Coconut source)

                    return _coconut_tail_call_of(_local_time)(fields, locale)  #413 (line in Coconut source)

        if not _coconut_match_check_8:  #414 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #414 (line in Coconut source)
            _coconut_match_set_name_fields = _coconut_sentinel  #414 (line in Coconut source)
            _coconut_match_set_name_locale = _coconut_sentinel  #414 (line in Coconut source)
            if TYPE_CHECKING:  #414 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #414 (line in Coconut source)
                fields = _coconut_sentinel  #414 (line in Coconut source)
                locale = _coconut_sentinel  #414 (line in Coconut source)
            if (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("fields" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("locale" in _coconut_match_kwargs)):  #414 (line in Coconut source)
                if _coconut_match_args[0] == TimeZone:  #414 (line in Coconut source)
                    _coconut_match_temp_90 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("fields")  #414 (line in Coconut source)
                    _coconut_match_temp_91 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("locale")  #414 (line in Coconut source)
                    _coconut_match_set_name_fields = _coconut_match_temp_90  #414 (line in Coconut source)
                    _coconut_match_set_name_locale = _coconut_match_temp_91  #414 (line in Coconut source)
                    if not _coconut_match_kwargs:  #414 (line in Coconut source)
                        _coconut_match_check_8 = True  #414 (line in Coconut source)
            if _coconut_match_check_8:  #414 (line in Coconut source)
                if _coconut_match_set_name_fields is not _coconut_sentinel:  #414 (line in Coconut source)
                    fields = _coconut_match_set_name_fields  #414 (line in Coconut source)
                if _coconut_match_set_name_locale is not _coconut_sentinel:  #414 (line in Coconut source)
                    locale = _coconut_match_set_name_locale  #414 (line in Coconut source)

            if _coconut_match_check_8:  #414 (line in Coconut source)

                    zone = _zone(fields, locale)  #415 (line in Coconut source)
                    if zone is not None:  #416 (line in Coconut source)
                        return _coconut_tail_call_of(Just)(zone)  #416 (line in Coconut source)
                    return nothing  #416 (line in Coconut source)

        if not _coconut_match_check_8:  #417 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #417 (line in Coconut source)
            _coconut_match_set_name_fields = _coconut_sentinel  #417 (line in Coconut source)
            _coconut_match_set_name_locale = _coconut_sentinel  #417 (line in Coconut source)
            if TYPE_CHECKING:  #417 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #417 (line in Coconut source)
                fields = _coconut_sentinel  #417 (line in Coconut source)
                locale = _coconut_sentinel  #417 (line in Coconut source)
            if (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("fields" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("locale" in _coconut_match_kwargs)):  #417 (line in Coconut source)
                if _coconut_match_args[0] == UTCTime:  #417 (line in Coconut source)
                    _coconut_match_temp_92 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("fields")  #417 (line in Coconut source)
                    _coconut_match_temp_93 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("locale")  #417 (line in Coconut source)
                    _coconut_match_set_name_fields = _coconut_match_temp_92  #417 (line in Coconut source)
                    _coconut_match_set_name_locale = _coconut_match_temp_93  #417 (line in Coconut source)
                    if not _coconut_match_kwargs:  #417 (line in Coconut source)
                        _coconut_match_check_8 = True  #417 (line in Coconut source)
            if _coconut_match_check_8:  #417 (line in Coconut source)
                if _coconut_match_set_name_fields is not _coconut_sentinel:  #417 (line in Coconut source)
                    fields = _coconut_match_set_name_fields  #417 (line in Coconut source)
                if _coconut_match_set_name_locale is not _coconut_sentinel:  #417 (line in Coconut source)
                    locale = _coconut_match_set_name_locale  #417 (line in Coconut source)

            if _coconut_match_check_8:  #417 (line in Coconut source)

                    if "s" in fields:  #417 (line in Coconut source)
                        return _coconut_tail_call_of(Just)(posixSecondsToUTCTime(int(fields["s"]) + _seconds({"Q": fields["Q"]} if "Q" in fields else {})))  #417 (line in Coconut source)
                    return (fmap)(lambda zt: localTimeToUTC(zt.zonedTimeZone, zt.zonedTimeToLocalTime), _build(ZonedTime, fields, locale))  #417 (line in Coconut source)

        if not _coconut_match_check_8:  #425 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #425 (line in Coconut source)
            _coconut_match_set_name_fields = _coconut_sentinel  #425 (line in Coconut source)
            _coconut_match_set_name_locale = _coconut_sentinel  #425 (line in Coconut source)
            if TYPE_CHECKING:  #425 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #425 (line in Coconut source)
                fields = _coconut_sentinel  #425 (line in Coconut source)
                locale = _coconut_sentinel  #425 (line in Coconut source)
            if (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("fields" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("locale" in _coconut_match_kwargs)):  #425 (line in Coconut source)
                if _coconut_match_args[0] == ZonedTime:  #425 (line in Coconut source)
                    _coconut_match_temp_94 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("fields")  #425 (line in Coconut source)
                    _coconut_match_temp_95 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("locale")  #425 (line in Coconut source)
                    _coconut_match_set_name_fields = _coconut_match_temp_94  #425 (line in Coconut source)
                    _coconut_match_set_name_locale = _coconut_match_temp_95  #425 (line in Coconut source)
                    if not _coconut_match_kwargs:  #425 (line in Coconut source)
                        _coconut_match_check_8 = True  #425 (line in Coconut source)
            if _coconut_match_check_8:  #425 (line in Coconut source)
                if _coconut_match_set_name_fields is not _coconut_sentinel:  #425 (line in Coconut source)
                    fields = _coconut_match_set_name_fields  #425 (line in Coconut source)
                if _coconut_match_set_name_locale is not _coconut_sentinel:  #425 (line in Coconut source)
                    locale = _coconut_match_set_name_locale  #425 (line in Coconut source)

            if _coconut_match_check_8:  #425 (line in Coconut source)

                    zone = _zone(fields, locale)  #426 (line in Coconut source)
                    return nothing if zone is None and ("Z" in fields or "z" in fields) else (fmap)(lambda lt: ZonedTime(lt, zone or utc), _local_time(fields, locale))  #427 (line in Coconut source)

        if not _coconut_match_check_8:  #430 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #430 (line in Coconut source)
            _coconut_match_set_name_tp = _coconut_sentinel  #430 (line in Coconut source)
            if TYPE_CHECKING:  #430 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #430 (line in Coconut source)
                tp = _coconut_sentinel  #430 (line in Coconut source)
            if (_coconut_match_args_len == 3) and ("tp" not in _coconut_match_kwargs):  #430 (line in Coconut source)
                _coconut_match_temp_96 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #430 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_96  #430 (line in Coconut source)
                if not _coconut_match_kwargs:  #430 (line in Coconut source)
                    _coconut_match_check_8 = True  #430 (line in Coconut source)
            if _coconut_match_check_8:  #430 (line in Coconut source)
                if _coconut_match_set_name_tp is not _coconut_sentinel:  #430 (line in Coconut source)
                    tp = _coconut_match_set_name_tp  #430 (line in Coconut source)

            if _coconut_match_check_8:  #430 (line in Coconut source)

                    raise TypeError("parseTimeM: can't parse a {_coconut_format_0!r}".format(_coconut_format_0=(tp)))  #431 (line in Coconut source)



        if _coconut_match_check_8 is False:  #408 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _build:', _coconut_match_args)  #408 (line in Coconut source)




@_coconut_tco  #434 (line in Coconut source)
def _parse(tp: T.Any, accept_ws: bool, locale: TimeLocale, fmt: str, s: str) -> Maybe:  #434 (line in Coconut source)
    regex, letters = _format_re(locale, fmt)  #435 (line in Coconut source)
    found = _re.fullmatch((r"\s*" if accept_ws else "") + regex + (r"\s*" if accept_ws else ""), s, _re.IGNORECASE)  #436 (line in Coconut source)
    if found is None:  #437 (line in Coconut source)
        return nothing  #437 (line in Coconut source)
    return _coconut_tail_call_of(_build)(unalias(tp), {c: text.strip() for c, text in zip(letters, found.groups())}, locale)  #437 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse)  #434 (line in Coconut source)


@_coconut_tco  #442 (line in Coconut source)
def parseTimeM(tp: T.Any, accept_ws: bool, locale: TimeLocale, fmt: str, s: str) -> T.Any:  #442 (line in Coconut source)
    """
    parseTimeM :: (MonadFail m, ParseTime t) => Bool -> TimeLocale -> String -> String -> m t
    -- parses s with fmt as a tp (Day, TimeOfDay, LocalTime, TimeZone,
    --  ZonedTime, or UTCTime), giving pure(value) or fail(message); with
    --  accept_ws, s can have leading and trailing whitespace
    """  #448 (line in Coconut source)
    result = _parse(tp, accept_ws, locale, fmt, s)  #449 (line in Coconut source)
    if (isinstance)(result, Just):  #450 (line in Coconut source)
        return _coconut_tail_call_of(pure)(result.x)  #450 (line in Coconut source)
    return _coconut_tail_call_of(fail)("parseTimeM: no parse of {_coconut_format_0!r}".format(_coconut_format_0=(s)))  #450 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseTimeM)  #442 (line in Coconut source)


@_coconut_tco  #453 (line in Coconut source)
def parseTimeOrError(tp: T.Any, accept_ws: bool, locale: TimeLocale, fmt: str, s: str) -> T.Any:  #453 (line in Coconut source)
    """
    parseTimeOrError :: ParseTime t => Bool -> TimeLocale -> String -> String -> t
    -- parseTimeM, raising ValueError when s doesn't parse
    """  #457 (line in Coconut source)
    result = _parse(tp, accept_ws, locale, fmt, s)  #458 (line in Coconut source)
    if (isinstance)(result, Just):  #459 (line in Coconut source)
        return result.x  #459 (line in Coconut source)
    return _coconut_tail_call_of(_no_parse)(s)  #459 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseTimeOrError)  #453 (line in Coconut source)


def _no_parse(s: str) -> T.NoReturn:  #462 (line in Coconut source)
    raise ValueError("parseTimeOrError: no parse of {_coconut_format_0!r}".format(_coconut_format_0=(s)))  #463 (line in Coconut source)


# ISO 8601:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_no_parse)  #462 (line in Coconut source)


if TYPE_CHECKING:  #469 (line in Coconut source)
    def _iso_format(t: T.Any) -> str:  #469 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #469 (line in Coconut source)
else:  #469 (line in Coconut source)
    @_coconut_mark_as_match  #469 (line in Coconut source)
    def _iso_format(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #469 (line in Coconut source)

        _coconut_match_check_9 = False  # type: _coconut.bool  #469 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #469 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #469 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #469 (line in Coconut source)
        if TYPE_CHECKING:  #469 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #469 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #469 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #469 (line in Coconut source)
        if not _coconut_match_check_9:  #471 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #471 (line in Coconut source)
            _coconut_match_set_name_t = _coconut_sentinel  #471 (line in Coconut source)
            if TYPE_CHECKING:  #471 (line in Coconut source)
                t = _coconut_sentinel  #471 (line in Coconut source)
            if (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("t" in _coconut_match_kwargs)):  #471 (line in Coconut source)
                _coconut_match_temp_97 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("t")  #471 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_97, Day):  #471 (line in Coconut source)
                    _coconut_match_set_name_t = _coconut_match_temp_97  #471 (line in Coconut source)
                    if not _coconut_match_kwargs:  #471 (line in Coconut source)
                        _coconut_match_check_9 = True  #471 (line in Coconut source)
            if _coconut_match_check_9:  #471 (line in Coconut source)
                if _coconut_match_set_name_t is not _coconut_sentinel:  #471 (line in Coconut source)
                    t = _coconut_match_set_name_t  #471 (line in Coconut source)

            if _coconut_match_check_9:  #471 (line in Coconut source)

                    return "%Y-%m-%d"  #471 (line in Coconut source)

        if not _coconut_match_check_9:  #472 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #472 (line in Coconut source)
            _coconut_match_set_name_t = _coconut_sentinel  #472 (line in Coconut source)
            if TYPE_CHECKING:  #472 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #472 (line in Coconut source)
                t = _coconut_sentinel  #472 (line in Coconut source)
            if (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("t" in _coconut_match_kwargs)):  #472 (line in Coconut source)
                _coconut_match_temp_98 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("t")  #472 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_98, TimeOfDay):  #472 (line in Coconut source)
                    _coconut_match_set_name_t = _coconut_match_temp_98  #472 (line in Coconut source)
                    if not _coconut_match_kwargs:  #472 (line in Coconut source)
                        _coconut_match_check_9 = True  #472 (line in Coconut source)
            if _coconut_match_check_9:  #472 (line in Coconut source)
                if _coconut_match_set_name_t is not _coconut_sentinel:  #472 (line in Coconut source)
                    t = _coconut_match_set_name_t  #472 (line in Coconut source)

            if _coconut_match_check_9:  #472 (line in Coconut source)

                    return "%H:%M:%S%Q"  #472 (line in Coconut source)

        if not _coconut_match_check_9:  #473 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #473 (line in Coconut source)
            _coconut_match_set_name_t = _coconut_sentinel  #473 (line in Coconut source)
            if TYPE_CHECKING:  #473 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #473 (line in Coconut source)
                t = _coconut_sentinel  #473 (line in Coconut source)
            if (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("t" in _coconut_match_kwargs)):  #473 (line in Coconut source)
                _coconut_match_temp_99 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("t")  #473 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_99, LocalTime):  #473 (line in Coconut source)
                    _coconut_match_set_name_t = _coconut_match_temp_99  #473 (line in Coconut source)
                    if not _coconut_match_kwargs:  #473 (line in Coconut source)
                        _coconut_match_check_9 = True  #473 (line in Coconut source)
            if _coconut_match_check_9:  #473 (line in Coconut source)
                if _coconut_match_set_name_t is not _coconut_sentinel:  #473 (line in Coconut source)
                    t = _coconut_match_set_name_t  #473 (line in Coconut source)

            if _coconut_match_check_9:  #473 (line in Coconut source)

                    return "%Y-%m-%dT%H:%M:%S%Q"  #473 (line in Coconut source)

        if not _coconut_match_check_9:  #474 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #474 (line in Coconut source)
            _coconut_match_set_name_t = _coconut_sentinel  #474 (line in Coconut source)
            if TYPE_CHECKING:  #474 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #474 (line in Coconut source)
                t = _coconut_sentinel  #474 (line in Coconut source)
            if (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("t" in _coconut_match_kwargs)):  #474 (line in Coconut source)
                _coconut_match_temp_100 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("t")  #474 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_100, ZonedTime):  #474 (line in Coconut source)
                    _coconut_match_set_name_t = _coconut_match_temp_100  #474 (line in Coconut source)
                    if not _coconut_match_kwargs:  #474 (line in Coconut source)
                        _coconut_match_check_9 = True  #474 (line in Coconut source)
            if _coconut_match_check_9:  #474 (line in Coconut source)
                if _coconut_match_set_name_t is not _coconut_sentinel:  #474 (line in Coconut source)
                    t = _coconut_match_set_name_t  #474 (line in Coconut source)

            if _coconut_match_check_9:  #474 (line in Coconut source)

                    return "%Y-%m-%dT%H:%M:%S%Q%Ez"  #474 (line in Coconut source)

        if not _coconut_match_check_9:  #475 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #475 (line in Coconut source)
            _coconut_match_set_name_t = _coconut_sentinel  #475 (line in Coconut source)
            if TYPE_CHECKING:  #475 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #475 (line in Coconut source)
                t = _coconut_sentinel  #475 (line in Coconut source)
            if (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("t" in _coconut_match_kwargs)):  #475 (line in Coconut source)
                _coconut_match_temp_101 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("t")  #475 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_101, UTCTime):  #475 (line in Coconut source)
                    _coconut_match_set_name_t = _coconut_match_temp_101  #475 (line in Coconut source)
                    if not _coconut_match_kwargs:  #475 (line in Coconut source)
                        _coconut_match_check_9 = True  #475 (line in Coconut source)
            if _coconut_match_check_9:  #475 (line in Coconut source)
                if _coconut_match_set_name_t is not _coconut_sentinel:  #475 (line in Coconut source)
                    t = _coconut_match_set_name_t  #475 (line in Coconut source)

            if _coconut_match_check_9:  #475 (line in Coconut source)

                    return "%Y-%m-%dT%H:%M:%S%QZ"  #475 (line in Coconut source)

        if not _coconut_match_check_9:  #476 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #476 (line in Coconut source)
            _coconut_match_set_name_t = _coconut_sentinel  #476 (line in Coconut source)
            if TYPE_CHECKING:  #476 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #476 (line in Coconut source)
                t = _coconut_sentinel  #476 (line in Coconut source)
            if (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("t" in _coconut_match_kwargs)):  #476 (line in Coconut source)
                _coconut_match_temp_102 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("t")  #476 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_102, TimeZone):  #476 (line in Coconut source)
                    _coconut_match_set_name_t = _coconut_match_temp_102  #476 (line in Coconut source)
                    if not _coconut_match_kwargs:  #476 (line in Coconut source)
                        _coconut_match_check_9 = True  #476 (line in Coconut source)
            if _coconut_match_check_9:  #476 (line in Coconut source)
                if _coconut_match_set_name_t is not _coconut_sentinel:  #476 (line in Coconut source)
                    t = _coconut_match_set_name_t  #476 (line in Coconut source)

            if _coconut_match_check_9:  #476 (line in Coconut source)

                    return "%Ez"  #476 (line in Coconut source)

        if not _coconut_match_check_9:  #477 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #477 (line in Coconut source)
            _coconut_match_set_name_t = _coconut_sentinel  #477 (line in Coconut source)
            if TYPE_CHECKING:  #477 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #477 (line in Coconut source)
                t = _coconut_sentinel  #477 (line in Coconut source)
            if (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("t" in _coconut_match_kwargs)):  #477 (line in Coconut source)
                _coconut_match_temp_103 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("t")  #477 (line in Coconut source)
                _coconut_match_set_name_t = _coconut_match_temp_103  #477 (line in Coconut source)
                if not _coconut_match_kwargs:  #477 (line in Coconut source)
                    _coconut_match_check_9 = True  #477 (line in Coconut source)
            if _coconut_match_check_9:  #477 (line in Coconut source)
                if _coconut_match_set_name_t is not _coconut_sentinel:  #477 (line in Coconut source)
                    t = _coconut_match_set_name_t  #477 (line in Coconut source)

            if _coconut_match_check_9:  #477 (line in Coconut source)

                    raise TypeError("iso8601Show: can't show a {_coconut_format_0}".format(_coconut_format_0=(type(t).__name__)))  #478 (line in Coconut source)



        if _coconut_match_check_9 is False:  #469 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _iso_format:', _coconut_match_args)  #469 (line in Coconut source)




@_coconut_tco  #481 (line in Coconut source)
def iso8601Show(t: T.Any) -> str:  #481 (line in Coconut source)
    """
    import Data.Time.Format.ISO8601
    iso8601Show :: ISO8601 t => t -> String
    -- e.g. 2024-01-05, 12:30:00.5, 2024-01-05T12:30:00Z, 2024-01-05T12:30:00+01:00
    """  #486 (line in Coconut source)
    return _coconut_tail_call_of(formatTime)(defaultTimeLocale, _iso_format(t), t)  #487 (line in Coconut source)


#: the ISO 8601 format each type is parsed with
if not TYPE_CHECKING: _coconut_lazy_annotate_def(iso8601Show)  #481 (line in Coconut source)


_iso_parse_formats: T.Dict[T.Any, str] = {Day: "%Y-%m-%d", TimeOfDay: "%H:%M:%S%Q", LocalTime: "%Y-%m-%dT%H:%M:%S%Q", ZonedTime: "%Y-%m-%dT%H:%M:%S%Q%z", UTCTime: "%Y-%m-%dT%H:%M:%S%QZ", TimeZone: "%z"}  #491 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #491 (line in Coconut source)


@_coconut_tco  #501 (line in Coconut source)
def iso8601ParseM(tp: T.Any, s: str) -> T.Any:  #501 (line in Coconut source)
    """
    import Data.Time.Format.ISO8601
    iso8601ParseM :: (MonadFail m, ISO8601 t) => String -> m t
    """  #505 (line in Coconut source)
    return _coconut_tail_call_of(parseTimeM)(tp, False, defaultTimeLocale, _iso_parse_formats[unalias(tp)], s)  #506 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(iso8601ParseM)  #501 (line in Coconut source)


__all__ = ["TimeLocale", "defaultTimeLocale", "formatTime", "parseTimeM", "parseTimeOrError", "iso8601Show", "iso8601ParseM"]  #509 (line in Coconut source)
