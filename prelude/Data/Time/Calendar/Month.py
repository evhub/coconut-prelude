#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xc5cd0676

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../../prelude-source/Data/Time/Calendar/Month.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Time.Calendar.Month: months of a particular year, such as 2024-01.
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



from prelude.base.types import Maybe  #5 (line in Coconut source)
from prelude.base.types import Just  #5 (line in Coconut source)
from prelude.base.types import nothing  #5 (line in Coconut source)
from prelude.Data.Time.Calendar import Day  #6 (line in Coconut source)
from prelude.Data.Time.Calendar import fromGregorian  #6 (line in Coconut source)
from prelude.Data.Time.Calendar import toGregorian  #6 (line in Coconut source)
from prelude.Data.Time.Calendar import periodToDayClip  #6 (line in Coconut source)
from prelude.Data.Time.Calendar import periodToDayValid  #6 (line in Coconut source)
from prelude.Data.Time.Calendar import _show_year  #6 (line in Coconut source)


class Month(_coconut.NamedTuple("Month", [("months", 'int')])):  #16 (line in Coconut source)
    """
    newtype Month = MkMonth Integer
    -- a number of months since the first one of year 0 (see YearMonth); an
    --  Enum and a DayPeriod, shown as 2024-01
    """  #21 (line in Coconut source)

    __slots__ = ()  #16 (line in Coconut source)
    _coconut_is_data = True  #16 (line in Coconut source)
    __match_args__ = ('months',)  #16 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #16 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #16 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #16 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #16 (line in Coconut source)
    def __eq__(self, other):  #16 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #16 (line in Coconut source)
    def __hash__(self):  #16 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #16 (line in Coconut source)
    if not TYPE_CHECKING:  #16 (line in Coconut source)
        months: int  #16 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #16 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #16 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #16 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #16 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #16 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (months,) = _coconut.data_field_getters(1)  #16 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #16 (line in Coconut source)

    def __show__(self) -> str:  #23 (line in Coconut source)
        _coconut_where_year_0, _coconut_where_month_0 = toYearMonth(self)  #24 (line in Coconut source)

        return f"{_show_year(_coconut_where_year_0)}-{_coconut_where_month_0:02d}"  #23 (line in Coconut source)


    def __fromEnum__(self) -> int:  #26 (line in Coconut source)
        return self.months  #26 (line in Coconut source)


    @staticmethod  #28 (line in Coconut source)
    def __toEnum__(n: int) -> Month:  #29 (line in Coconut source)
        return Month(n)  #29 (line in Coconut source)


    @_coconut_tco  #31 (line in Coconut source)
    def __periodFirstDay__(self) -> Day:  #31 (line in Coconut source)
        return _coconut_tail_call_of(fromGregorian)(*toYearMonth(self), 1)  #31 (line in Coconut source)


    @_coconut_tco  #33 (line in Coconut source)
    def __periodLastDay__(self) -> Day:  #33 (line in Coconut source)
        return _coconut_tail_call_of(fromGregorian)(*toYearMonth(self), 31)  #33 (line in Coconut source)


    @staticmethod  #35 (line in Coconut source)
    @_coconut_tco  #36 (line in Coconut source)
    def __dayPeriod__(day: Day) -> Month:  #36 (line in Coconut source)
        return _coconut_tail_call_of(fromYearMonth)(*toGregorian(day)[:2])  #36 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('months',))  #36 (line in Coconut source)

MkMonth = Month  #39 (line in Coconut source)


def fromYearMonth(year: int, month: int) -> Month:  #42 (line in Coconut source)
    """
    pattern YearMonth :: Year -> MonthOfYear -> Month
    -- month is clipped to 1 to 12
    """  #46 (line in Coconut source)
    return Month(year * 12 + max(1, min(12, month)) - 1)  #47 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromYearMonth)  #42 (line in Coconut source)


YearMonth = fromYearMonth  #50 (line in Coconut source)


