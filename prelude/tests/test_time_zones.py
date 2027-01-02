#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x75b7fd11

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../prelude-source/tests/test_time_zones.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for Data.Time.Zones (the tz package)."""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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



import os  #3 (line in Coconut source)
if TYPE_CHECKING:  #4 (line in Coconut source)
    import typing as T  #4 (line in Coconut source)
else:  #4 (line in Coconut source)
    try:  #4 (line in Coconut source)
        T = _coconut.typing  #4 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #4 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #4 (line in Coconut source)
import zoneinfo  #5 (line in Coconut source)
from datetime import datetime  #6 (line in Coconut source)
from datetime import timedelta  #6 (line in Coconut source)
from datetime import timezone  #6 (line in Coconut source)
from struct import pack  #7 (line in Coconut source)

import pytest  #9 (line in Coconut source)

from prelude.base.io import unIO  #11 (line in Coconut source)
from prelude.base.show import show  #12 (line in Coconut source)
from prelude.base.types import ErrorCall  #13 (line in Coconut source)
from prelude.base.types import Just  #13 (line in Coconut source)
from prelude.base.types import nothing  #13 (line in Coconut source)
from prelude.Data.Default import def_  #14 (line in Coconut source)
from prelude.Data.Fixed import Pico  #15 (line in Coconut source)
from prelude.Data.Time import fromGregorian  #16 (line in Coconut source)
from prelude.Data.Time import LocalTime  #16 (line in Coconut source)
from prelude.Data.Time import minutesToTimeZone  #16 (line in Coconut source)
from prelude.Data.Time import TimeOfDay  #16 (line in Coconut source)
from prelude.Data.Time import timeOfDayToTime  #16 (line in Coconut source)
from prelude.Data.Time import TimeZone  #16 (line in Coconut source)
from prelude.Data.Time import UTCTime  #16 (line in Coconut source)
_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude.Data.Time.Zones")  # NOQA (all of it is tested)  #25 (line in Coconut source)
from prelude.Data.Time.Zones import *  # NOQA (all of it is tested)  #25 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA (all of it is tested)  #25 (line in Coconut source)
from prelude.Data.Time.Zones.All import tzByName  #26 (line in Coconut source)
from prelude.Data.Time.Zones.Read import parseOlson  #27 (line in Coconut source)
from prelude.tests.helpers import raised  #28 (line in Coconut source)
from prelude.Text.Read import readMaybe  #29 (line in Coconut source)

names = sorted(zoneinfo.available_timezones())  #31 (line in Coconut source)
needs_database = pytest.mark.skipif(  #32 (line in Coconut source)
    not names, reason="there's no database of time zones here")  #33 (line in Coconut source)


@_coconut_tco  #37 (line in Coconut source)
def _local(year: int, month: int, day: int, h: int, m: int, s: T.Any) -> LocalTime:  #37 (line in Coconut source)
    return _coconut_tail_call_of(LocalTime)(fromGregorian(year, month, day), TimeOfDay(h, m, s))  #38 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_local)  #37 (line in Coconut source)


@_coconut_tco  #41 (line in Coconut source)
def _utc(year: int, month: int, day: int, h: int, m: int, s: T.Any) -> UTCTime:  #41 (line in Coconut source)
    return _coconut_tail_call_of(UTCTime)(fromGregorian(year, month, day), timeOfDayToTime(TimeOfDay(h, m, s)))  #42 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_utc)  #41 (line in Coconut source)


@_coconut_tco  #45 (line in Coconut source)
def _load(name: str) -> TZ:  #45 (line in Coconut source)
    return _coconut_tail_call_of(unIO)(loadTZFromDB(name))  #45 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_load)  #45 (line in Coconut source)


def test_utc() -> None:  #48 (line in Coconut source)
    assert timeZoneForPOSIX(utcTZ, 0) == TimeZone(0, False, "UTC")  #49 (line in Coconut source)
    assert diffForPOSIX(utcTZ, 0) == 0 and def_(TZ) == utcTZ  #50 (line in Coconut source)
    assert diffForAbbr(utcTZ, "UTC") == Just(0) and diffForAbbr(utcTZ, "XYZ") == nothing  #51 (line in Coconut source)
    assert readMaybe(show(utcTZ), TZ) == Just(utcTZ)  #52 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_utc)  #48 (line in Coconut source)


winter, summer = TimeZone(60, False, "CET"), TimeZone(120, True, "CEST")  #55 (line in Coconut source)


@needs_database  #58 (line in Coconut source)
@_coconut_lazy_annotated  #59 (line in Coconut source)
def test_changes() -> None:  #59 (line in Coconut source)
    tz = _load("Europe/Budapest")  #60 (line in Coconut source)
    full = _coconut_partial(localTimeToUTCFull, tz)  #61 (line in Coconut source)
    assert full(_local(1970, 1, 1, 1, 0, 0)) == LTUUnique(  #62 (line in Coconut source)
        _utc(1970, 1, 1, 0, 0, 0), winter)  #63 (line in Coconut source)
    # (the clocks skip this hour)
    assert full(_local(2014, 3, 30, 2, 15, 15)) == LTUNone(  #66 (line in Coconut source)
        _utc(2014, 3, 30, 1, 15, 15), winter)  #67 (line in Coconut source)
    assert full(_local(2014, 3, 30, 3, 15, 15)) == LTUUnique(  #69 (line in Coconut source)
        _utc(2014, 3, 30, 1, 15, 15), summer)  #70 (line in Coconut source)
    precise = Pico("8.987654321999")  #72 (line in Coconut source)
    assert full(_local(2014, 4, 5, 6, 7, precise)) == LTUUnique(  #73 (line in Coconut source)
        _utc(2014, 4, 5, 4, 7, precise), summer)  #74 (line in Coconut source)
    # (and have this one twice)
    twice = _local(2013, 10, 27, 2, 15, 15)  #77 (line in Coconut source)
    first, second = _utc(2013, 10, 27, 0, 15, 15), _utc(2013, 10, 27, 1, 15, 15)  #78 (line in Coconut source)
    assert full(twice) == LTUAmbiguous(first, second, summer, winter)  #79 (line in Coconut source)
    assert localTimeToUTCTZ(tz, twice) == second  #80 (line in Coconut source)
    assert utcToLocalTimeTZ(tz, first) == utcToLocalTimeTZ(tz, second) == twice  #81 (line in Coconut source)
    assert localTimeToUTCTZ(tz, _local(2014, 3, 30, 2, 15, 15)) == _utc(  #82 (line in Coconut source)
        2014, 3, 30, 1, 15, 15)  #83 (line in Coconut source)
    assert (  #85 (line in Coconut source)
        timeZoneForUTCTime(tz, first) == summer  #86 (line in Coconut source)
        and timeZoneForUTCTime(tz, second) == winter)  #87 (line in Coconut source)



@needs_database  #91 (line in Coconut source)
@_coconut_lazy_annotated  #92 (line in Coconut source)
def test_abbreviations() -> None:  #92 (line in Coconut source)
    paris = _load("Europe/Paris")  #93 (line in Coconut source)
    assert [diffForAbbr(paris, name) for name in ("CET", "CEST", "WET", "LMT", "XYZ")] == [  #94 (line in Coconut source)
        Just(3600), Just(7200), Just(0), Just(561), nothing]  #95 (line in Coconut source)
    assert timeZoneForPOSIX(_load("Europe/Moscow"), 1448226000) == TimeZone(  #97 (line in Coconut source)
        180, False, "MSK")  #98 (line in Coconut source)



@_coconut_tco  #102 (line in Coconut source)
def _seconds(t: _coconut.typing.Optional[timedelta]) -> float:  #102 (line in Coconut source)
    if t is None:  #102 (line in Coconut source)
        return -1  #102 (line in Coconut source)
    return _coconut_tail_call_of(t.total_seconds)()  #102 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_seconds)  #102 (line in Coconut source)


@needs_database  #105 (line in Coconut source)
@pytest.mark.parametrize(  #106 (line in Coconut source)
    "name", names[::12] + ["America/New_York", "Europe/Dublin", "Australia/Lord_Howe"])  #107 (line in Coconut source)
@_coconut_lazy_annotated  #109 (line in Coconut source)
def test_as_python(name: str) -> None:  #109 (line in Coconut source)
    """The offsets are the same as Python's, until 2037."""  #110 (line in Coconut source)
    tz, info = _load(name), zoneinfo.ZoneInfo(name)  #111 (line in Coconut source)

    @_coconut_tco  #113 (line in Coconut source)
    def python_offset(seconds: int) -> float:  #113 (line in Coconut source)
        return _coconut_tail_call_of(_seconds)(  #114 (line in Coconut source)
            (datetime(1970, 1, 1, tzinfo=timezone.utc) + timedelta(seconds=seconds))  #115 (line in Coconut source)
            .astimezone(info)  #116 (line in Coconut source)
            .utcoffset())  #117 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(python_offset, None, lambda: {"int": lambda: int, "float": lambda: float})  #113 (line in Coconut source)


    edges = [t + d for t in tz.trans[1:] for d in (-1, 0)]  #120 (line in Coconut source)
    times = [*edges, *range(-2 * 10**9, 2145916800, 9876543)]  #121 (line in Coconut source)
    assert [diffForPOSIX(tz, t) for t in times] == list(map(python_offset, times))  #122 (line in Coconut source)



