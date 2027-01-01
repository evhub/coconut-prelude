#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xde778497

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../../prelude-source/Data/Time/Clock/TAI.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Time.Clock.TAI: International Atomic Time, which counts leap seconds.
Converting to and from UTC takes a LeapSecondMap, the number of seconds
that TAI was ahead of UTC on each day: a function from a Day to a Maybe.

    leap = day => Just(37) if day >= fromGregorian(2017, 1, 1) else nothing
    utcToTAITime(leap, t)
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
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



if TYPE_CHECKING:  #10 (line in Coconut source)
    import typing as T  #10 (line in Coconut source)
else:  #10 (line in Coconut source)
    try:  #10 (line in Coconut source)
        T = _coconut.typing  #10 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #10 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #10 (line in Coconut source)
import time as _time  #11 (line in Coconut source)
from fractions import Fraction as _Fraction  #12 (line in Coconut source)

from prelude.base.types import Maybe  #14 (line in Coconut source)
from prelude.base.types import Just  #14 (line in Coconut source)
from prelude.base.types import nothing  #14 (line in Coconut source)
from prelude.base.classes import bind  #15 (line in Coconut source)
from prelude.base.io import IO  #16 (line in Coconut source)
from prelude.Data.Time.Calendar import Day  #17 (line in Coconut source)
from prelude.Data.Time.Calendar import addDays  #17 (line in Coconut source)
from prelude.Data.Time.Clock import DiffTime  #18 (line in Coconut source)
from prelude.Data.Time.Clock import UTCTime  #18 (line in Coconut source)
from prelude.Data.Time.Clock import _PICO  #18 (line in Coconut source)
from prelude.Data.Time.Clock import _to_pico  #18 (line in Coconut source)


if TYPE_CHECKING:  #21 (line in Coconut source)
    LeapSecondMap = _coconut.TypeAliasType("LeapSecondMap", '_coconut.typing.Callable[[Day], Maybe[int]]')  # type: _coconut.typing.TypeAlias  #21 (line in Coconut source)
else:  #21 (line in Coconut source)
    LeapSecondMap = _coconut_type_alias('LeapSecondMap', '_coconut.typing.Callable[[Day], Maybe[int]]', _coconut.globals())  #21 (line in Coconut source)



class AbsoluteTime(_coconut.NamedTuple("AbsoluteTime", [("sinceEpoch", 'DiffTime')])):  #24 (line in Coconut source)
    """
    data AbsoluteTime
    -- TAI, as the time since taiEpoch; shown as YYYY-MM-DD HH:MM:SS TAI
    """  #28 (line in Coconut source)

    __slots__ = ()  #24 (line in Coconut source)
    _coconut_is_data = True  #24 (line in Coconut source)
    __match_args__ = ('sinceEpoch',)  #24 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #24 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #24 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #24 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #24 (line in Coconut source)
    def __eq__(self, other):  #24 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #24 (line in Coconut source)
    def __hash__(self):  #24 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #24 (line in Coconut source)
    if not TYPE_CHECKING:  #24 (line in Coconut source)
        sinceEpoch: DiffTime  #24 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #24 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #24 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #24 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #24 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #24 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (sinceEpoch,) = _coconut.data_field_getters(1)  #24 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #24 (line in Coconut source)

    def __show__(self) -> str:  #30 (line in Coconut source)
        _coconut_where_days_0, _coconut_where_pico_0 = divmod(self.sinceEpoch.picoseconds, 86400 * _PICO)  #33 (line in Coconut source)


        #: taiEpoch :: AbsoluteTime
        #: -- 1858-11-17 00:00:00 TAI
        return (UTCTime(Day(_coconut_where_days_0), DiffTime(_coconut_where_pico_0)).__show__()[:-3] + "TAI")  #31 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('sinceEpoch',))  #33 (line in Coconut source)

taiEpoch: AbsoluteTime = AbsoluteTime(DiffTime(0))  #38 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #38 (line in Coconut source)


