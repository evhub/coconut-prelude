#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xb846e72a

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../../prelude-source/Data/Time/Calendar/WeekDate.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Time.Calendar.WeekDate: ISO 8601 week dates, and other calendars
that count weeks.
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



from prelude.base.deriving import deriving  #6 (line in Coconut source)
from prelude.base.deriving import Read  #6 (line in Coconut source)
from prelude.base.types import Maybe  #7 (line in Coconut source)
from prelude.base.types import Just  #7 (line in Coconut source)
from prelude.base.types import nothing  #7 (line in Coconut source)
from prelude.Data.Time.Calendar import Year  # NOQA (re-exported)  #8 (line in Coconut source)
from prelude.Data.Time.Calendar import WeekOfYear  # NOQA (re-exported)  #8 (line in Coconut source)
from prelude.Data.Time.Calendar import Day  # NOQA (re-exported)  #8 (line in Coconut source)
from prelude.Data.Time.Calendar import addDays  # NOQA (re-exported)  #8 (line in Coconut source)
from prelude.Data.Time.Calendar import diffDays  # NOQA (re-exported)  #8 (line in Coconut source)
from prelude.Data.Time.Calendar import toOrdinalDate  # NOQA (re-exported)  #8 (line in Coconut source)
from prelude.Data.Time.Calendar import fromOrdinalDate  # NOQA (re-exported)  #8 (line in Coconut source)
from prelude.Data.Time.Calendar import toWeekDate  # NOQA (re-exported)  #8 (line in Coconut source)
from prelude.Data.Time.Calendar import fromWeekDate  # NOQA (re-exported)  #8 (line in Coconut source)
from prelude.Data.Time.Calendar import DayOfWeek  # NOQA (re-exported)  #8 (line in Coconut source)
from prelude.Data.Time.Calendar import dayOfWeek  # NOQA (re-exported)  #8 (line in Coconut source)
from prelude.Data.Time.Calendar import dayOfWeekDiff  # NOQA (re-exported)  #8 (line in Coconut source)
from prelude.Data.Time.Calendar import firstDayOfWeekOnAfter  # NOQA (re-exported)  #8 (line in Coconut source)
from prelude.Data.Time.Calendar import _clip  # NOQA (re-exported)  #8 (line in Coconut source)
from prelude.Data.Time.Calendar import _show_year  # NOQA (re-exported)  #8 (line in Coconut source)


YearWeekDay = fromWeekDate  #27 (line in Coconut source)


@_coconut_tco  #30 (line in Coconut source)
def fromWeekDateValid(year: int, week: int, day_of_week: int) -> Maybe[Day]:  #30 (line in Coconut source)
    """
    fromWeekDateValid :: Year -> WeekOfYear -> Int -> Maybe Day
    """  #33 (line in Coconut source)
    _coconut_where_day_0 = fromWeekDate(year, week, day_of_week)  #35 (line in Coconut source)


    if toWeekDate(_coconut_where_day_0) == (year, week, day_of_week):  #34 (line in Coconut source)
        return _coconut_tail_call_of(Just)(_coconut_where_day_0)  #34 (line in Coconut source)
    return nothing  #34 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromWeekDateValid)  #30 (line in Coconut source)


def showWeekDate(day: Day) -> str:  #38 (line in Coconut source)
    """
    showWeekDate :: Day -> String
    -- such as 2024-W01-5
    """  #42 (line in Coconut source)
    _coconut_where_year_0, _coconut_where_week_0, _coconut_where_n_0 = toWeekDate(day)  #44 (line in Coconut source)


    return f"{_show_year(_coconut_where_year_0)}-W{_coconut_where_week_0:02d}-{_coconut_where_n_0}"  #43 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(showWeekDate)  #38 (line in Coconut source)


