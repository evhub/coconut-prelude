#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x94a2419a

# Compiled with Coconut version 3.4.0-post_dev140
# This file was compiled from ../../prelude-source/Witch/Instances.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Witch.Instances: the conversions between the prelude's own types. (Those between numbers,
and between a newtype and what it wraps, are rules in Witch.Internal.)
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev140', '39', True)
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)
from fractions import Fraction as _Fraction  #7 (line in Coconut source)

from prelude.base.types import Maybe  #9 (line in Coconut source)
from prelude.Data.Fixed import Pico  #10 (line in Coconut source)
from prelude.Data.List.NonEmpty import NonEmpty  #11 (line in Coconut source)
from prelude.Data.List.NonEmpty import nonEmpty  #11 (line in Coconut source)
from prelude.Data.Sequence import Seq  #12 (line in Coconut source)
from prelude.Data.Set import toAscList  #13 (line in Coconut source)
from prelude.Data.Time.Calendar import CalendarDiffDays  #14 (line in Coconut source)
from prelude.Data.Time.Calendar import Day  #14 (line in Coconut source)
from prelude.Data.Time.Calendar import DayOfWeek  #14 (line in Coconut source)
from prelude.Data.Time.Calendar import dayOfWeek  #14 (line in Coconut source)
from prelude.Data.Time.Clock import DiffTime  #15 (line in Coconut source)
from prelude.Data.Time.Clock import NominalDiffTime  #15 (line in Coconut source)
from prelude.Data.Time.Clock import UniversalTime  #15 (line in Coconut source)
from prelude.Data.Time.Clock import UTCTime  #15 (line in Coconut source)
from prelude.Data.Time.Clock import nominalDiffTimeToSeconds  #15 (line in Coconut source)
from prelude.Data.Time.Clock import posixSecondsToUTCTime  #15 (line in Coconut source)
from prelude.Data.Time.Clock import secondsToDiffTime  #15 (line in Coconut source)
from prelude.Data.Time.Clock import secondsToNominalDiffTime  #15 (line in Coconut source)
from prelude.Data.Time.Clock import utcTimeToPOSIXSeconds  #15 (line in Coconut source)
from prelude.Data.Time.Clock.POSIX import systemToPOSIXTime  #26 (line in Coconut source)
from prelude.Data.Time.Clock.System import SystemTime  #27 (line in Coconut source)
from prelude.Data.Time.Clock.System import systemToTAITime  #27 (line in Coconut source)
from prelude.Data.Time.Clock.System import systemToUTCTime  #27 (line in Coconut source)
from prelude.Data.Time.Clock.System import utcToSystemTime  #27 (line in Coconut source)
from prelude.Data.Time.Clock.TAI import AbsoluteTime  #33 (line in Coconut source)
from prelude.Data.Time.LocalTime import CalendarDiffTime  #34 (line in Coconut source)
from prelude.Data.Time.LocalTime import TimeOfDay  #34 (line in Coconut source)
from prelude.Data.Time.LocalTime import ZonedTime  #34 (line in Coconut source)
from prelude.Data.Time.LocalTime import calendarTimeDays  #34 (line in Coconut source)
from prelude.Data.Time.LocalTime import calendarTimeTime  #34 (line in Coconut source)
from prelude.Data.Time.LocalTime import dayFractionToTimeOfDay  #34 (line in Coconut source)
from prelude.Data.Time.LocalTime import timeOfDayToDayFraction  #34 (line in Coconut source)
from prelude.Data.Time.LocalTime import timeOfDayToTime  #34 (line in Coconut source)
from prelude.Data.Time.LocalTime import timeToTimeOfDay  #34 (line in Coconut source)
from prelude.Data.Time.LocalTime import zonedTimeToUTC  #34 (line in Coconut source)
from prelude.Witch.Internal import From  #46 (line in Coconut source)
from prelude.Witch.Internal import TryFrom  #46 (line in Coconut source)


# Containers:


@TryFrom  #52 (line in Coconut source)
@_coconut_tco  #53 (line in Coconut source)
@_coconut_lazy_annotated  #53 (line in Coconut source)
def _list_to_nonempty(xs: list) -> Maybe[NonEmpty]:  #53 (line in Coconut source)
    return _coconut_tail_call_of(nonEmpty)(xs)  #53 (line in Coconut source)



@From  #56 (line in Coconut source)
@_coconut_lazy_annotated  #57 (line in Coconut source)
def _nonempty_to_list(xs: NonEmpty) -> list:  #57 (line in Coconut source)
    return [xs.head, *xs.tail]  #57 (line in Coconut source)



@From  #60 (line in Coconut source)
@_coconut_lazy_annotated  #61 (line in Coconut source)
def _list_to_set(xs: list) -> frozenset:  #61 (line in Coconut source)
    return frozenset(xs)  #61 (line in Coconut source)



@From  #64 (line in Coconut source)
@_coconut_tco  #65 (line in Coconut source)
@_coconut_lazy_annotated  #65 (line in Coconut source)
def _set_to_list(xs: frozenset) -> list:  #65 (line in Coconut source)
    return _coconut_tail_call_of(toAscList)(xs)  #65 (line in Coconut source)



@From  #68 (line in Coconut source)
@_coconut_tco  #69 (line in Coconut source)
@_coconut_lazy_annotated  #69 (line in Coconut source)
def _list_to_map(items: list) -> frozendict:  #69 (line in Coconut source)
    return _coconut_tail_call_of(frozendict)(items)  #69 (line in Coconut source)



@From  #72 (line in Coconut source)
@_coconut_lazy_annotated  #73 (line in Coconut source)
def _list_to_dict(items: list) -> dict:  #73 (line in Coconut source)
    return dict(items)  #73 (line in Coconut source)



@From  #76 (line in Coconut source)
@_coconut_lazy_annotated  #77 (line in Coconut source)
def _map_to_list(m: frozendict) -> list:  #77 (line in Coconut source)
    return sorted(m.items(), key=_coconut.operator.itemgetter((0)))  #77 (line in Coconut source)



@From  #80 (line in Coconut source)
@_coconut_lazy_annotated  #81 (line in Coconut source)
def _dict_to_list(m: dict) -> list:  #81 (line in Coconut source)
    return sorted(m.items(), key=_coconut.operator.itemgetter((0)))  #81 (line in Coconut source)



@From  #84 (line in Coconut source)
@_coconut_tco  #85 (line in Coconut source)
@_coconut_lazy_annotated  #85 (line in Coconut source)
def _dict_to_map(m: dict) -> frozendict:  #85 (line in Coconut source)
    return _coconut_tail_call_of(frozendict)(m)  #85 (line in Coconut source)



@From  #88 (line in Coconut source)
@_coconut_lazy_annotated  #89 (line in Coconut source)
def _map_to_dict(m: frozendict) -> dict:  #89 (line in Coconut source)
    return dict(m)  #89 (line in Coconut source)



@From  #92 (line in Coconut source)
@_coconut_tco  #93 (line in Coconut source)
@_coconut_lazy_annotated  #93 (line in Coconut source)
def _list_to_seq(xs: list) -> Seq:  #93 (line in Coconut source)
    return _coconut_tail_call_of(Seq)(*xs)  #93 (line in Coconut source)



@From  #96 (line in Coconut source)
@_coconut_lazy_annotated  #97 (line in Coconut source)
def _seq_to_list(xs: Seq) -> list:  #97 (line in Coconut source)
    return list(xs)  #97 (line in Coconut source)



@From  #100 (line in Coconut source)
@_coconut_lazy_annotated  #101 (line in Coconut source)
def _string_to_text(chars: list) -> str:  #101 (line in Coconut source)
    return "".join(chars)  #101 (line in Coconut source)



@From  #104 (line in Coconut source)
@_coconut_lazy_annotated  #105 (line in Coconut source)
def _text_to_string(text: str) -> list:  #105 (line in Coconut source)
    return list(text)  #105 (line in Coconut source)


# Times:



@From  #111 (line in Coconut source)
@_coconut_tco  #112 (line in Coconut source)
@_coconut_lazy_annotated  #112 (line in Coconut source)
def _int_to_day(n: int) -> Day:  #112 (line in Coconut source)
    return _coconut_tail_call_of(Day)(n)  #112 (line in Coconut source)



@From  #115 (line in Coconut source)
@_coconut_lazy_annotated  #116 (line in Coconut source)
def _day_to_int(day: Day) -> int:  #116 (line in Coconut source)
    return day.toModifiedJulianDay  #116 (line in Coconut source)



@From  #119 (line in Coconut source)
@_coconut_tco  #120 (line in Coconut source)
@_coconut_lazy_annotated  #120 (line in Coconut source)
def _day_to_weekday(day: Day) -> DayOfWeek:  #120 (line in Coconut source)
    return _coconut_tail_call_of(dayOfWeek)(day)  #120 (line in Coconut source)



@From  #123 (line in Coconut source)
@_coconut_tco  #124 (line in Coconut source)
@_coconut_lazy_annotated  #124 (line in Coconut source)
def _fraction_to_ut1(x: _Fraction) -> UniversalTime:  #124 (line in Coconut source)
    return _coconut_tail_call_of(UniversalTime)(x)  #124 (line in Coconut source)



@From  #127 (line in Coconut source)
@_coconut_lazy_annotated  #128 (line in Coconut source)
def _ut1_to_fraction(t: UniversalTime) -> _Fraction:  #128 (line in Coconut source)
    return t.getModJulianDate  #128 (line in Coconut source)



@From  #131 (line in Coconut source)
@_coconut_tco  #132 (line in Coconut source)
@_coconut_lazy_annotated  #132 (line in Coconut source)
def _pico_to_difftime(x: Pico) -> DiffTime:  #132 (line in Coconut source)
    return _coconut_tail_call_of(secondsToDiffTime)(x)  #132 (line in Coconut source)



@From  #135 (line in Coconut source)
@_coconut_tco  #136 (line in Coconut source)
@_coconut_lazy_annotated  #136 (line in Coconut source)
def _difftime_to_pico(t: DiffTime) -> Pico:  #136 (line in Coconut source)
    return _coconut_tail_call_of(Pico.MkFixed)(t.picoseconds)  #136 (line in Coconut source)



@From  #139 (line in Coconut source)
@_coconut_tco  #140 (line in Coconut source)
@_coconut_lazy_annotated  #140 (line in Coconut source)
def _pico_to_nominal(x: Pico) -> NominalDiffTime:  #140 (line in Coconut source)
    return _coconut_tail_call_of(secondsToNominalDiffTime)(x)  #140 (line in Coconut source)



@From  #143 (line in Coconut source)
@_coconut_tco  #144 (line in Coconut source)
@_coconut_lazy_annotated  #144 (line in Coconut source)
def _nominal_to_pico(t: NominalDiffTime) -> Pico:  #144 (line in Coconut source)
    return _coconut_tail_call_of(Pico)(nominalDiffTimeToSeconds(t))  #144 (line in Coconut source)



@From  #147 (line in Coconut source)
@_coconut_tco  #148 (line in Coconut source)
@_coconut_lazy_annotated  #148 (line in Coconut source)
def _system_to_posix(t: SystemTime) -> NominalDiffTime:  #148 (line in Coconut source)
    return _coconut_tail_call_of(systemToPOSIXTime)(t)  #148 (line in Coconut source)



@From  #151 (line in Coconut source)
@_coconut_tco  #152 (line in Coconut source)
@_coconut_lazy_annotated  #152 (line in Coconut source)
def _utc_to_posix(t: UTCTime) -> NominalDiffTime:  #152 (line in Coconut source)
    return _coconut_tail_call_of(utcTimeToPOSIXSeconds)(t)  #152 (line in Coconut source)



@From  #155 (line in Coconut source)
@_coconut_tco  #156 (line in Coconut source)
@_coconut_lazy_annotated  #156 (line in Coconut source)
def _posix_to_utc(t: NominalDiffTime) -> UTCTime:  #156 (line in Coconut source)
    return _coconut_tail_call_of(posixSecondsToUTCTime)(t)  #156 (line in Coconut source)



