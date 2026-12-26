#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xf88ddedb

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../../prelude-source/Data/Time/Calendar/OrdinalDate.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Time.Calendar.OrdinalDate: dates as a year and a day of the year, or
as a year, a week that starts on Monday or Sunday, and a day.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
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



from prelude.base.types import Maybe  #6 (line in Coconut source)
from prelude.base.types import Just  #6 (line in Coconut source)
from prelude.base.types import nothing  #6 (line in Coconut source)
from prelude.Data.Time.Calendar import Year  # NOQA (re-exported)  #7 (line in Coconut source)
from prelude.Data.Time.Calendar import DayOfYear  # NOQA (re-exported)  #7 (line in Coconut source)
from prelude.Data.Time.Calendar import WeekOfYear  # NOQA (re-exported)  #7 (line in Coconut source)
from prelude.Data.Time.Calendar import Day  # NOQA (re-exported)  #7 (line in Coconut source)
from prelude.Data.Time.Calendar import addDays  # NOQA (re-exported)  #7 (line in Coconut source)
from prelude.Data.Time.Calendar import toOrdinalDate  # NOQA (re-exported)  #7 (line in Coconut source)
from prelude.Data.Time.Calendar import fromOrdinalDate  # NOQA (re-exported)  #7 (line in Coconut source)
from prelude.Data.Time.Calendar import fromOrdinalDateValid  # NOQA (re-exported)  #7 (line in Coconut source)
from prelude.Data.Time.Calendar import isLeapYear  # NOQA (re-exported)  #7 (line in Coconut source)
from prelude.Data.Time.Calendar import sundayStartWeek  # NOQA (re-exported)  #7 (line in Coconut source)
from prelude.Data.Time.Calendar import mondayStartWeek  # NOQA (re-exported)  #7 (line in Coconut source)
from prelude.Data.Time.Calendar import _show_year  # NOQA (re-exported)  #7 (line in Coconut source)
from prelude.Data.Time.Calendar import _year_length  # NOQA (re-exported)  #7 (line in Coconut source)


YearDay = fromOrdinalDate  #24 (line in Coconut source)


def showOrdinalDate(day: Day) -> str:  #27 (line in Coconut source)
    """
    showOrdinalDate :: Day -> String
    -- such as 2024-005
    """  #31 (line in Coconut source)
    _coconut_where_year_0, _coconut_where_n_0 = toOrdinalDate(day)  #33 (line in Coconut source)


    return f"{_show_year(_coconut_where_year_0)}-{_coconut_where_n_0:03d}"  #32 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(showOrdinalDate)  #27 (line in Coconut source)


def _from_week(first: int, year: int, week: int, n: int) -> (_coconut.typing.Tuple[Day, int]):  #36 (line in Coconut source)
    """January 1st, and the number of days from it to day n (from 0) of a week that starts on a day first (mod 7)."""  #37 (line in Coconut source)
    _coconut_where_start_0 = fromOrdinalDate(year, 1)  #39 (line in Coconut source)


    return (_coconut_where_start_0, (first - _coconut_where_start_0.toModifiedJulianDay) % 7 + 7 * (week - 1) + n)  #38 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_from_week)  #36 (line in Coconut source)


@_coconut_tco  #42 (line in Coconut source)
def fromMondayStartWeek(year: int, week: int, day_of_week: int) -> Day:  #42 (line in Coconut source)
    """
    fromMondayStartWeek :: Year -> WeekOfYear -> Int -> Day
    -- the inverse of mondayStartWeek
    """  #46 (line in Coconut source)
    _coconut_where_start_1, _coconut_where_n_1 = _from_week(5, year, week, day_of_week - 1)  #48 (line in Coconut source)


    return _coconut_tail_call_of(addDays)(_coconut_where_n_1, _coconut_where_start_1)  #47 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromMondayStartWeek)  #42 (line in Coconut source)


@_coconut_tco  #51 (line in Coconut source)
def fromSundayStartWeek(year: int, week: int, day_of_week: int) -> Day:  #51 (line in Coconut source)
    """
    fromSundayStartWeek :: Year -> WeekOfYear -> Int -> Day
    -- the inverse of sundayStartWeek
    """  #55 (line in Coconut source)
    _coconut_where_start_2, _coconut_where_n_2 = _from_week(4, year, week, day_of_week)  #57 (line in Coconut source)


    return _coconut_tail_call_of(addDays)(_coconut_where_n_2, _coconut_where_start_2)  #56 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromSundayStartWeek)  #51 (line in Coconut source)


@_coconut_tco  #60 (line in Coconut source)
def fromMondayStartWeekValid(year: int, week: int, day_of_week: int) -> Maybe[Day]:  #60 (line in Coconut source)
    """
    fromMondayStartWeekValid :: Year -> WeekOfYear -> Int -> Maybe Day
    """  #63 (line in Coconut source)
    _coconut_where_start_3, _coconut_where_n_3 = _from_week(5, year, week, day_of_week - 1)  #69 (line in Coconut source)


    if 1 <= day_of_week <= 7 and 0 <= _coconut_where_n_3 < _year_length(year):  #66 (line in Coconut source)
        return _coconut_tail_call_of(Just)(addDays(_coconut_where_n_3, _coconut_where_start_3))  #65 (line in Coconut source)
    return nothing  #67 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromMondayStartWeekValid)  #60 (line in Coconut source)


@_coconut_tco  #72 (line in Coconut source)
def fromSundayStartWeekValid(year: int, week: int, day_of_week: int) -> Maybe[Day]:  #72 (line in Coconut source)
    """
    fromSundayStartWeekValid :: Year -> WeekOfYear -> Int -> Maybe Day
    """  #75 (line in Coconut source)
    _coconut_where_start_4, _coconut_where_n_4 = _from_week(4, year, week, day_of_week)  #81 (line in Coconut source)


    if 0 <= day_of_week <= 6 and 0 <= _coconut_where_n_4 < _year_length(year):  #78 (line in Coconut source)
        return _coconut_tail_call_of(Just)(addDays(_coconut_where_n_4, _coconut_where_start_4))  #77 (line in Coconut source)
    return nothing  #79 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromSundayStartWeekValid)  #72 (line in Coconut source)


__all__ = [  #84 (line in Coconut source)
    "Year",  #85 (line in Coconut source)
    "DayOfYear",  #86 (line in Coconut source)
    "WeekOfYear",  #87 (line in Coconut source)
    "YearDay",  #88 (line in Coconut source)
    "toOrdinalDate",  #89 (line in Coconut source)
    "fromOrdinalDate",  #90 (line in Coconut source)
    "fromOrdinalDateValid",  #91 (line in Coconut source)
    "showOrdinalDate",  #92 (line in Coconut source)
    "isLeapYear",  #93 (line in Coconut source)
    "sundayStartWeek",  #94 (line in Coconut source)
    "mondayStartWeek",  #95 (line in Coconut source)
    "fromMondayStartWeek",  #96 (line in Coconut source)
    "fromMondayStartWeekValid",  #97 (line in Coconut source)
    "fromSundayStartWeek",  #98 (line in Coconut source)
    "fromSundayStartWeekValid"]  #99 (line in Coconut source)