@deriving(Read)  #47 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('FirstWeekType'))  #48 (line in Coconut source)
class _coconut_union_FirstWeekType(_coconut.union_base):  #48 (line in Coconut source)
    """
    data FirstWeekType = FirstWholeWeek | FirstMostWeek
    -- whether the first week of a year is its first whole week, or the
    --  first one with at least four of its days (as in ISO 8601)
    """  #53 (line in Coconut source)
    __slots__ = ()  #48 (line in Coconut source)
    if TYPE_CHECKING:  #48 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[FirstWholeWeek], _coconut.typing.Type[FirstMostWeek]], ...]]'  #48 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_FirstWeekType]]'  #48 (line in Coconut source)
    else:  #48 (line in Coconut source)
        _coconut_union_variants = ('FirstWholeWeek', 'FirstMostWeek')  #48 (line in Coconut source)
class FirstWholeWeek(_coconut_union_FirstWeekType, _coconut.collections.namedtuple("FirstWholeWeek", ()), _coconut.union_variant):  #54 (line in Coconut source)
    __slots__ = ()  #54 (line in Coconut source)
    _coconut_is_data = True  #54 (line in Coconut source)
    __match_args__ = ()  #54 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #54 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #54 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #54 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #54 (line in Coconut source)
    def __eq__(self, other):  #54 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #54 (line in Coconut source)
    def __hash__(self):  #54 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #54 (line in Coconut source)
    if not TYPE_CHECKING:  #54 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #54 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #54 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #54 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #54 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #54 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #54 (line in Coconut source)

class FirstMostWeek(_coconut_union_FirstWeekType, _coconut.collections.namedtuple("FirstMostWeek", ()), _coconut.union_variant):  #55 (line in Coconut source)
    __slots__ = ()  #55 (line in Coconut source)
    _coconut_is_data = True  #55 (line in Coconut source)
    __match_args__ = ()  #55 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #55 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #55 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #55 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #55 (line in Coconut source)
    def __eq__(self, other):  #55 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #55 (line in Coconut source)
    def __hash__(self):  #55 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #55 (line in Coconut source)
    if not TYPE_CHECKING:  #55 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #55 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #55 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #55 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #55 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #55 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #55 (line in Coconut source)



if TYPE_CHECKING:  #48 (line in Coconut source)
    FirstWeekType = FirstWholeWeek | FirstMostWeek  #48 (line in Coconut source)
else:  #48 (line in Coconut source)
    _coconut_union_FirstWeekType.__union_variants__ = (FirstWholeWeek, FirstMostWeek)  #48 (line in Coconut source)
    _coconut_union_FirstWeekType.__union__ = _coconut_union_FirstWeekType  #48 (line in Coconut source)
    FirstWeekType = _coconut_union_FirstWeekType  #48 (line in Coconut source)

if TYPE_CHECKING:  #58 (line in Coconut source)
    @_coconut_tco  #58 (line in Coconut source)
    def _first_day(first_week: FirstWeekType, start: DayOfWeek, year: int) -> Day:  #58 (line in Coconut source)
        """The first day of a week calendar's year."""  #58 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #58 (line in Coconut source)
            if _coconut.isinstance(first_week, FirstWholeWeek) or _coconut.isinstance(first_week, FirstMostWeek):  #58 (line in Coconut source)
                pass  #58 (line in Coconut source)
            else:  #58 (line in Coconut source)
                _coconut.match_must_be_total(first_week)  #58 (line in Coconut source)
        if _coconut.isinstance(first_week, FirstWholeWeek):  #61 (line in Coconut source)
            return firstDayOfWeekOnAfter(  #61 (line in Coconut source)
                start, fromOrdinalDate(year, 1))  #62 (line in Coconut source)
        if _coconut.isinstance(first_week, FirstMostWeek):  #64 (line in Coconut source)
            return firstDayOfWeekOnAfter(  #64 (line in Coconut source)
                start, addDays(-3, fromOrdinalDate(year, 1)))  #65 (line in Coconut source)


        raise _coconut.NotImplementedError  #58 (line in Coconut source)