def addAbsoluteTime(x: T.Any, t: AbsoluteTime) -> AbsoluteTime:  #41 (line in Coconut source)
    """
    addAbsoluteTime :: DiffTime -> AbsoluteTime -> AbsoluteTime
    """  #44 (line in Coconut source)
    return AbsoluteTime(t.sinceEpoch + x)  #45 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(addAbsoluteTime)  #41 (line in Coconut source)


def diffAbsoluteTime(a: AbsoluteTime, b: AbsoluteTime) -> DiffTime:  #48 (line in Coconut source)
    """
    diffAbsoluteTime :: AbsoluteTime -> AbsoluteTime -> DiffTime
    -- a - b
    """  #52 (line in Coconut source)
    return a.sinceEpoch - b.sinceEpoch  #53 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(diffAbsoluteTime)  #48 (line in Coconut source)


def taiNominalDayStart(day: Day) -> AbsoluteTime:  #56 (line in Coconut source)
    """
    taiNominalDayStart :: Day -> AbsoluteTime
    """  #59 (line in Coconut source)
    return AbsoluteTime(DiffTime(day.toModifiedJulianDay * 86400 * _PICO))  #60 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(taiNominalDayStart)  #56 (line in Coconut source)


@_coconut_tco  #63 (line in Coconut source)
def utcDayLength(leap: LeapSecondMap, day: Day) -> Maybe[DiffTime]:  #63 (line in Coconut source)
    """
    utcDayLength :: LeapSecondMap -> Day -> Maybe DiffTime
    -- 86401 seconds for a day that ends with a leap second
    """  #67 (line in Coconut source)
    return _coconut_tail_call_of((bind))(leap(day),  #68 (line in Coconut source)
        (lambda a: (fmap)(lambda b: DiffTime((86400 + b - a) * _PICO), leap(addDays(1, day)))))  #69 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(utcDayLength)  #63 (line in Coconut source)


def _day_start(leap: LeapSecondMap, day: Day) -> Maybe[AbsoluteTime]:  #73 (line in Coconut source)
    return (fmap)(lambda seconds: addAbsoluteTime(seconds, taiNominalDayStart(day)), leap(day))  #74 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_day_start)  #73 (line in Coconut source)


def utcToTAITime(leap: LeapSecondMap, t: UTCTime) -> Maybe[AbsoluteTime]:  #77 (line in Coconut source)
    """
    utcToTAITime :: LeapSecondMap -> UTCTime -> Maybe AbsoluteTime
    """  #80 (line in Coconut source)
    return (fmap)(_coconut_partial(addAbsoluteTime, t.utctDayTime), _day_start(leap, t.utctDay))  #81 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(utcToTAITime)  #77 (line in Coconut source)


@_coconut_tco  #84 (line in Coconut source)
def _utc_from(leap: LeapSecondMap, t: AbsoluteTime, day: Day) -> Maybe[UTCTime]:  #84 (line in Coconut source)
    """t in UTC, starting from a guess at its day."""  #85 (line in Coconut source)
    while True:  #84 (line in Coconut source)
        _coconut_case_match_to_0 = (_day_start(leap, day), utcDayLength(leap, day))  #85 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #87 (line in Coconut source)
        if TYPE_CHECKING:  #87 (line in Coconut source)
            _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #87 (line in Coconut source)
            _coconut_match_set_name_start = _coconut.unmatched  #87 (line in Coconut source)
            _coconut_match_set_name_length = _coconut.unmatched  #87 (line in Coconut source)
            start = _coconut.unmatched  #87 (line in Coconut source)
            length = _coconut.unmatched  #87 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 2):  #87 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_case_match_to_0[0]  #87 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_case_match_to_0[1]  #87 (line in Coconut source)
            if (_coconut.isinstance(_coconut_match_temp_0, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))) and (_coconut.isinstance(_coconut_match_temp_1, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))):  #87 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_fields(_coconut_match_temp_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #87 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_1, Just, 'Just', 1)  # type: _coconut_matched_fields  #87 (line in Coconut source)
                if (_coconut_match_temp_2 is not None) and (_coconut_match_temp_3 is not None):  #87 (line in Coconut source)
                    _coconut_match_set_name_start = _coconut_match_temp_2[0]  #87 (line in Coconut source)
                    _coconut_match_set_name_length = _coconut_match_temp_3[0]  #87 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #87 (line in Coconut source)
        if _coconut_case_match_check_0:  #87 (line in Coconut source)
            start = _coconut_match_set_name_start  #87 (line in Coconut source)
            length = _coconut_match_set_name_length  #87 (line in Coconut source)
        if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #87 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (Just(start), Just(length))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #87 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #87 (line in Coconut source)
            since = diffAbsoluteTime(t, start)  #88 (line in Coconut source)
            days = since.picoseconds // length.picoseconds  #89 (line in Coconut source)
            if days == 0:  #92 (line in Coconut source)
                return _coconut_tail_call_of(Just)(UTCTime(day, since))  #91 (line in Coconut source)
            try:  #93 (line in Coconut source)
                _coconut_tre_check_0 = _utc_from is _coconut_recursive_func_0  #93 (line in Coconut source)
            except _coconut.NameError:  #93 (line in Coconut source)
                _coconut_tre_check_0 = False  #93 (line in Coconut source)
            if not TYPE_CHECKING and _coconut_tre_check_0:  #93 (line in Coconut source)
                (leap, t, day,) = (leap, t, addDays(days, day),)  #93 (line in Coconut source)
                continue  #93 (line in Coconut source)
            else:  #93 (line in Coconut source)
                return _coconut_tail_call_of(_utc_from)(leap, t, addDays(days, day))  #93 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #95 (line in Coconut source)
            return nothing  #96 (line in Coconut source)
        return None  #84 (line in Coconut source)