@From  #159 (line in Coconut source)
@_coconut_tco  #160 (line in Coconut source)
@_coconut_lazy_annotated  #160 (line in Coconut source)
def _utc_to_system(t: UTCTime) -> SystemTime:  #160 (line in Coconut source)
    return _coconut_tail_call_of(utcToSystemTime)(t)  #160 (line in Coconut source)



@From  #163 (line in Coconut source)
@_coconut_tco  #164 (line in Coconut source)
@_coconut_lazy_annotated  #164 (line in Coconut source)
def _system_to_tai(t: SystemTime) -> AbsoluteTime:  #164 (line in Coconut source)
    return _coconut_tail_call_of(systemToTAITime)(t)  #164 (line in Coconut source)



@From  #167 (line in Coconut source)
@_coconut_tco  #168 (line in Coconut source)
@_coconut_lazy_annotated  #168 (line in Coconut source)
def _system_to_utc(t: SystemTime) -> UTCTime:  #168 (line in Coconut source)
    return _coconut_tail_call_of(systemToUTCTime)(t)  #168 (line in Coconut source)



@From  #171 (line in Coconut source)
@_coconut_tco  #172 (line in Coconut source)
@_coconut_lazy_annotated  #172 (line in Coconut source)
def _difftime_to_time_of_day(t: DiffTime) -> TimeOfDay:  #172 (line in Coconut source)
    return _coconut_tail_call_of(timeToTimeOfDay)(t)  #172 (line in Coconut source)



@From  #175 (line in Coconut source)
@_coconut_tco  #176 (line in Coconut source)
@_coconut_lazy_annotated  #176 (line in Coconut source)
def _fraction_to_time_of_day(x: _Fraction) -> TimeOfDay:  #176 (line in Coconut source)
    return _coconut_tail_call_of(dayFractionToTimeOfDay)(x)  #176 (line in Coconut source)



@From  #179 (line in Coconut source)
@_coconut_tco  #180 (line in Coconut source)
@_coconut_lazy_annotated  #180 (line in Coconut source)
def _time_of_day_to_difftime(t: TimeOfDay) -> DiffTime:  #180 (line in Coconut source)
    return _coconut_tail_call_of(timeOfDayToTime)(t)  #180 (line in Coconut source)



@From  #183 (line in Coconut source)
@_coconut_tco  #184 (line in Coconut source)
@_coconut_lazy_annotated  #184 (line in Coconut source)
def _time_of_day_to_fraction(t: TimeOfDay) -> _Fraction:  #184 (line in Coconut source)
    return _coconut_tail_call_of(timeOfDayToDayFraction)(t)  #184 (line in Coconut source)



@From  #187 (line in Coconut source)
@_coconut_tco  #188 (line in Coconut source)
@_coconut_lazy_annotated  #188 (line in Coconut source)
def _calendar_days(d: CalendarDiffDays) -> CalendarDiffTime:  #188 (line in Coconut source)
    return _coconut_tail_call_of(calendarTimeDays)(d)  #188 (line in Coconut source)



@From  #191 (line in Coconut source)
@_coconut_tco  #192 (line in Coconut source)
@_coconut_lazy_annotated  #192 (line in Coconut source)
def _calendar_time(t: NominalDiffTime) -> CalendarDiffTime:  #192 (line in Coconut source)
    return _coconut_tail_call_of(calendarTimeTime)(t)  #192 (line in Coconut source)



@From  #195 (line in Coconut source)
@_coconut_tco  #196 (line in Coconut source)
@_coconut_lazy_annotated  #196 (line in Coconut source)
def _zoned_to_utc(t: ZonedTime) -> UTCTime:  #196 (line in Coconut source)
    return _coconut_tail_call_of(zonedTimeToUTC)(t)  #196 (line in Coconut source)



__all__: T.List[str] = []  #199 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #199 (line in Coconut source)