def toYearMonth(m: Month) -> (_coconut.typing.Tuple[int, int]):  #53 (line in Coconut source)
    """
    pattern YearMonth :: Year -> MonthOfYear -> Month
    -- the year and month that YearMonth would match
    """  #57 (line in Coconut source)
    _coconut_where_year_1, _coconut_where_month_1 = divmod(m.months, 12)  #59 (line in Coconut source)


    return (_coconut_where_year_1, _coconut_where_month_1 + 1)  #58 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(toYearMonth)  #53 (line in Coconut source)


@_coconut_tco  #62 (line in Coconut source)
def fromYearMonthValid(year: int, month: int) -> Maybe[Month]:  #62 (line in Coconut source)
    """
    fromYearMonthValid :: Year -> MonthOfYear -> Maybe Month
    """  #65 (line in Coconut source)
    if 1 <= month <= 12:  #66 (line in Coconut source)
        return _coconut_tail_call_of(Just)(fromYearMonth(year, month))  #66 (line in Coconut source)
    return nothing  #66 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromYearMonthValid)  #62 (line in Coconut source)


def addMonths(n: int, m: Month) -> Month:  #69 (line in Coconut source)
    """
    addMonths :: Integer -> Month -> Month
    """  #72 (line in Coconut source)
    return Month(m.months + n)  #73 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(addMonths)  #69 (line in Coconut source)


def diffMonths(a: Month, b: Month) -> int:  #76 (line in Coconut source)
    """
    diffMonths :: Month -> Month -> Integer
    """  #79 (line in Coconut source)
    return a.months - b.months  #80 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(diffMonths)  #76 (line in Coconut source)


@_coconut_tco  #83 (line in Coconut source)
def fromMonthDay(m: Month, day: int) -> Day:  #83 (line in Coconut source)
    """
    fromMonthDay :: Month -> DayOfMonth -> Day
    -- day is clipped to the month's length
    """  #87 (line in Coconut source)
    return _coconut_tail_call_of(periodToDayClip)(m, day)  #88 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromMonthDay)  #83 (line in Coconut source)


MonthDay = fromMonthDay  #91 (line in Coconut source)


@_coconut_tco  #94 (line in Coconut source)
def fromMonthDayValid(m: Month, day: int) -> Maybe[Day]:  #94 (line in Coconut source)
    """
    fromMonthDayValid :: Month -> DayOfMonth -> Maybe Day
    """  #97 (line in Coconut source)
    return _coconut_tail_call_of(periodToDayValid)(m, day)  #98 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromMonthDayValid)  #94 (line in Coconut source)


def toMonthDay(day: Day) -> (_coconut.typing.Tuple[Month, int]):  #101 (line in Coconut source)
    """
    toMonthDay :: Day -> (Month, DayOfMonth)
    """  #104 (line in Coconut source)
    _coconut_where_y_0, _coconut_where_m_0, _coconut_where_d_0 = toGregorian(day)  #106 (line in Coconut source)


    return (fromYearMonth(_coconut_where_y_0, _coconut_where_m_0), _coconut_where_d_0)  #105 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(toMonthDay)  #101 (line in Coconut source)


__all__ = [  #109 (line in Coconut source)
    "Month",  #110 (line in Coconut source)
    "MkMonth",  #111 (line in Coconut source)
    "YearMonth",  #112 (line in Coconut source)
    "fromYearMonth",  #113 (line in Coconut source)
    "toYearMonth",  #114 (line in Coconut source)
    "fromYearMonthValid",  #115 (line in Coconut source)
    "addMonths",  #116 (line in Coconut source)
    "diffMonths",  #117 (line in Coconut source)
    "MonthDay",  #118 (line in Coconut source)
    "fromMonthDay",  #119 (line in Coconut source)
    "fromMonthDayValid",  #120 (line in Coconut source)
    "toMonthDay"]  #121 (line in Coconut source)