_coconut_recursive_func_0 = _utc_from  #84 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_utc_from)  #84 (line in Coconut source)


@_coconut_tco  #99 (line in Coconut source)
def taiToUTCTime(leap: LeapSecondMap, t: AbsoluteTime) -> Maybe[UTCTime]:  #99 (line in Coconut source)
    """
    taiToUTCTime :: LeapSecondMap -> AbsoluteTime -> Maybe UTCTime
    """  #102 (line in Coconut source)
    return _coconut_tail_call_of(_utc_from)(leap, t, Day(t.sinceEpoch.picoseconds // (86400 * _PICO)))  #103 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(taiToUTCTime)  #99 (line in Coconut source)


@_coconut_tco  #106 (line in Coconut source)
def _read_tai() -> AbsoluteTime:  #106 (line in Coconut source)
    """The TAI clock's time, which counts from 1970-01-01 00:00:00 TAI."""  #107 (line in Coconut source)
    return _coconut_tail_call_of(addAbsoluteTime)(  #108 (line in Coconut source)
        _Fraction(_time.clock_gettime_ns(_time.CLOCK_TAI), 10**9),  #109 (line in Coconut source)
        taiNominalDayStart(Day(40587)))  #110 (line in Coconut source)


#: taiClock :: Maybe (DiffTime, IO AbsoluteTime)
#: -- the system's TAI clock's resolution and how to read it, if it has one
#: --  (many systems have one that isn't set, and gives UTC)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_read_tai)  #106 (line in Coconut source)


taiClock: Maybe[(_coconut.typing.Tuple[DiffTime, IO[AbsoluteTime]])] = Just(  #117 (line in Coconut source)
    (DiffTime(_to_pico(_time.clock_getres(_time.CLOCK_TAI))), IO(_read_tai))  #118 (line in Coconut source)
    ) if hasattr(_time, "CLOCK_TAI") else nothing  #119 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #117 (line in Coconut source)


__all__ = [  #122 (line in Coconut source)
    "AbsoluteTime",  #123 (line in Coconut source)
    "taiEpoch",  #124 (line in Coconut source)
    "addAbsoluteTime",  #125 (line in Coconut source)
    "diffAbsoluteTime",  #126 (line in Coconut source)
    "taiNominalDayStart",  #127 (line in Coconut source)
    "LeapSecondMap",  #128 (line in Coconut source)
    "utcDayLength",  #129 (line in Coconut source)
    "utcToTAITime",  #130 (line in Coconut source)
    "taiToUTCTime",  #131 (line in Coconut source)
    "taiClock"]  #132 (line in Coconut source)