else:  #58 (line in Coconut source)
    @_coconut_tco  #58 (line in Coconut source)
    @_coconut_match_params('1 first_week, start, year', {"first_week": 'FirstWeekType', "start": 'DayOfWeek', "year": 'int', "return": 'Day'})  #58 (line in Coconut source)
    def _first_day(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #58 (line in Coconut source)
        """The first day of a week calendar's year."""  #58 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #58 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #58 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #58 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #58 (line in Coconut source)
        if not _coconut_match_check_0:  #61 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #61 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("start" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("year" in _coconut_match_kwargs)):  #61 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #61 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("start")  #61 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("year")  #61 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, FirstWholeWeek):  #61 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_data_fields(_coconut_match_temp_0, FirstWholeWeek, 'FirstWholeWeek', 0)  #61 (line in Coconut source)
                    _coconut_match_set_name_start = _coconut_match_temp_1  #61 (line in Coconut source)
                    _coconut_match_set_name_year = _coconut_match_temp_2  #61 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #61 (line in Coconut source)
                        if not _coconut_match_kwargs:  #61 (line in Coconut source)
                            _coconut_match_check_0 = True  #61 (line in Coconut source)
            if _coconut_match_check_0:  #61 (line in Coconut source)
                start = _coconut_match_set_name_start  #61 (line in Coconut source)
                year = _coconut_match_set_name_year  #61 (line in Coconut source)

                return _coconut_tail_call_of(firstDayOfWeekOnAfter)(  #61 (line in Coconut source)
                    start, fromOrdinalDate(year, 1))  #62 (line in Coconut source)

        if not _coconut_match_check_0:  #64 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #64 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("start" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("year" in _coconut_match_kwargs)):  #64 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0]  #64 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("start")  #64 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("year")  #64 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, FirstMostWeek):  #64 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_data_fields(_coconut_match_temp_4, FirstMostWeek, 'FirstMostWeek', 0)  #64 (line in Coconut source)
                    _coconut_match_set_name_start = _coconut_match_temp_5  #64 (line in Coconut source)
                    _coconut_match_set_name_year = _coconut_match_temp_6  #64 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #64 (line in Coconut source)
                        if not _coconut_match_kwargs:  #64 (line in Coconut source)
                            _coconut_match_check_0 = True  #64 (line in Coconut source)
            if _coconut_match_check_0:  #64 (line in Coconut source)
                start = _coconut_match_set_name_start  #64 (line in Coconut source)
                year = _coconut_match_set_name_year  #64 (line in Coconut source)

                return _coconut_tail_call_of(firstDayOfWeekOnAfter)(  #64 (line in Coconut source)
                    start, addDays(-3, fromOrdinalDate(year, 1)))  #65 (line in Coconut source)



        if _coconut_match_check_0 is False:  #58 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _first_day', _coconut_match_args, _coconut_match_kwargs)  #58 (line in Coconut source)




def toWeekCalendar(  #69 (line in Coconut source)
    first_week: FirstWeekType,  #70 (line in Coconut source)
    start: DayOfWeek,  #71 (line in Coconut source)
    day: Day) -> (  #72 (line in Coconut source)
    _coconut.typing.Tuple[int, int, DayOfWeek]):  #73 (line in Coconut source)
    """
    toWeekCalendar :: FirstWeekType -> DayOfWeek -> Day -> (Year, WeekOfYear, DayOfWeek)
    -- the year, week, and day in the calendar whose weeks start on start
    """  #77 (line in Coconut source)
    _coconut_where_y_0 = toOrdinalDate(day)[0]  #81 (line in Coconut source)
    _coconut_where_year_1 = next(  #82 (line in Coconut source)
        (n for n in (_coconut_where_y_0 + 1, _coconut_where_y_0, _coconut_where_y_0 - 1) if day >= _first_day(first_week, start, n)))  #83 (line in Coconut source)


    return (  #78 (line in Coconut source)
        _coconut_where_year_1, diffDays(day, _first_day(first_week, start, _coconut_where_year_1)) // 7 + 1, dayOfWeek(day))  #79 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(toWeekCalendar)  #69 (line in Coconut source)


@_coconut_tco  #87 (line in Coconut source)
def _week_calendar_day(  #87 (line in Coconut source)
    first_week: FirstWeekType,  #88 (line in Coconut source)
    start: DayOfWeek,  #89 (line in Coconut source)
    year: int,  #90 (line in Coconut source)
    week: int,  #91 (line in Coconut source)
    day: DayOfWeek  #92 (line in Coconut source)
    ) -> Day:  #93 (line in Coconut source)
    return _coconut_tail_call_of(addDays)(  #94 (line in Coconut source)
        (week - 1) * 7 + dayOfWeekDiff(day, start), _first_day(first_week, start, year))  #95 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_week_calendar_day)  #87 (line in Coconut source)


@_coconut_tco  #99 (line in Coconut source)
def fromWeekCalendar(  #99 (line in Coconut source)
    first_week: FirstWeekType,  #100 (line in Coconut source)
    start: DayOfWeek,  #101 (line in Coconut source)
    year: int,  #102 (line in Coconut source)
    week: int,  #103 (line in Coconut source)
    day: DayOfWeek  #104 (line in Coconut source)
    ) -> Day:  #105 (line in Coconut source)
    """
    fromWeekCalendar :: FirstWeekType -> DayOfWeek -> Year -> WeekOfYear -> DayOfWeek -> Day
    -- the inverse of toWeekCalendar; clips the week
    """  #109 (line in Coconut source)
    _coconut_where_clipped_0 = _week_calendar_day(first_week, start, year, _clip(1, 53, week), day)  #115 (line in Coconut source)


    if _coconut_where_clipped_0 < _first_day(first_week, start, year + 1):  #112 (line in Coconut source)
        return _coconut_where_clipped_0  #112 (line in Coconut source)
    return _coconut_tail_call_of(addDays)(-7, _coconut_where_clipped_0)  #113 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromWeekCalendar)  #99 (line in Coconut source)


@_coconut_tco  #118 (line in Coconut source)
def fromWeekCalendarValid(  #118 (line in Coconut source)
    first_week: FirstWeekType,  #119 (line in Coconut source)
    start: DayOfWeek,  #120 (line in Coconut source)
    year: int,  #121 (line in Coconut source)
    week: int,  #122 (line in Coconut source)
    day: DayOfWeek  #123 (line in Coconut source)
    ) -> Maybe[Day]:  #124 (line in Coconut source)
    """
    fromWeekCalendarValid :: FirstWeekType -> DayOfWeek -> Year -> WeekOfYear -> DayOfWeek -> Maybe Day
    """  #127 (line in Coconut source)
    _coconut_where_result_0 = _week_calendar_day(first_week, start, year, week, day)  #133 (line in Coconut source)


    if toWeekCalendar(first_week, start, _coconut_where_result_0) == (year, week, day):  #130 (line in Coconut source)
        return _coconut_tail_call_of(Just)(_coconut_where_result_0)  #129 (line in Coconut source)
    return nothing  #131 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromWeekCalendarValid)  #118 (line in Coconut source)


__all__ = [  #136 (line in Coconut source)
    "Year",  #137 (line in Coconut source)
    "WeekOfYear",  #138 (line in Coconut source)
    "DayOfWeek",  #139 (line in Coconut source)
    "dayOfWeek",  #140 (line in Coconut source)
    "FirstWeekType",  #141 (line in Coconut source)
    "FirstWholeWeek",  #142 (line in Coconut source)
    "FirstMostWeek",  #143 (line in Coconut source)
    "toWeekCalendar",  #144 (line in Coconut source)
    "fromWeekCalendar",  #145 (line in Coconut source)
    "fromWeekCalendarValid",  #146 (line in Coconut source)
    "YearWeekDay",  #147 (line in Coconut source)
    "toWeekDate",  #148 (line in Coconut source)
    "fromWeekDate",  #149 (line in Coconut source)
    "fromWeekDateValid",  #150 (line in Coconut source)
    "showWeekDate"]  #151 (line in Coconut source)
