#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x5a0e9a43

# Compiled with Coconut version 3.4.0-post_dev138
# This file was compiled from ../../../../prelude-source/Data/Time/Zones/Read.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Time.Zones.Read (the tz package): reading time zones from the files of the
IANA database, which most systems have.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev138', '39', True)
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



import os as _os  #6 (line in Coconut source)
import re as _re  #7 (line in Coconut source)
if TYPE_CHECKING:  #8 (line in Coconut source)
    import typing as T  #8 (line in Coconut source)
else:  #8 (line in Coconut source)
    try:  #8 (line in Coconut source)
        T = _coconut.typing  #8 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #8 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #8 (line in Coconut source)
import zoneinfo as _zoneinfo  #9 (line in Coconut source)
from datetime import date as _date  #10 (line in Coconut source)
from importlib import resources as _resources  #11 (line in Coconut source)
from struct import calcsize as _calcsize  #12 (line in Coconut source)
from struct import unpack_from as _unpack_from  #12 (line in Coconut source)

from prelude.base.io import IO  #14 (line in Coconut source)
from prelude.base.types import ErrorCall  #15 (line in Coconut source)
from prelude.Data.Time.Zones.Types import _start  # NOQA (private)  #16 (line in Coconut source)
from prelude.Data.Time.Zones.Types import TZ  # NOQA (private)  #16 (line in Coconut source)

#: an offset in seconds, whether it's a summer time, and its abbreviation
if TYPE_CHECKING:  #19 (line in Coconut source)
    _Offset = _coconut.TypeAliasType("_Offset", '(_coconut.typing.Tuple[int, bool, str])')  # type: _coconut.typing.TypeAlias  #19 (line in Coconut source)
else:  #19 (line in Coconut source)
    _Offset = _coconut_type_alias('_Offset', '(_coconut.typing.Tuple[int, bool, str])', _coconut.globals())  #19 (line in Coconut source)



def _headers(b: bytes, start: int) -> (_coconut.typing.Tuple[bytes, T.Tuple[int, ...]]):  #22 (line in Coconut source)
    """The version, and how many there are of each thing in a block that starts here."""  #23 (line in Coconut source)
    if len(b) < start + 44 or b[start:start + 4] != b"TZif":  #24 (line in Coconut source)
        raise ErrorCall("olsonHeader: bad magic")  #25 (line in Coconut source)
    version, *counts = _unpack_from(">4xc15x6l", b, start)  #26 (line in Coconut source)
    return version, tuple(counts)  #27 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_headers)  #22 (line in Coconut source)


