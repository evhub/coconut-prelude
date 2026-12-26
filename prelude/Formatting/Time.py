#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xb47afd7c

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../prelude-source/Formatting/Time.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Formatting.Time: formats for times, dates, and how long ago something was.

    format("It's " + hm + " on " + dayName, t, t) == "It's 14:05 on Tuesday"

The values are Data.Time's (and Python's own datetimes and dates).
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-1])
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



from datetime import timedelta  #9 (line in Coconut source)
if TYPE_CHECKING:  #10 (line in Coconut source)
    import typing as T  #10 (line in Coconut source)
else:  #10 (line in Coconut source)
    try:  #10 (line in Coconut source)
        T = _coconut.typing  #10 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #10 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #10 (line in Coconut source)

from prelude.Data.Time.Format import defaultTimeLocale  #12 (line in Coconut source)
from prelude.Data.Time.Format import formatTime  #12 (line in Coconut source)
from prelude.Formatting.Formatters import int as _whole  #13 (line in Coconut source)
from prelude.Formatting.Formatters import fconst  #13 (line in Coconut source)
from prelude.Formatting.Formatters import fixed  #13 (line in Coconut source)
from prelude.Formatting.Formatters import left  #13 (line in Coconut source)
from prelude.Formatting.Formatters import ords  #13 (line in Coconut source)
from prelude.Formatting.Internal import AsFormat  #14 (line in Coconut source)
from prelude.Formatting.Internal import Format  #14 (line in Coconut source)
from prelude.Formatting.Internal import format  #14 (line in Coconut source)
from prelude.Formatting.Internal import later  #14 (line in Coconut source)
from prelude.Formatting.Internal import mapf  #14 (line in Coconut source)


@_coconut_tco  #17 (line in Coconut source)
def fmt(spec: str, t: T.Any) -> str:  #17 (line in Coconut source)
    """
    fmt :: FormatTime a => Text -> a -> Text
    -- with formatTime's specifiers, such as %H and %M
    """  #21 (line in Coconut source)
    return _coconut_tail_call_of(formatTime)(defaultTimeLocale, spec, t)  #22 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fmt)  #17 (line in Coconut source)


@_coconut_tco  #25 (line in Coconut source)
def customTimeFmt(spec: str) -> Format:  #25 (line in Coconut source)
    """customTimeFmt :: FormatTime a => Text -> Format r (a -> r)"""  #26 (line in Coconut source)
    return _coconut_tail_call_of(later)(_coconut_partial(fmt, spec))  #27 (line in Coconut source)


#: tz :: FormatTime a => Format r (a -> r)
#: -- timezone offset on the format -HHMM
if not TYPE_CHECKING: _coconut_lazy_annotate_def(customTimeFmt)  #25 (line in Coconut source)


tz = customTimeFmt("%z")  #32 (line in Coconut source)

#: tzName :: FormatTime a => Format r (a -> r)
#: -- timezone name
tzName = customTimeFmt("%Z")  #36 (line in Coconut source)

#: datetime :: FormatTime a => Format r (a -> r)
#: -- as dateTimeFmt locale (e.g. %a %b %e %H:%M:%S %Z %Y)
datetime = customTimeFmt("%c")  #40 (line in Coconut source)

#: hm :: FormatTime a => Format r (a -> r)
#: -- same as %H:%M
hm = customTimeFmt("%R")  #44 (line in Coconut source)

#: hms :: FormatTime a => Format r (a -> r)
#: -- same as %H:%M:%S
hms = customTimeFmt("%T")  #48 (line in Coconut source)

#: hmsL :: FormatTime a => Format r (a -> r)
#: -- as timeFmt locale (e.g. %H:%M:%S)
hmsL = customTimeFmt("%X")  #52 (line in Coconut source)

#: hmsPL :: FormatTime a => Format r (a -> r)
#: -- as time12Fmt locale (e.g. %I:%M:%S %p)
hmsPL = customTimeFmt("%r")  #56 (line in Coconut source)

#: dayHalf :: FormatTime a => Format r (a -> r)
#: -- day half from (amPm locale), converted to lowercase, am, pm
dayHalf = customTimeFmt("%P")  #60 (line in Coconut source)

#: dayHalfU :: FormatTime a => Format r (a -> r)
#: -- day half from (amPm locale), AM, PM
dayHalfU = customTimeFmt("%p")  #64 (line in Coconut source)

#: hour24 :: FormatTime a => Format r (a -> r)
#: -- hour, 24-hour, leading 0 as needed, 00 - 23
hour24 = customTimeFmt("%H")  #68 (line in Coconut source)