def _file(  #125 (line in Coconut source)
    times: T.List[(_coconut.typing.Tuple[int, int])],  #126 (line in Coconut source)
    offsets: T.List[(_coconut.typing.Tuple[int, bool, int])],  #127 (line in Coconut source)
    abbreviations: bytes,  #128 (line in Coconut source)
    rule: str  #129 (line in Coconut source)
    ) -> bytes:  #130 (line in Coconut source)
    """A file of the second version, whose first block is empty."""  #131 (line in Coconut source)
    return (  #132 (line in Coconut source)
        b"TZif2" + bytes(15) + pack(">6l", 0, 0, 0, 0, 1, 1) + pack(">l?Bx", 0, False, 0)  #133 (line in Coconut source)
        + b"TZif2" + bytes(15) + pack(  #134 (line in Coconut source)
            ">6l", 0, 0, 0, len(times), len(offsets), len(abbreviations))  #135 (line in Coconut source)
        + b"".join((pack(">q", time) for time, _ in times)) + bytes((i for _, i in times))  #137 (line in Coconut source)
        + b"".join((pack(">l?B", *offset) for offset in offsets)) + abbreviations  #138 (line in Coconut source)
        + f"\n{rule}\n".encode())  #139 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_file)  #125 (line in Coconut source)


def test_rules() -> None:  #143 (line in Coconut source)
    """Times after those in a file are by the rule at its end."""  #144 (line in Coconut source)
    tz = parseOlson(_file(  #145 (line in Coconut source)
        [(0, 1), (1004853600, 0)],  #146 (line in Coconut source)
        [(-18000, False, 0), (-14400, True, 4)],  #147 (line in Coconut source)
        b"EST\0EDT\0",  #148 (line in Coconut source)
        "EST5EDT,M3.2.0,M11.1.0"))  #149 (line in Coconut source)
    assert tz.infos[:3] == ((False, "EST"), (True, "EDT"), (False, "EST"))  #151 (line in Coconut source)
    # (from 2002, twice a year)
    assert len(tz.trans) == 3 + 2 * 36  #153 (line in Coconut source)
    est, edt = TimeZone(-300, False, "EST"), TimeZone(-240, True, "EDT")  #154 (line in Coconut source)
    change = _utc(2030, 3, 10, 7, 0, 0)  #155 (line in Coconut source)
    assert timeZoneForUTCTime(tz, change) == edt  #156 (line in Coconut source)
    assert timeZoneForUTCTime(tz, _utc(2030, 3, 10, 6, 59, 59)) == est  #157 (line in Coconut source)
    assert localTimeToUTCFull(tz, _local(2030, 11, 3, 1, 30, 0)) == LTUAmbiguous(  #158 (line in Coconut source)
        _utc(2030, 11, 3, 5, 30, 0), _utc(2030, 11, 3, 6, 30, 0), edt, est)  #159 (line in Coconut source)

    def changes(rule: str) -> T.List[int]:  #162 (line in Coconut source)
        return [  #163 (line in Coconut source)
            t  #164 (line in Coconut source)
            for t in parseOlson(_file([(0, 0),], [(0, False, 0),], b"UTC\0", rule)).trans  #165 (line in Coconut source)
            if t > 2 * 10**9]  #166 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(changes, None, lambda: {"str": lambda: str, "T": lambda: T, "int": lambda: int})  #162 (line in Coconut source)


    assert changes("UTC0") == []  #169 (line in Coconut source)
    # (March 1st and October 1st, first as the days of a year without February 29th)
    julian, zero_based = (  #171 (line in Coconut source)
        changes("AAA0BBB,J60/0,J274/1"), changes("<-00>0<+01>-1:00,59/0,273/1"))  #172 (line in Coconut source)
    first_of_march = [  #174 (line in Coconut source)
        int((datetime(y, 3, 1) - datetime(1970, 1, 1)).total_seconds())  #175 (line in Coconut source)
        for y in (2034, 2036)]  #176 (line in Coconut source)
    assert first_of_march[0] in julian and first_of_march[1] in julian  #178 (line in Coconut source)
    assert first_of_march[0] in zero_based and first_of_march[1] - 86400 in zero_based  #179 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_rules)  #143 (line in Coconut source)