def _block(  #30 (line in Coconut source)
    b: bytes,  #31 (line in Coconut source)
    start: int,  #32 (line in Coconut source)
    time_size: int,  #33 (line in Coconut source)
    counts: T.Tuple[int, ...]) -> (  #34 (line in Coconut source)
    _coconut.typing.Tuple[T.List[(_coconut.typing.Tuple[int, _Offset])], T.List[_Offset], int]):  #35 (line in Coconut source)
    """What's in a block: the offsets from each time, all of the offsets, and where it ends."""  #36 (line in Coconut source)
    _coconut_where_is_utc_0, _coconut_where_is_std_0, _coconut_where_leaps_0, _coconut_where_time_count_0, _coconut_where_type_count_0, _coconut_where_char_count_0 = counts  #38 (line in Coconut source)
    _coconut_where_layout_0 = f">{_coconut_where_time_count_0}{('q' if time_size == 8 else 'l')}{_coconut_where_time_count_0}B"  #39 (line in Coconut source)
    _coconut_where_found_0 = _unpack_from(_coconut_where_layout_0, b, start + 44)  #40 (line in Coconut source)
    _coconut_where_times_0, _coconut_where_indices_0 = _coconut_where_found_0[:_coconut_where_time_count_0], _coconut_where_found_0[_coconut_where_time_count_0:]  #41 (line in Coconut source)
    _coconut_where_types_at_0 = start + 44 + _calcsize(_coconut_where_layout_0)  #42 (line in Coconut source)
    _coconut_where_names_at_0 = _coconut_where_types_at_0 + 6 * _coconut_where_type_count_0  #43 (line in Coconut source)
    _coconut_where_end_0 = _coconut_where_names_at_0 + _coconut_where_char_count_0 + _coconut_where_leaps_0 * (time_size + 4) + _coconut_where_is_std_0 + _coconut_where_is_utc_0  #44 (line in Coconut source)

    def _coconut_where_offset_at_0(i: int) -> _Offset:  #46 (line in Coconut source)
        _coconut_where_seconds_0, _coconut_where_is_dst_0, _coconut_where_name_at_0 = _unpack_from(">l?B", b, _coconut_where_types_at_0 + 6 * i)  #48 (line in Coconut source)
        _coconut_where_name_0 = (  #49 (line in Coconut source)
            b[_coconut_where_names_at_0 + _coconut_where_name_at_0:].split(b"\0", 1)[0].decode("ascii", "replace"))  #50 (line in Coconut source)

        return (_coconut_where_seconds_0, _coconut_where_is_dst_0, _coconut_where_name_0)  #47 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_offset_at_0, None, lambda: {"int": lambda: int, "_Offset": lambda: _Offset})  #46 (line in Coconut source)


    _coconut_where_offsets_0 = list(map(_coconut_where_offset_at_0, range(_coconut_where_type_count_0)))  #53 (line in Coconut source)


    # The rule for the times after those in the file, such as CET-1CEST,M3.5.0,M10.5.0/3:

    return (list(zip(_coconut_where_times_0, map(_coconut_where_offsets_0.__getitem__, _coconut_where_indices_0))), _coconut_where_offsets_0, _coconut_where_end_0)  #37 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_block)  #30 (line in Coconut source)


_NAME = r"([A-Za-z]{3,}|<[^>]+>)"  #58 (line in Coconut source)
_TIME = r"[+-]?\d+(?::\d+){0,2}"  #59 (line in Coconut source)
_rule = _re.compile(  #60 (line in Coconut source)
    fr"{_NAME}({_TIME}){_NAME}({_TIME})?,([^,/]+)(?:/({_TIME}))?,([^,/]+)(?:/({_TIME}))?")  #61 (line in Coconut source)


def _seconds(time: str) -> int:  #65 (line in Coconut source)
    _coconut_where_total_0 = sum(  #67 (line in Coconut source)
        (int(part) * 60**(2 - i)  #68 (line in Coconut source)
        for i, part in enumerate(time.lstrip("+-").split(":"))))  #69 (line in Coconut source)


    return -_coconut_where_total_0 if time.startswith("-") else _coconut_where_total_0  #66 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_seconds)  #65 (line in Coconut source)