#: hour12 :: FormatTime a => Format r (a -> r)
#: -- hour, 12-hour, leading 0 as needed, 01 - 12
hour12 = customTimeFmt("%I")  #72 (line in Coconut source)

#: hour24S :: FormatTime a => Format r (a -> r)
#: -- hour, 24-hour, leading space as needed,  0 - 23
hour24S = customTimeFmt("%k")  #76 (line in Coconut source)

#: hour12S :: FormatTime a => Format r (a -> r)
#: -- hour, 12-hour, leading space as needed,  1 - 12
hour12S = customTimeFmt("%l")  #80 (line in Coconut source)

#: minute :: FormatTime a => Format r (a -> r)
#: -- minute, 00 - 59
minute = customTimeFmt("%M")  #84 (line in Coconut source)

#: second :: FormatTime a => Format r (a -> r)
#: -- second, without decimal part, 00 - 60
second = customTimeFmt("%S")  #88 (line in Coconut source)

#: pico :: FormatTime a => Format r (a -> r)
#: -- picosecond, including trailing zeros, 000000000000 - 999999999999
pico = customTimeFmt("%q")  #92 (line in Coconut source)

#: decimals :: FormatTime a => Format r (a -> r)
#: -- decimal point and up to 12 second decimals, without trailing zeros. For a
#: --  whole number of seconds, this produces the empty string
decimals = customTimeFmt("%Q")  #97 (line in Coconut source)

#: epoch :: FormatTime a => Format r (a -> r)
#: -- number of whole seconds since the Unix epoch. For times before the Unix
#: --  epoch, this is a negative number. Note that in %s.%q and %s%Q the decimals
#: --  are positive, not negative. For example, 0.9 seconds before the Unix epoch
#: --  is formatted as -1.1 with %s%Q
epoch = customTimeFmt("%s")  #104 (line in Coconut source)

#: dateSlash :: FormatTime a => Format r (a -> r)
#: -- same as %m/%d/%y
dateSlash = customTimeFmt("%D")  #108 (line in Coconut source)

#: dateDash :: FormatTime a => Format r (a -> r)
#: -- same as %Y-%m-%d
dateDash = customTimeFmt("%F")  #112 (line in Coconut source)

#: dateSlashL :: FormatTime a => Format r (a -> r)
#: -- as dateFmt locale (e.g. %m/%d/%y)
dateSlashL = customTimeFmt("%x")  #116 (line in Coconut source)

#: year :: FormatTime a => Format r (a -> r)
#: -- year
year = customTimeFmt("%Y")  #120 (line in Coconut source)

#: yy :: FormatTime a => Format r (a -> r)
#: -- last two digits of year, 00 - 99
yy = customTimeFmt("%y")  #124 (line in Coconut source)

#: century :: FormatTime a => Format r (a -> r)
#: -- century (being the first two digits of the year), 00 - 99
century = customTimeFmt("%C")  #128 (line in Coconut source)

#: monthName :: FormatTime a => Format r (a -> r)
#: -- month name, long form (fst from months locale), January - December
monthName = customTimeFmt("%B")  #132 (line in Coconut source)

#: monthNameShort :: FormatTime a => Format r (a -> r)
#: --  %H] month name, short form (snd from months locale), Jan - Dec
monthNameShort = customTimeFmt("%b")  #136 (line in Coconut source)

#: month :: FormatTime a => Format r (a -> r)
#: -- month of year, leading 0 as needed, 01 - 12
month = customTimeFmt("%m")  #140 (line in Coconut source)

#: dayOfMonth :: FormatTime a => Format r (a -> r)
#: -- day of month, leading 0 as needed, 01 - 31
dayOfMonth = customTimeFmt("%d")  #144 (line in Coconut source)

#: dayOfMonthOrd :: FormatTime a => Format r (a -> r)
#: -- day of month, 1st, 2nd, 25th, etc
dayOfMonthOrd = mapf(_coconut_base_compose(_coconut_partial(fmt, "%d"), (int, 0, False)), ords)  #148 (line in Coconut source)

#: dayOfMonthS :: FormatTime a => Format r (a -> r)
#: -- day of month, leading space as needed,  1 - 31
dayOfMonthS = customTimeFmt("%e")  #152 (line in Coconut source)

#: day :: FormatTime a => Format r (a -> r)
#: -- day of year for Ordinal Date format, 001 - 366
day = customTimeFmt("%j")  #156 (line in Coconut source)

#: weekYear :: FormatTime a => Format r (a -> r)
#: -- year for Week Date format e.g. 2013
weekYear = customTimeFmt("%G")  #160 (line in Coconut source)