def test_bad_files() -> None:  #182 (line in Coconut source)
    assert (isinstance)(raised(lambda: parseOlson(b"nothing")), ErrorCall)  #183 (line in Coconut source)
    assert (isinstance)(raised(lambda: parseOlson(b"TZif9" + bytes(40))), ErrorCall)  #184 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_bad_files)  #182 (line in Coconut source)


@needs_database  #187 (line in Coconut source)
@_coconut_lazy_annotated  #188 (line in Coconut source)
def test_loading(tmp_path: T.Any, monkeypatch: T.Any) -> None:  #188 (line in Coconut source)
    assert _load("UTC") == utcTZ and tzByName("Etc/UTC") == Just(utcTZ)  #189 (line in Coconut source)
    assert tzByName("No/Where") == nothing == tzByName("../zoneinfo/UTC")  #190 (line in Coconut source)
    assert (isinstance)(raised(lambda: _load("No/Where")), FileNotFoundError)  #191 (line in Coconut source)
    file = _file([(0, 0),], [(1800, False, 0),], b"HALF\0", "HALF-0:30")  #192 (line in Coconut source)
    os.makedirs(tmp_path / "My")  #193 (line in Coconut source)
    (tmp_path / "My" / "Zone").write_bytes(file)  #194 (line in Coconut source)
    half = parseOlson(file)  #195 (line in Coconut source)
    monkeypatch.setenv("TZDIR", str(tmp_path))  #196 (line in Coconut source)
    assert (  #197 (line in Coconut source)
        unIO(loadTZFromFile(str(tmp_path / "My" / "Zone")))  #198 (line in Coconut source)
        == half  #199 (line in Coconut source)
        == unIO(loadSystemTZ("My/Zone")))  #200 (line in Coconut source)
    monkeypatch.setenv("TZ", "My/Zone")  #202 (line in Coconut source)
    assert unIO(loadLocalTZ) == half  #203 (line in Coconut source)
    assert timeZoneForPOSIX(half, 5)._replace(timeZoneName="") == minutesToTimeZone(30)  #204 (line in Coconut source)



def test_positions() -> None:  #207 (line in Coconut source)
    tz = TZ(  #208 (line in Coconut source)
        (-(1 << 63), 1000, 2000), (0, 100, 0), ((False, "A"), (True, "B"), (False, "A")))  #209 (line in Coconut source)
    found = [localToPOSIX(tz, t) for t in (500, 1050, 1100, 2050, 90000)]  #211 (line in Coconut source)
    assert found[:3] == [FLUnique(0, 500), FLGap(0, 1050), FLUnique(1, 1000)]  #212 (line in Coconut source)
    assert found[4] == FLUnique(2, 90000)  #213 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_positions)  #207 (line in Coconut source)