def _day_of(day: str, year: int) -> int:  #73 (line in Coconut source)
    """The number of days from 1970 to what a rule says for a year: J60, 59, or M3.5.0 for a last Sunday."""  #74 (line in Coconut source)
    new_year = _date(year, 1, 1).toordinal() - _date(1970, 1, 1).toordinal()  #75 (line in Coconut source)
    if day.startswith("J"):  #76 (line in Coconut source)
        number = int(day[1:])  #77 (line in Coconut source)
        is_leap = _date(year, 12, 31).timetuple().tm_yday == 366  #78 (line in Coconut source)
        return new_year + number - (0 if is_leap and number >= 60 else 1)  #79 (line in Coconut source)
    if not day.startswith("M"):  #80 (line in Coconut source)
        return new_year + int(day)  #81 (line in Coconut source)
    month, week, weekday = map(int, day[1:].split("."))  #82 (line in Coconut source)
    first = _date(year, month, 1)  #83 (line in Coconut source)
    after = _date(year + month // 12, month % 12 + 1, 1)  #84 (line in Coconut source)
    days = range((weekday - first.isoweekday()) % 7, (after - first).days, 7)  #85 (line in Coconut source)
    return (  #86 (line in Coconut source)
        first.toordinal()  #87 (line in Coconut source)
        - _date(1970, 1, 1).toordinal()  #88 (line in Coconut source)
        + days[min(week, len(days)) - 1])  #89 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_day_of)  #73 (line in Coconut source)


def _ruled(rule: str, last: int) -> T.List[(_coconut.typing.Tuple[int, _Offset])]:  #93 (line in Coconut source)
    """The offsets after a time until 2037, which is as far as files that don't need the rule go."""  #94 (line in Coconut source)
    found = _rule.fullmatch(rule)  #95 (line in Coconut source)
    if not found:  #96 (line in Coconut source)
        return []  #97 (line in Coconut source)
    std_name, std_time, dst_name, dst_time, start, start_time, end, end_time = (  #98 (line in Coconut source)
        found.groups())  #99 (line in Coconut source)
    std = (-_seconds(std_time), False, std_name.strip("<>"))  #101 (line in Coconut source)
    dst = (  #102 (line in Coconut source)
        -_seconds(dst_time) if dst_time else std[0] + 3600,  #103 (line in Coconut source)
        True,  #104 (line in Coconut source)
        dst_name.strip("<>"))  #105 (line in Coconut source)
    changes = [  #107 (line in Coconut source)
        (_day_of(day, year) * 86400 + _seconds(time or "2") - before[0], after)  #108 (line in Coconut source)
        for year in range(1970, 2038)  #109 (line in Coconut source)
        for day, time, before, after in (  #110 (line in Coconut source)
            (start, start_time, std, dst),  #111 (line in Coconut source)
            (end, end_time, dst, std))]  #112 (line in Coconut source)
    return sorted(((time, offset) for time, offset in changes if time > last))  #115 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_ruled)  #93 (line in Coconut source)


@_coconut_tco  #118 (line in Coconut source)
def parseOlson(b: bytes) -> TZ:  #118 (line in Coconut source)
    """
    parseOlson :: ByteString -> TZ
    -- a time zone from a file of the database
    """  #122 (line in Coconut source)
    version, counts = _headers(b, 0)  #123 (line in Coconut source)
    if version not in b"\x00234":  #124 (line in Coconut source)
        raise ErrorCall(  #125 (line in Coconut source)
            f"olsonGet: invalid version character: {version.decode('latin-1')!r}")  #126 (line in Coconut source)
    small = _block(b, 0, 4, counts)  #128 (line in Coconut source)
    changes, offsets, end = (  #129 (line in Coconut source)
        small if version == b"\0" else _block(b, small[2], 8, _headers(b, small[2])[1]))  #130 (line in Coconut source)
    rule = b"" if version == b"\0" else b[end:].strip(b"\n")  #132 (line in Coconut source)
    later = _ruled(rule.decode("ascii", "replace"), changes[-1][0]) if changes else []  #133 (line in Coconut source)
    # (some files begin with an offset for the beginning of time)
    has_start = changes and changes[0][0] <= -(1 << 59)  #135 (line in Coconut source)
    first = (  #136 (line in Coconut source)
        changes[0][1] if has_start else ([o for o in offsets if not o[1]] + offsets)[0])  #137 (line in Coconut source)
    everything = [(_start, first), *changes[1 if has_start else 0:], *later]  #139 (line in Coconut source)
    return _coconut_tail_call_of(TZ)(  #140 (line in Coconut source)
        tuple((time for time, _ in everything)),  #141 (line in Coconut source)
        tuple((seconds for _, (seconds, _, _) in everything)),  #142 (line in Coconut source)
        tuple(((is_dst, name) for _, (_, is_dst, name) in everything)))  #143 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseOlson)  #118 (line in Coconut source)


def _read(path: str) -> bytes:  #147 (line in Coconut source)
    with open(path, "rb") as file:  #148 (line in Coconut source)
        return file.read()  #149 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_read)  #147 (line in Coconut source)


@_coconut_tco  #152 (line in Coconut source)
def _load(path: str) -> TZ:  #152 (line in Coconut source)
    return _coconut_tail_call_of(parseOlson)(_read(path))  #152 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_load)  #152 (line in Coconut source)


@_coconut_tco  #155 (line in Coconut source)
def loadTZFromFile(path: str) -> IO[TZ]:  #155 (line in Coconut source)
    """
    loadTZFromFile :: FilePath -> IO TZ
    """  #158 (line in Coconut source)
    return _coconut_tail_call_of(IO)(_coconut_partial(_load, path))  #159 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(loadTZFromFile)  #155 (line in Coconut source)


def _system_path(name: str) -> str:  #162 (line in Coconut source)
    return ((("/usr/share/zoneinfo" if (__coconut_none_coalesce_0__ := _os.environ.get("TZDIR")) is None else __coconut_none_coalesce_0__)) + "/" + name)  #163 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_system_path)  #162 (line in Coconut source)


@_coconut_tco  #167 (line in Coconut source)
def pathForSystemTZ(name: str) -> IO[str]:  #167 (line in Coconut source)
    """
    pathForSystemTZ :: String -> IO FilePath
    -- where the system has a time zone: in the folder that TZDIR says, or /usr/share/zoneinfo
    """  #171 (line in Coconut source)
    return _coconut_tail_call_of(IO)(_coconut_partial(_system_path, name))  #172 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pathForSystemTZ)  #167 (line in Coconut source)


@_coconut_tco  #175 (line in Coconut source)
def loadSystemTZ(name: str) -> IO[TZ]:  #175 (line in Coconut source)
    """
    loadSystemTZ :: String -> IO TZ
    -- loadSystemTZ("Europe/Paris")
    """  #179 (line in Coconut source)
    return _coconut_tail_call_of(IO)(_coconut_base_compose(_coconut_partial(_system_path, name), (_load, 0, False)))  #180 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(loadSystemTZ)  #175 (line in Coconut source)


@_coconut_tco  #183 (line in Coconut source)
def _local() -> TZ:  #183 (line in Coconut source)
    _coconut_where_name_1 = _os.environ.get("TZ")  #185 (line in Coconut source)


    #: loadLocalTZ :: IO TZ
    #: -- the time zone that the TZ environment variable names, or /etc/localtime's
    return _coconut_tail_call_of(_load)("/etc/localtime" if _coconut_where_name_1 is None else _system_path(_coconut_where_name_1 or "UTC"))  #184 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_local)  #183 (line in Coconut source)


loadLocalTZ: IO[TZ] = IO(_local)  #190 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #190 (line in Coconut source)


@_coconut_tco  #193 (line in Coconut source)
def _from_database(name: str) -> TZ:  #193 (line in Coconut source)
    parts = name.split("/")  #194 (line in Coconut source)
    if all((_re.fullmatch(r"[\w+-]+", part) for part in parts)):  #195 (line in Coconut source)
        paths = [_os.path.join(folder, *parts) for folder in _zoneinfo.TZPATH]  #196 (line in Coconut source)
        found = [path for path in paths if _os.path.isfile(path)]  #197 (line in Coconut source)
        if found:  #198 (line in Coconut source)
            return _coconut_tail_call_of(_load)(found[0])  #199 (line in Coconut source)
        try:  #200 (line in Coconut source)
            package = _resources.files(".".join(["tzdata.zoneinfo", *parts[:-1]]))  #201 (line in Coconut source)
            return parseOlson(package.joinpath(parts[-1]).read_bytes())  #202 (line in Coconut source)
        except (ImportError, OSError):  #203 (line in Coconut source)
            pass  #204 (line in Coconut source)
    raise FileNotFoundError(2, "No time zone found with key", name)  #205 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_from_database)  #193 (line in Coconut source)


@_coconut_tco  #208 (line in Coconut source)
def loadTZFromDB(name: str) -> IO[TZ]:  #208 (line in Coconut source)
    """
    loadTZFromDB :: String -> IO TZ
    -- from the first of the folders of zoneinfo.TZPATH that has it, or else from the tzdata
    -- package, if that's installed (Haskell's tz comes with a database of its own)
    """  #213 (line in Coconut source)
    return _coconut_tail_call_of(IO)(_coconut_partial(_from_database, name))  #214 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(loadTZFromDB)  #208 (line in Coconut source)


__all__ = [  #217 (line in Coconut source)
    "loadTZFromFile", "loadSystemTZ", "pathForSystemTZ", "loadLocalTZ", "loadTZFromDB",  #218 (line in Coconut source)
    "parseOlson"]  #219 (line in Coconut source)