#: weekYY :: FormatTime a => Format r (a -> r)
#: -- last two digits of year for Week Date format, 00 - 99
weekYY = customTimeFmt("%g")  #164 (line in Coconut source)

#: weekCentury :: FormatTime a => Format r (a -> r)
#: -- century (first two digits of year) for Week Date format, 00 - 99
weekCentury = customTimeFmt("%f")  #168 (line in Coconut source)

#: week :: FormatTime a => Format r (a -> r)
#: -- week for Week Date format, 01 - 53
week = customTimeFmt("%V")  #172 (line in Coconut source)

#: dayOfWeek :: FormatTime a => Format r (a -> r)
#: -- day for Week Date format, 1 - 7
dayOfWeek = customTimeFmt("%u")  #176 (line in Coconut source)

#: dayNameShort :: FormatTime a => Format r (a -> r)
#: -- day of week, short form (snd from wDays locale), Sun - Sat
dayNameShort = customTimeFmt("%a")  #180 (line in Coconut source)

#: dayName :: FormatTime a => Format r (a -> r)
#: -- day of week, long form (fst from wDays locale), Sunday - Saturday
dayName = customTimeFmt("%A")  #184 (line in Coconut source)

#: weekFromZero :: FormatTime a => Format r (a -> r)
#: -- week number of year, where weeks start on Sunday (as sundayStartWeek), 00
#: --  - 53
weekFromZero = customTimeFmt("%U")  #189 (line in Coconut source)

#: dayOfWeekFromZero :: FormatTime a => Format r (a -> r)
#: -- day of week number, 0 (= Sunday) - 6 (= Saturday)
dayOfWeekFromZero = customTimeFmt("%w")  #193 (line in Coconut source)

#: weekOfYearMon :: FormatTime a => Format r (a -> r)
#: -- week number of year, where weeks start on Monday (as mondayStartWeek), 00
#: --  - 53
weekOfYearMon = customTimeFmt("%W")  #198 (line in Coconut source)


# Lengths of time, in seconds:


_minute: int = 60  #204 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #204 (line in Coconut source)
_hour: int = 60 * _minute  #205 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #205 (line in Coconut source)
_day: int = 24 * _hour  #206 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #206 (line in Coconut source)
_week: int = 7 * _day  #207 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #207 (line in Coconut source)
_month: int = 30 * _day  #208 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #208 (line in Coconut source)
_year: int = 12 * _month  #209 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #209 (line in Coconut source)

#: the least time that's written each way, how it is, and the seconds in one of
#: its units
_ranges: _coconut.typing.Sequence[(_coconut.typing.Tuple[int, Format, float])] = (  #213 (line in Coconut source)
    (_year * 2, _whole % " years", _year),  #214 (line in Coconut source)
    (_year, fconst("a year"), 1),  #215 (line in Coconut source)
    (_month * 2, _whole % " months", _month),  #216 (line in Coconut source)
    (_month, fconst("a month"), 1),  #217 (line in Coconut source)
    (_week * 2, _whole % " weeks", _week),  #218 (line in Coconut source)
    (_week, fconst("a week"), 1),  #219 (line in Coconut source)
    (_day * 2, _whole % " days", _day),  #220 (line in Coconut source)
    (_day, fconst("a day"), 1),  #221 (line in Coconut source)
    (_hour * 4, _whole % " hours", _hour),  #222 (line in Coconut source)
    (_hour * 3, fconst("a few hours"), 1),  #223 (line in Coconut source)
    (_hour * 2, _whole % " hours", _hour),  #224 (line in Coconut source)
    (_hour, fconst("an hour"), 1),  #225 (line in Coconut source)
    (_minute * 31, _whole % " minutes", _minute),  #226 (line in Coconut source)
    (_minute * 30, fconst("half an hour"), 1),  #227 (line in Coconut source)
    (_minute * 2, _whole % " minutes", _minute),  #228 (line in Coconut source)
    (_minute, fconst("a minute"), 1),  #229 (line in Coconut source)
    (1, _whole % " seconds", 1),  #230 (line in Coconut source)
    (0, _whole % " milliseconds", 0.001))  #231 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #213 (line in Coconut source)


if TYPE_CHECKING:  #235 (line in Coconut source)
    @_coconut_tco  #235 (line in Coconut source)
    def _seconds(t: T.Any) -> float:  #235 (line in Coconut source)
        """How many seconds a length of time is, which can also be Python's timedelta."""  #235 (line in Coconut source)

        _coconut_case_instance_0 = _coconut.instance_of(timedelta, _coconut.typing.cast(timedelta, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #238 (line in Coconut source)
        if _coconut.is_instance(t, _coconut_case_instance_0):  #238 (line in Coconut source)
            _coconut_case_t_0 = t  #238 (line in Coconut source)
            return _coconut_case_t_0.total_seconds()  #238 (line in Coconut source)
        return float(t)  #239 (line in Coconut source)


else:  #235 (line in Coconut source)
    @_coconut_tco  #235 (line in Coconut source)
    @_coconut_match_params('0 t', {"t": 'T.Any', "return": 'float'})  #235 (line in Coconut source)
    def _seconds(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #235 (line in Coconut source)
        """How many seconds a length of time is, which can also be Python's timedelta."""  #235 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #235 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #235 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #235 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #235 (line in Coconut source)
        if not _coconut_match_check_0:  #238 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #238 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("t" in _coconut_match_kwargs)):  #238 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("t")  #238 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_0, timedelta):  #238 (line in Coconut source)
                    _coconut_match_set_name_t = _coconut_match_temp_0  #238 (line in Coconut source)
                    if not _coconut_match_kwargs:  #238 (line in Coconut source)
                        _coconut_match_check_0 = True  #238 (line in Coconut source)
            if _coconut_match_check_0:  #238 (line in Coconut source)
                t = _coconut_match_set_name_t  #238 (line in Coconut source)

                return _coconut_tail_call_of(t.total_seconds)()  #238 (line in Coconut source)

        if not _coconut_match_check_0:  #239 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #239 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("t" in _coconut_match_kwargs)):  #239 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("t")  #239 (line in Coconut source)
                _coconut_match_set_name_t = _coconut_match_temp_1  #239 (line in Coconut source)
                if not _coconut_match_kwargs:  #239 (line in Coconut source)
                    _coconut_match_check_0 = True  #239 (line in Coconut source)
            if _coconut_match_check_0:  #239 (line in Coconut source)
                t = _coconut_match_set_name_t  #239 (line in Coconut source)

                return float(t)  #239 (line in Coconut source)



        if _coconut_match_check_0 is False:  #235 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _seconds', _coconut_match_args, _coconut_match_kwargs)  #235 (line in Coconut source)




def _diff(fix: bool, t: T.Any) -> str:  #242 (line in Coconut source)
    seconds_ = _seconds(t)  #243 (line in Coconut source)
    fitting = [(about, unit) for least, about, unit in _ranges if abs(seconds_) >= least]  #244 (line in Coconut source)
    about, unit = fitting[0]  #245 (line in Coconut source)
    text = format(about, abs(round(seconds_ / unit)))  #246 (line in Coconut source)
    return (  #247 (line in Coconut source)
        "in " + text if fix and seconds_ > 0 else  #248 (line in Coconut source)
        text + " ago" if fix and seconds_ < 0 else  #249 (line in Coconut source)
        text)  #250 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_diff)  #242 (line in Coconut source)


@_coconut_tco  #254 (line in Coconut source)
def diff(fix: bool) -> Format:  #254 (line in Coconut source)
    """
    diff :: RealFrac n => Bool -> Format r (n -> r)
    -- about how long a time is, like "3 minutes" or "half an hour", and
    --  whether it's ahead ("in 3 minutes") or behind ("3 minutes ago") if fix
    """  #259 (line in Coconut source)
    return _coconut_tail_call_of(later)(_coconut_partial(_diff, fix))  #260 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(diff)  #254 (line in Coconut source)


@_coconut_tco  #263 (line in Coconut source)
def _count(unit: float, places: int) -> Format:  #263 (line in Coconut source)
    return _coconut_tail_call_of(mapf)(lambda t: abs(_seconds(t)) / unit, fixed(places))  #264 (line in Coconut source)


#: years :: RealFrac n => Int -> Format r (n -> r)
#: -- how many years the time is, with that many digits after the decimal point
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_count)  #263 (line in Coconut source)


years = _coconut_partial(_count, 365 * _day)  #269 (line in Coconut source)

#: days :: RealFrac n => Int -> Format r (n -> r)
days = _coconut_partial(_count, _day)  #272 (line in Coconut source)

#: hours :: RealFrac n => Int -> Format r (n -> r)
hours = _coconut_partial(_count, _hour)  #275 (line in Coconut source)

#: minutes :: RealFrac n => Int -> Format r (n -> r)
minutes = _coconut_partial(_count, _minute)  #278 (line in Coconut source)

#: seconds :: RealFrac n => Int -> Format r (n -> r)
seconds = _coconut_partial(_count, 1)  #281 (line in Coconut source)


@_coconut_tco  #284 (line in Coconut source)
def customDiffComponents(components: AsFormat) -> Format:  #284 (line in Coconut source)
    """
    customDiffComponents :: RealFrac n => Format Builder (Integer -> Integer -> Integer -> Integer -> Builder) ->
        Format r (n -> r)
    -- writes the days, hours, minutes, and seconds
    """  #289 (line in Coconut source)
    @_coconut_tco  #290 (line in Coconut source)
    def _coconut_where_written_0(t: T.Any) -> str:  #291 (line in Coconut source)
        _coconut_where_seconds__0 = round(_seconds(t))  #293 (line in Coconut source)
        _coconut_where_minutes__0 = _coconut_where_seconds__0 // 60  #294 (line in Coconut source)
        _coconut_where_hours__0 = _coconut_where_minutes__0 // 60  #295 (line in Coconut source)
        _coconut_where_days__0 = _coconut_where_hours__0 // 24  #296 (line in Coconut source)


        #: diffComponents :: RealFrac n => Format r (n -> r)
        #: -- like 01:02:03:04, for a day, two hours, three minutes, and four seconds
        return _coconut_tail_call_of(format)(components, _coconut_where_days__0, _coconut_where_hours__0 % 24, _coconut_where_minutes__0 % 60, _coconut_where_seconds__0 % 60)  #292 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_written_0, None, lambda: {"T": lambda: T, "str": lambda: str})  #291 (line in Coconut source)


    return _coconut_tail_call_of(later)(_coconut_where_written_0)  #290 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(customDiffComponents)  #284 (line in Coconut source)


diffComponents = customDiffComponents(  #301 (line in Coconut source)
    left(2, "0") % ":" % left(2, "0") % ":" % left(2, "0") % ":" % left(2, "0"))  #302 (line in Coconut source)


__all__ = [  #306 (line in Coconut source)
    "fmt",  #307 (line in Coconut source)
    "customTimeFmt",  #308 (line in Coconut source)
    "tz",  #309 (line in Coconut source)
    "tzName",  #310 (line in Coconut source)
    "datetime",  #311 (line in Coconut source)
    "hm",  #312 (line in Coconut source)
    "hms",  #313 (line in Coconut source)
    "hmsL",  #314 (line in Coconut source)
    "hmsPL",  #315 (line in Coconut source)
    "dayHalf",  #316 (line in Coconut source)
    "dayHalfU",  #317 (line in Coconut source)
    "hour24",  #318 (line in Coconut source)
    "hour12",  #319 (line in Coconut source)
    "hour24S",  #320 (line in Coconut source)
    "hour12S",  #321 (line in Coconut source)
    "minute",  #322 (line in Coconut source)
    "second",  #323 (line in Coconut source)
    "pico",  #324 (line in Coconut source)
    "decimals",  #325 (line in Coconut source)
    "epoch",  #326 (line in Coconut source)
    "dateSlash",  #327 (line in Coconut source)
    "dateDash",  #328 (line in Coconut source)
    "dateSlashL",  #329 (line in Coconut source)
    "year",  #330 (line in Coconut source)
    "yy",  #331 (line in Coconut source)
    "century",  #332 (line in Coconut source)
    "monthName",  #333 (line in Coconut source)
    "monthNameShort",  #334 (line in Coconut source)
    "month",  #335 (line in Coconut source)
    "dayOfMonth",  #336 (line in Coconut source)
    "dayOfMonthOrd",  #337 (line in Coconut source)
    "dayOfMonthS",  #338 (line in Coconut source)
    "day",  #339 (line in Coconut source)
    "weekYear",  #340 (line in Coconut source)
    "weekYY",  #341 (line in Coconut source)
    "weekCentury",  #342 (line in Coconut source)
    "week",  #343 (line in Coconut source)
    "dayOfWeek",  #344 (line in Coconut source)
    "dayNameShort",  #345 (line in Coconut source)
    "dayName",  #346 (line in Coconut source)
    "weekFromZero",  #347 (line in Coconut source)
    "dayOfWeekFromZero",  #348 (line in Coconut source)
    "weekOfYearMon",  #349 (line in Coconut source)
    "diff",  #350 (line in Coconut source)
    "years",  #351 (line in Coconut source)
    "days",  #352 (line in Coconut source)
    "hours",  #353 (line in Coconut source)
    "minutes",  #354 (line in Coconut source)
    "seconds",  #355 (line in Coconut source)
    "customDiffComponents",  #356 (line in Coconut source)
    "diffComponents"]  #357 (line in Coconut source)
