#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xdbaf3d3f

# Compiled with Coconut version 3.4.0-post_dev37
# This file was compiled from ../../../../prelude-source/System/Cron/Internal/Check.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
System.Cron.Internal.Check (from the cron package): when a schedule matches.

These take a UTCTime, as Haskell's do, or one of Python's datetimes, in which
case the schedule is about what a clock in its time zone shows.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev37', '39', True)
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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



if TYPE_CHECKING:  #8 (line in Coconut source)
    import typing as T  #8 (line in Coconut source)
else:  #8 (line in Coconut source)
    try:  #8 (line in Coconut source)
        T = _coconut.typing  #8 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #8 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #8 (line in Coconut source)
from datetime import datetime  #9 (line in Coconut source)
from datetime import timedelta  #9 (line in Coconut source)

from prelude.base.types import Just  #11 (line in Coconut source)
from prelude.base.types import Maybe  #11 (line in Coconut source)
from prelude.base.types import nothing  #11 (line in Coconut source)
from prelude.Data.List.NonEmpty import toList  #12 (line in Coconut source)
from prelude.Data.Maybe import catMaybes  #13 (line in Coconut source)
from prelude.Data.Time.Calendar import Day  #14 (line in Coconut source)
from prelude.Data.Time.Calendar import fromGregorian  #14 (line in Coconut source)
from prelude.Data.Time.Calendar import fromGregorianValid  #14 (line in Coconut source)
from prelude.Data.Time.Calendar import toGregorian  #14 (line in Coconut source)
from prelude.Data.Time.Clock import DiffTime  #15 (line in Coconut source)
from prelude.Data.Time.Clock import UTCTime  #15 (line in Coconut source)
from prelude.Data.Time.Clock import addUTCTime  #15 (line in Coconut source)
from prelude.Data.Time.Clock import secondsToDiffTime  #15 (line in Coconut source)
from prelude.System.Cron.Types import CronField  #16 (line in Coconut source)
from prelude.System.Cron.Types import CronSchedule  #16 (line in Coconut source)
from prelude.System.Cron.Types import DaysOfMonth  #16 (line in Coconut source)
from prelude.System.Cron.Types import DaysOfWeek  #16 (line in Coconut source)
from prelude.System.Cron.Types import Field  #16 (line in Coconut source)
from prelude.System.Cron.Types import ListField  #16 (line in Coconut source)
from prelude.System.Cron.Types import RangeField  #16 (line in Coconut source)
from prelude.System.Cron.Types import SpecificField  #16 (line in Coconut source)
from prelude.System.Cron.Types import Star  #16 (line in Coconut source)
from prelude.System.Cron.Types import StepField  #16 (line in Coconut source)


class _Expanded(_coconut.typing.NamedTuple("_Expanded", [("minutes", 'T.List[int]'), ("hours", 'T.List[int]'), ("days", 'T.List[int]'), ("months", 'T.List[int]'), ("weekdays", 'T.List[int]')])):  #21 (line in Coconut source)
    """The numbers that each part of a schedule matches, in order."""  #24 (line in Coconut source)


    __slots__ = ()  #21 (line in Coconut source)
    _coconut_is_data = True  #21 (line in Coconut source)
    __match_args__ = ('minutes', 'hours', 'days', 'months', 'weekdays')  #21 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #21 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #21 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #21 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #21 (line in Coconut source)
    def __eq__(self, other):  #21 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #21 (line in Coconut source)
    def __hash__(self):  #21 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #21 (line in Coconut source)
    if not TYPE_CHECKING:  #21 (line in Coconut source)
        minutes: T.List[int]  #21 (line in Coconut source)
        hours: T.List[int]  #21 (line in Coconut source)
        days: T.List[int]  #21 (line in Coconut source)
        months: T.List[int]  #21 (line in Coconut source)
        weekdays: T.List[int]  #21 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #21 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #21 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #21 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #21 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #21 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (minutes, hours, days, months, weekdays,) = _coconut.data_field_getters(5)  #21 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #21 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('minutes', 'hours', 'days', 'months', 'weekdays'))  #21 (line in Coconut source)

if TYPE_CHECKING:  #27 (line in Coconut source)
    @_coconut_tco  #27 (line in Coconut source)
    def _expandField(least: int, most: int, field: T.Any) -> _coconut.typing.Iterable[int]:  #27 (line in Coconut source)
        """What a field matches, of the numbers from least to most."""  #27 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #27 (line in Coconut source)
            if _coconut.isinstance(field, _coconut.unhandled_data_type(Star, 0)[0] or Star) or _coconut.isinstance(field, _coconut.unhandled_data_type(SpecificField, 1)[0] or SpecificField) or _coconut.isinstance(field, _coconut.unhandled_data_type(RangeField, 2)[0] or RangeField) or _coconut.isinstance(field, _coconut.unhandled_data_type(Field, 1)[0] or Field) or _coconut.isinstance(field, _coconut.unhandled_data_type(ListField, 1)[0] or ListField):  #27 (line in Coconut source)
                pass  #27 (line in Coconut source)
            elif _coconut.isinstance(field, _coconut.unhandled_data_type(StepField, 2)[0] or StepField):  #27 (line in Coconut source)
                _coconut.match_unhandled(field)  #27 (line in Coconut source)
                _coconut_exhaustiveness_field_0 = _coconut.fields_of(StepField)(field)[0]  #27 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.unhandled_data_type(Star, 0)[0] or Star) or _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.unhandled_data_type(SpecificField, 1)[0] or SpecificField) or _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.unhandled_data_type(RangeField, 2)[0] or RangeField):  #27 (line in Coconut source)
                    pass  #27 (line in Coconut source)
                else:  #27 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_exhaustiveness_field_0)  #27 (line in Coconut source)
            else:  #27 (line in Coconut source)
                _coconut.match_must_be_total(field)  #27 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, Star, 'Star', 0)  # type: _coconut_matched_fields  #30 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, SpecificField, 'SpecificField', 1)  # type: _coconut_matched_fields  #31 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, RangeField, 'RangeField', 2)  # type: _coconut_matched_fields  #32 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, Field, 'Field', 1)  # type: _coconut_matched_fields  #33 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, ListField, 'ListField', 1)  # type: _coconut_matched_fields  #34 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, StepField, 'StepField', 2)  # type: _coconut_matched_fields  #39 (line in Coconut source)
        _coconut_case_fields_6 = _coconut_match_fields(None, Star, 'Star', 0)  # type: _coconut_matched_fields  #39 (line in Coconut source)
        _coconut_case_fields_7 = _coconut_match_fields(None, StepField, 'StepField', 2)  # type: _coconut_matched_fields  #40 (line in Coconut source)
        _coconut_case_fields_8 = _coconut_match_fields(None, SpecificField, 'SpecificField', 1)  # type: _coconut_matched_fields  #40 (line in Coconut source)
        _coconut_case_fields_9 = _coconut_match_fields(None, StepField, 'StepField', 2)  # type: _coconut_matched_fields  #41 (line in Coconut source)
        _coconut_case_fields_10 = _coconut_match_fields(None, RangeField, 'RangeField', 2)  # type: _coconut_matched_fields  #41 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Star, _coconut.typing.cast(Star, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #30 (line in Coconut source)
        if _coconut.is_instance(field, _coconut_case_instance_0):  #30 (line in Coconut source)
            return range(least, most + 1)  #30 (line in Coconut source)
        if _coconut.isinstance(field, SpecificField):  #31 (line in Coconut source)
            _coconut_case_n_0 = _coconut.fields_of(SpecificField)(field)[0]  #31 (line in Coconut source)
            return (_coconut_case_n_0,)  #31 (line in Coconut source)
        if _coconut.isinstance(field, RangeField):  #32 (line in Coconut source)
            _coconut_case_begin_0 = _coconut.fields_of(RangeField)(field)[0]  #32 (line in Coconut source)
            _coconut_case_end_0 = _coconut.fields_of(RangeField)(field)[1]  #32 (line in Coconut source)
            return range(_coconut_case_begin_0, _coconut_case_end_0 + 1)  #32 (line in Coconut source)
        if _coconut.isinstance(field, Field):  #33 (line in Coconut source)
            f = _coconut.fields_of(Field)(field)[0]  #33 (line in Coconut source)
            return _expandField(least, most, f)  #33 (line in Coconut source)
        if _coconut.isinstance(field, ListField):  #34 (line in Coconut source)
            fs = _coconut.fields_of(ListField)(field)[0]  #34 (line in Coconut source)
            return ((flatten)(  #37 (line in Coconut source)
                (map)(_coconut_partial(_expandField, least, most),  #36 (line in Coconut source)
                toList(fs))))  #35 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(Star, _coconut.typing.cast(Star, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #39 (line in Coconut source)
        if _coconut.isinstance(field, StepField) and _coconut.bool():  #39 (line in Coconut source)
            _coconut_case_item_0 = _coconut.fields_of(StepField)(field)[0]  #39 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_0, _coconut_case_instance_1)  #39 (line in Coconut source)
            _coconut_case_step_0 = _coconut.fields_of(StepField)(field)[1]  #39 (line in Coconut source)
            return range(least, most + 1, _coconut_case_step_0)  #39 (line in Coconut source)
        if _coconut.isinstance(field, StepField) and _coconut.bool():  #40 (line in Coconut source)
            _coconut_case_item_1 = _coconut.fields_of(StepField)(field)[0]  #40 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, SpecificField)  #40 (line in Coconut source)
            _coconut_case_n_1 = _coconut.fields_of(SpecificField)(_coconut_case_item_1)[0]  #40 (line in Coconut source)
            _coconut_case_step_1 = _coconut.fields_of(StepField)(field)[1]  #40 (line in Coconut source)
            return range(_coconut_case_n_1, most + 1, _coconut_case_step_1)  #40 (line in Coconut source)
        if _coconut.isinstance(field, StepField) and _coconut.bool():  #41 (line in Coconut source)
            _coconut_case_item_2 = _coconut.fields_of(StepField)(field)[0]  #41 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_2, RangeField)  #41 (line in Coconut source)
            _coconut_case_begin_1 = _coconut.fields_of(RangeField)(_coconut_case_item_2)[0]  #41 (line in Coconut source)
            _coconut_case_end_1 = _coconut.fields_of(RangeField)(_coconut_case_item_2)[1]  #41 (line in Coconut source)
            _coconut_case_step_2 = _coconut.fields_of(StepField)(field)[1]  #41 (line in Coconut source)
            return range(_coconut_case_begin_1, min(_coconut_case_end_1, most) + 1, _coconut_case_step_2)  #41 (line in Coconut source)


        raise _coconut.NotImplementedError  #27 (line in Coconut source)
else:  #27 (line in Coconut source)
    @_coconut_tco  #27 (line in Coconut source)
    @_coconut_match_params('3 least, most, field', {"least": 'int', "most": 'int', "field": 'T.Any', "return": '_coconut.typing.Iterable[int]'})  #28 (line in Coconut source)
    def _expandField(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #27 (line in Coconut source)
        """What a field matches, of the numbers from least to most."""  #27 (line in Coconut source)
        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #27 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #27 (line in Coconut source)
        while True:  #27 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #27 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #27 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #27 (line in Coconut source)
            if not _coconut_match_check_0:  #30 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("least" not in _coconut_match_kwargs) and ("most" not in _coconut_match_kwargs):  #30 (line in Coconut source)
                    _coconut_match_set_name_least = _coconut_match_args[0]  #30 (line in Coconut source)
                    _coconut_match_set_name_most = _coconut_match_args[1]  #30 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[2]  #30 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_0, Star):  #30 (line in Coconut source)
                        _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, Star, 'Star', 0)  # type: _coconut_matched_fields  #30 (line in Coconut source)
                        if _coconut_match_temp_1 is not None:  #30 (line in Coconut source)
                            if not _coconut_match_kwargs:  #30 (line in Coconut source)
                                _coconut_match_check_0 = True  #30 (line in Coconut source)
                if _coconut_match_check_0:  #30 (line in Coconut source)
                    least = _coconut_match_set_name_least  #30 (line in Coconut source)
                    most = _coconut_match_set_name_most  #30 (line in Coconut source)

                    return range(least, most + 1)  #30 (line in Coconut source)

            if not _coconut_match_check_0:  #31 (line in Coconut source)
                if _coconut_match_args_len == 3:  #31 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[2]  #31 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_2, SpecificField):  #31 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, SpecificField, 'SpecificField', 1)  # type: _coconut_matched_fields  #31 (line in Coconut source)
                        if _coconut_match_temp_3 is not None:  #31 (line in Coconut source)
                            _coconut_match_set_name_n = _coconut_match_temp_3[0]  #31 (line in Coconut source)
                            if not _coconut_match_kwargs:  #31 (line in Coconut source)
                                _coconut_match_check_0 = True  #31 (line in Coconut source)
                if _coconut_match_check_0:  #31 (line in Coconut source)
                    n = _coconut_match_set_name_n  #31 (line in Coconut source)

                    return (n,)  #31 (line in Coconut source)

            if not _coconut_match_check_0:  #32 (line in Coconut source)
                if _coconut_match_args_len == 3:  #32 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[2]  #32 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_4, RangeField):  #32 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, RangeField, 'RangeField', 2)  # type: _coconut_matched_fields  #32 (line in Coconut source)
                        if _coconut_match_temp_5 is not None:  #32 (line in Coconut source)
                            _coconut_match_set_name_begin = _coconut_match_temp_5[0]  #32 (line in Coconut source)
                            _coconut_match_set_name_end = _coconut_match_temp_5[1]  #32 (line in Coconut source)
                            if not _coconut_match_kwargs:  #32 (line in Coconut source)
                                _coconut_match_check_0 = True  #32 (line in Coconut source)
                if _coconut_match_check_0:  #32 (line in Coconut source)
                    begin = _coconut_match_set_name_begin  #32 (line in Coconut source)
                    end = _coconut_match_set_name_end  #32 (line in Coconut source)

                    return range(begin, end + 1)  #32 (line in Coconut source)

            if not _coconut_match_check_0:  #33 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("least" not in _coconut_match_kwargs) and ("most" not in _coconut_match_kwargs):  #33 (line in Coconut source)
                    _coconut_match_set_name_least = _coconut_match_args[0]  #33 (line in Coconut source)
                    _coconut_match_set_name_most = _coconut_match_args[1]  #33 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[2]  #33 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_6, Field):  #33 (line in Coconut source)
                        _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_6, Field, 'Field', 1)  # type: _coconut_matched_fields  #33 (line in Coconut source)
                        if _coconut_match_temp_7 is not None:  #33 (line in Coconut source)
                            _coconut_match_set_name_f = _coconut_match_temp_7[0]  #33 (line in Coconut source)
                            if not _coconut_match_kwargs:  #33 (line in Coconut source)
                                _coconut_match_check_0 = True  #33 (line in Coconut source)
                if _coconut_match_check_0:  #33 (line in Coconut source)
                    least = _coconut_match_set_name_least  #33 (line in Coconut source)
                    most = _coconut_match_set_name_most  #33 (line in Coconut source)
                    f = _coconut_match_set_name_f  #33 (line in Coconut source)

                    try:  #33 (line in Coconut source)
                        _coconut_tre_check_0 = _expandField is _coconut_recursive_func_0  #33 (line in Coconut source)
                    except _coconut.NameError:  #33 (line in Coconut source)
                        _coconut_tre_check_0 = False  #33 (line in Coconut source)
                    if _coconut_tre_check_0:  #33 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(least, most, f)  #33 (line in Coconut source)
                        continue  #33 (line in Coconut source)
                    else:  #33 (line in Coconut source)
                        return _coconut_tail_call_of(_expandField)(least, most, f)  #33 (line in Coconut source)


            if not _coconut_match_check_0:  #34 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("least" not in _coconut_match_kwargs) and ("most" not in _coconut_match_kwargs):  #34 (line in Coconut source)
                    _coconut_match_set_name_least = _coconut_match_args[0]  #34 (line in Coconut source)
                    _coconut_match_set_name_most = _coconut_match_args[1]  #34 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[2]  #34 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_8, ListField):  #34 (line in Coconut source)
                        _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_8, ListField, 'ListField', 1)  # type: _coconut_matched_fields  #34 (line in Coconut source)
                        if _coconut_match_temp_9 is not None:  #34 (line in Coconut source)
                            _coconut_match_set_name_fs = _coconut_match_temp_9[0]  #34 (line in Coconut source)
                            if not _coconut_match_kwargs:  #34 (line in Coconut source)
                                _coconut_match_check_0 = True  #34 (line in Coconut source)
                if _coconut_match_check_0:  #34 (line in Coconut source)
                    least = _coconut_match_set_name_least  #34 (line in Coconut source)
                    most = _coconut_match_set_name_most  #34 (line in Coconut source)
                    fs = _coconut_match_set_name_fs  #34 (line in Coconut source)

                    return ((flatten)(  #37 (line in Coconut source)
                        (map)(_coconut_partial(_expandField, least, most),  #36 (line in Coconut source)
                        toList(fs))))  #35 (line in Coconut source)

            if not _coconut_match_check_0:  #39 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("least" not in _coconut_match_kwargs) and ("most" not in _coconut_match_kwargs):  #39 (line in Coconut source)
                    _coconut_match_set_name_least = _coconut_match_args[0]  #39 (line in Coconut source)
                    _coconut_match_set_name_most = _coconut_match_args[1]  #39 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[2]  #39 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_10, StepField):  #39 (line in Coconut source)
                        _coconut_match_temp_11 = _coconut_match_fields(_coconut_match_temp_10, StepField, 'StepField', 2)  # type: _coconut_matched_fields  #39 (line in Coconut source)
                        if _coconut_match_temp_11 is not None:  #39 (line in Coconut source)
                            _coconut_match_temp_12 = _coconut_match_temp_11[0]  #39 (line in Coconut source)
                            _coconut_match_set_name_step = _coconut_match_temp_11[1]  #39 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_12, Star):  #39 (line in Coconut source)
                                _coconut_match_temp_13 = _coconut_match_fields(_coconut_match_temp_12, Star, 'Star', 0)  # type: _coconut_matched_fields  #39 (line in Coconut source)
                                if _coconut_match_temp_13 is not None:  #39 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #39 (line in Coconut source)
                                        _coconut_match_check_0 = True  #39 (line in Coconut source)
                if _coconut_match_check_0:  #39 (line in Coconut source)
                    least = _coconut_match_set_name_least  #39 (line in Coconut source)
                    most = _coconut_match_set_name_most  #39 (line in Coconut source)
                    step = _coconut_match_set_name_step  #39 (line in Coconut source)

                    return range(least, most + 1, step)  #39 (line in Coconut source)

            if not _coconut_match_check_0:  #40 (line in Coconut source)
                if not TYPE_CHECKING:  #40 (line in Coconut source)
                    _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[2], StepField)) if _coconut_match_args_len == 3 else False  #40 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_0:  #40 (line in Coconut source)
                    if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("most" not in _coconut_match_kwargs):  #40 (line in Coconut source)
                        _coconut_match_set_name_most = _coconut_match_args[1]  #40 (line in Coconut source)
                        _coconut_match_temp_14 = _coconut_match_args[2]  #40 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_14, StepField):  #40 (line in Coconut source)
                            _coconut_match_temp_15 = _coconut_match_fields(_coconut_match_temp_14, StepField, 'StepField', 2)  # type: _coconut_matched_fields  #40 (line in Coconut source)
                            if _coconut_match_temp_15 is not None:  #40 (line in Coconut source)
                                _coconut_match_temp_16 = _coconut_match_temp_15[0]  #40 (line in Coconut source)
                                _coconut_match_set_name_step = _coconut_match_temp_15[1]  #40 (line in Coconut source)
                                if _coconut.isinstance(_coconut_match_temp_16, SpecificField):  #40 (line in Coconut source)
                                    _coconut_match_temp_17 = _coconut_match_fields(_coconut_match_temp_16, SpecificField, 'SpecificField', 1)  # type: _coconut_matched_fields  #40 (line in Coconut source)
                                    if _coconut_match_temp_17 is not None:  #40 (line in Coconut source)
                                        _coconut_match_set_name_n = _coconut_match_temp_17[0]  #40 (line in Coconut source)
                                        if not _coconut_match_kwargs:  #40 (line in Coconut source)
                                            _coconut_match_check_0 = True  #40 (line in Coconut source)
                    if _coconut_match_check_0:  #40 (line in Coconut source)
                        most = _coconut_match_set_name_most  #40 (line in Coconut source)
                        n = _coconut_match_set_name_n  #40 (line in Coconut source)
                        step = _coconut_match_set_name_step  #40 (line in Coconut source)

                        return range(n, most + 1, step)  #40 (line in Coconut source)

            if not _coconut_match_check_0:  #41 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_0:  #41 (line in Coconut source)
                    if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("most" not in _coconut_match_kwargs):  #41 (line in Coconut source)
                        _coconut_match_set_name_most = _coconut_match_args[1]  #41 (line in Coconut source)
                        _coconut_match_temp_18 = _coconut_match_args[2]  #41 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_18, StepField):  #41 (line in Coconut source)
                            _coconut_match_temp_19 = _coconut_match_fields(_coconut_match_temp_18, StepField, 'StepField', 2)  # type: _coconut_matched_fields  #41 (line in Coconut source)
                            if _coconut_match_temp_19 is not None:  #41 (line in Coconut source)
                                _coconut_match_temp_20 = _coconut_match_temp_19[0]  #41 (line in Coconut source)
                                _coconut_match_set_name_step = _coconut_match_temp_19[1]  #41 (line in Coconut source)
                                if _coconut.isinstance(_coconut_match_temp_20, RangeField):  #41 (line in Coconut source)
                                    _coconut_match_temp_21 = _coconut_match_fields(_coconut_match_temp_20, RangeField, 'RangeField', 2)  # type: _coconut_matched_fields  #41 (line in Coconut source)
                                    if _coconut_match_temp_21 is not None:  #41 (line in Coconut source)
                                        _coconut_match_set_name_begin = _coconut_match_temp_21[0]  #41 (line in Coconut source)
                                        _coconut_match_set_name_end = _coconut_match_temp_21[1]  #41 (line in Coconut source)
                                        if not _coconut_match_kwargs:  #41 (line in Coconut source)
                                            _coconut_match_check_0 = True  #41 (line in Coconut source)
                    if _coconut_match_check_0:  #41 (line in Coconut source)
                        most = _coconut_match_set_name_most  #41 (line in Coconut source)
                        begin = _coconut_match_set_name_begin  #41 (line in Coconut source)
                        end = _coconut_match_set_name_end  #41 (line in Coconut source)
                        step = _coconut_match_set_name_step  #41 (line in Coconut source)

                        return range(begin, min(end, most) + 1, step)  #41 (line in Coconut source)



            if _coconut_match_check_0 is False:  #27 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _expandField:', _coconut_match_args, _coconut_match_kwargs)  #27 (line in Coconut source)
            return None  #27 (line in Coconut source)

    _coconut_recursive_func_0 = _expandField  #27 (line in Coconut source)



def _expand(cs: CronSchedule) -> _Expanded:  #44 (line in Coconut source)
    _coconut_where_numbers_0 = lambda least, most, field: sorted(set(_expandField(least, most, field)))  #51 (line in Coconut source)


    return _Expanded(  #44 (line in Coconut source)
        _coconut_where_numbers_0(0, 59, cs.minute.minuteSpec),  #45 (line in Coconut source)
        _coconut_where_numbers_0(0, 23, cs.hour.hourSpec),  #46 (line in Coconut source)
        _coconut_where_numbers_0(1, 31, cs.dayOfMonth.dayOfMonthSpec),  #47 (line in Coconut source)
        _coconut_where_numbers_0(1, 12, cs.month.monthSpec),  #48 (line in Coconut source)
        sorted({n % 7 for n in _expandField(0, 7, cs.dayOfWeek.dayOfWeekSpec)}))  #49 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_expand)  #44 (line in Coconut source)


if TYPE_CHECKING:  #54 (line in Coconut source)
    def restricted(field: CronField) -> bool:  #54 (line in Coconut source)
        """
    restricted :: CronField -> Bool
    -- whether a field isn't just a star
    """  #54 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #54 (line in Coconut source)
            if _coconut.isinstance(field, _coconut.unhandled_data_type(Field, 1)[0] or Field) or _coconut.isinstance(field, _coconut.unhandled_data_type(ListField, 1)[0] or ListField) or _coconut.isinstance(field, _coconut.unhandled_data_type(StepField, 2)[0] or StepField):  #54 (line in Coconut source)
                pass  #54 (line in Coconut source)
            else:  #54 (line in Coconut source)
                _coconut.match_must_be_total(field)  #54 (line in Coconut source)
        _coconut_case_fields_11 = _coconut_match_fields(None, Field, 'Field', 1)  # type: _coconut_matched_fields  #60 (line in Coconut source)
        _coconut_case_fields_12 = _coconut_match_fields(None, ListField, 'ListField', 1)  # type: _coconut_matched_fields  #61 (line in Coconut source)
        _coconut_case_fields_13 = _coconut_match_fields(None, StepField, 'StepField', 2)  # type: _coconut_matched_fields  #62 (line in Coconut source)
        if _coconut.isinstance(field, Field):  #60 (line in Coconut source)
            _coconut_case_f_0 = _coconut.fields_of(Field)(field)[0]  #60 (line in Coconut source)
            return _coconut_case_f_0 != Star()  #60 (line in Coconut source)
        if _coconut.isinstance(field, ListField):  #61 (line in Coconut source)
            fs = _coconut.fields_of(ListField)(field)[0]  #61 (line in Coconut source)
            return Star() not in toList(fs)  #61 (line in Coconut source)
        if _coconut.isinstance(field, StepField):  #62 (line in Coconut source)
            _coconut_case_f_1 = _coconut.fields_of(StepField)(field)[0]  #62 (line in Coconut source)
            step = _coconut.fields_of(StepField)(field)[1]  #62 (line in Coconut source)
            return (_coconut_case_f_1, step) != (Star(), 1)  #62 (line in Coconut source)


        raise _coconut.NotImplementedError  #54 (line in Coconut source)
else:  #54 (line in Coconut source)
    @_coconut_match_params('1 field', {"field": 'CronField', "return": 'bool'})  #54 (line in Coconut source)
    def restricted(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #54 (line in Coconut source)
        """
    restricted :: CronField -> Bool
    -- whether a field isn't just a star
    """  #54 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #54 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #54 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #54 (line in Coconut source)
        if not _coconut_match_check_1:  #60 (line in Coconut source)
            if _coconut_match_args_len == 1:  #60 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[0]  #60 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_22, Field):  #60 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_fields(_coconut_match_temp_22, Field, 'Field', 1)  # type: _coconut_matched_fields  #60 (line in Coconut source)
                    if _coconut_match_temp_23 is not None:  #60 (line in Coconut source)
                        _coconut_match_set_name_f = _coconut_match_temp_23[0]  #60 (line in Coconut source)
                        if not _coconut_match_kwargs:  #60 (line in Coconut source)
                            _coconut_match_check_1 = True  #60 (line in Coconut source)
            if _coconut_match_check_1:  #60 (line in Coconut source)
                f = _coconut_match_set_name_f  #60 (line in Coconut source)

                return f != Star()  #60 (line in Coconut source)

        if not _coconut_match_check_1:  #61 (line in Coconut source)
            if _coconut_match_args_len == 1:  #61 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[0]  #61 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_24, ListField):  #61 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_fields(_coconut_match_temp_24, ListField, 'ListField', 1)  # type: _coconut_matched_fields  #61 (line in Coconut source)
                    if _coconut_match_temp_25 is not None:  #61 (line in Coconut source)
                        _coconut_match_set_name_fs = _coconut_match_temp_25[0]  #61 (line in Coconut source)
                        if not _coconut_match_kwargs:  #61 (line in Coconut source)
                            _coconut_match_check_1 = True  #61 (line in Coconut source)
            if _coconut_match_check_1:  #61 (line in Coconut source)
                fs = _coconut_match_set_name_fs  #61 (line in Coconut source)

                return Star() not in toList(fs)  #61 (line in Coconut source)

        if not _coconut_match_check_1:  #62 (line in Coconut source)
            if _coconut_match_args_len == 1:  #62 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[0]  #62 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_26, StepField):  #62 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_fields(_coconut_match_temp_26, StepField, 'StepField', 2)  # type: _coconut_matched_fields  #62 (line in Coconut source)
                    if _coconut_match_temp_27 is not None:  #62 (line in Coconut source)
                        _coconut_match_set_name_f = _coconut_match_temp_27[0]  #62 (line in Coconut source)
                        _coconut_match_set_name_step = _coconut_match_temp_27[1]  #62 (line in Coconut source)
                        if not _coconut_match_kwargs:  #62 (line in Coconut source)
                            _coconut_match_check_1 = True  #62 (line in Coconut source)
            if _coconut_match_check_1:  #62 (line in Coconut source)
                f = _coconut_match_set_name_f  #62 (line in Coconut source)
                step = _coconut_match_set_name_step  #62 (line in Coconut source)

                return (f, step) != (Star(), 1)  #62 (line in Coconut source)



        if _coconut_match_check_1 is False:  #54 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def restricted:', _coconut_match_args, _coconut_match_kwargs)  #54 (line in Coconut source)




@_coconut_tco  #65 (line in Coconut source)
def _eitherDay(cs: CronSchedule) -> bool:  #65 (line in Coconut source)
    """Whether it's enough for either the day of the month or the day of the week to match."""  #66 (line in Coconut source)
    if TYPE_CHECKING:  #67 (line in Coconut source)
        return restricted(cs.dayOfMonth.dayOfMonthSpec) and restricted(cs.dayOfWeek.dayOfWeekSpec)  #67 (line in Coconut source)
    else:  #67 (line in Coconut source)
        _coconut_tail_operand_0 = restricted(cs.dayOfMonth.dayOfMonthSpec)  #67 (line in Coconut source)
        if not _coconut_tail_operand_0:  #67 (line in Coconut source)
            return _coconut_tail_operand_0  #67 (line in Coconut source)
        return _coconut_tail_call_of(restricted)(cs.dayOfWeek.dayOfWeekSpec)  #67 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_eitherDay)  #65 (line in Coconut source)


def _weekday(day: Day) -> int:  #70 (line in Coconut source)
    """The day of the week, from 0 for Sunday."""  #71 (line in Coconut source)
    return (day.toModifiedJulianDay + 3) % 7  #72 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_weekday)  #70 (line in Coconut source)


@_coconut_tco  #75 (line in Coconut source)
def _clock(t: datetime) -> UTCTime:  #75 (line in Coconut source)
    """What a clock shows, as if it were in UTC."""  #76 (line in Coconut source)
    return _coconut_tail_call_of(UTCTime)(  #77 (line in Coconut source)
        fromGregorian(t.year, t.month, t.day),  #78 (line in Coconut source)
        secondsToDiffTime(t.hour * 3600 + t.minute * 60 + t.second) + DiffTime(t.microsecond * 10**6))  #79 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_clock)  #75 (line in Coconut source)


if TYPE_CHECKING:  #83 (line in Coconut source)
    @_coconut_tco  #83 (line in Coconut source)
    def scheduleMatches(cs: CronSchedule, t: _coconut.typing.Union[UTCTime, datetime]) -> bool:  #83 (line in Coconut source)
        """
    scheduleMatches :: CronSchedule -> UTCTime -> Bool
    -- whether something with this schedule runs in this minute
    """  #83 (line in Coconut source)

        _coconut_case_fields_14 = _coconut_match_fields(None, UTCTime, 'UTCTime', 2)  # type: _coconut_matched_fields  #90 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(datetime, _coconut.typing.cast(datetime, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #89 (line in Coconut source)
        if _coconut.is_instance(t, _coconut_case_instance_2):  #89 (line in Coconut source)
            _coconut_case_t_0 = t  #89 (line in Coconut source)
            return scheduleMatches(cs, _clock(_coconut_case_t_0))  #89 (line in Coconut source)
        if _coconut.isinstance(t, UTCTime):  #90 (line in Coconut source)
            day = _coconut.fields_of(UTCTime)(t)[0]  #90 (line in Coconut source)
            time = _coconut.fields_of(UTCTime)(t)[1]  #90 (line in Coconut source)
            minutes, hours, days, months, weekdays = _expand(cs)  #91 (line in Coconut source)
            _, month, day_of_month = toGregorian(day)  #92 (line in Coconut source)
            hour, minute = divmod(int(time.seconds() // 60), 60)  #93 (line in Coconut source)
            matches = (day_of_month in days, _weekday(day) in weekdays)  #94 (line in Coconut source)
            return (  #95 (line in Coconut source)
                minute in minutes and hour in hours and month in months  #96 (line in Coconut source)
                and (any(matches) if _eitherDay(cs) else all(matches)))  #97 (line in Coconut source)


        raise _coconut.NotImplementedError  #83 (line in Coconut source)
else:  #83 (line in Coconut source)
    @_coconut_tco  #83 (line in Coconut source)
    @_coconut_match_params('0 cs, t', {"cs": 'CronSchedule', "t": '_coconut.typing.Union[UTCTime, datetime]', "return": 'bool'})  #87 (line in Coconut source)
    def scheduleMatches(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #83 (line in Coconut source)
        """
    scheduleMatches :: CronSchedule -> UTCTime -> Bool
    -- whether something with this schedule runs in this minute
    """  #83 (line in Coconut source)
        def _coconut_mock_1(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #83 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #83 (line in Coconut source)
        while True:  #83 (line in Coconut source)

            _coconut_match_check_2 = False  # type: _coconut.bool  #83 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #83 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #83 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #83 (line in Coconut source)
            if not _coconut_match_check_2:  #89 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #89 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("cs" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("t" in _coconut_match_kwargs)):  #89 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("cs")  #89 (line in Coconut source)
                    _coconut_match_temp_29 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("t")  #89 (line in Coconut source)
                    _coconut_match_set_name_cs = _coconut_match_temp_28  #89 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_29, datetime):  #89 (line in Coconut source)
                        _coconut_match_set_name_t = _coconut_match_temp_29  #89 (line in Coconut source)
                        if not _coconut_match_kwargs:  #89 (line in Coconut source)
                            _coconut_match_check_2 = True  #89 (line in Coconut source)
                if _coconut_match_check_2:  #89 (line in Coconut source)
                    cs = _coconut_match_set_name_cs  #89 (line in Coconut source)
                    t = _coconut_match_set_name_t  #89 (line in Coconut source)

                    try:  #89 (line in Coconut source)
                        _coconut_tre_check_0 = scheduleMatches is _coconut_recursive_func_1  #89 (line in Coconut source)
                    except _coconut.NameError:  #89 (line in Coconut source)
                        _coconut_tre_check_0 = False  #89 (line in Coconut source)
                    if _coconut_tre_check_0:  #89 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_1(cs, _clock(t))  #89 (line in Coconut source)
                        continue  #89 (line in Coconut source)
                    else:  #89 (line in Coconut source)
                        return _coconut_tail_call_of(scheduleMatches)(cs, _clock(t))  #89 (line in Coconut source)


            if not _coconut_match_check_2:  #90 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #90 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("cs" not in _coconut_match_kwargs):  #90 (line in Coconut source)
                    _coconut_match_set_name_cs = _coconut_match_args[0]  #90 (line in Coconut source)
                    _coconut_match_temp_30 = _coconut_match_args[1]  #90 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_30, UTCTime):  #90 (line in Coconut source)
                        _coconut_match_temp_31 = _coconut_match_fields(_coconut_match_temp_30, UTCTime, 'UTCTime', 2)  # type: _coconut_matched_fields  #90 (line in Coconut source)
                        if _coconut_match_temp_31 is not None:  #90 (line in Coconut source)
                            _coconut_match_set_name_day = _coconut_match_temp_31[0]  #90 (line in Coconut source)
                            _coconut_match_set_name_time = _coconut_match_temp_31[1]  #90 (line in Coconut source)
                            if not _coconut_match_kwargs:  #90 (line in Coconut source)
                                _coconut_match_check_2 = True  #90 (line in Coconut source)
                if _coconut_match_check_2:  #90 (line in Coconut source)
                    cs = _coconut_match_set_name_cs  #90 (line in Coconut source)
                    day = _coconut_match_set_name_day  #90 (line in Coconut source)
                    time = _coconut_match_set_name_time  #90 (line in Coconut source)

                    minutes, hours, days, months, weekdays = _expand(cs)  #91 (line in Coconut source)
                    _, month, day_of_month = toGregorian(day)  #92 (line in Coconut source)
                    hour, minute = divmod(int(time.seconds() // 60), 60)  #93 (line in Coconut source)
                    matches = (day_of_month in days, _weekday(day) in weekdays)  #94 (line in Coconut source)
                    return (minute in minutes and hour in hours and month in months  #96 (line in Coconut source)
                        and (any(matches) if _eitherDay(cs) else all(matches)))  #97 (line in Coconut source)



            if _coconut_match_check_2 is False:  #83 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def scheduleMatches:', _coconut_match_args, _coconut_match_kwargs)  #83 (line in Coconut source)
            return None  #83 (line in Coconut source)

    _coconut_recursive_func_1 = scheduleMatches  #83 (line in Coconut source)



@_coconut_tco  #101 (line in Coconut source)
def _dates(months: T.List[int], days: T.List[int], start: Day) -> _coconut.typing.Iterable[Day]:  #101 (line in Coconut source)
    """All of these days of these months, from the start's month on."""  #102 (line in Coconut source)
    year, month, _ = toGregorian(start)  #103 (line in Coconut source)
    first = ((year, m) for m in months if m >= month)  #104 (line in Coconut source)
    later = ((y, m) for y in count(year + 1) for m in months)  #105 (line in Coconut source)
    return _coconut_tail_call_of(catMaybes)((fromGregorianValid(y, m, d) for y, m in _coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in (_coconut_eager_thunk(lambda: first), _coconut_eager_thunk(lambda: later)))) for d in days))  #106 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_dates)  #101 (line in Coconut source)


if TYPE_CHECKING:  #109 (line in Coconut source)
    @_coconut.typing.overload  #109 (line in Coconut source)
    @_coconut_tco  #109 (line in Coconut source)
    def nextMatch(cs: CronSchedule, now: UTCTime) -> Maybe[UTCTime]:  #109 (line in Coconut source)
        """
    nextMatch :: CronSchedule -> UTCTime -> Maybe UTCTime
    -- the next time, after this one, that something with this schedule runs;
    --  nothing if it's only on days like February 30th
    """  #109 (line in Coconut source)

        _coconut_case_instance_3 = _coconut.instance_of(datetime, _coconut.typing.cast(datetime, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #117 (line in Coconut source)
        if _coconut.is_instance(now, _coconut_case_instance_3):  #117 (line in Coconut source)
            raise _coconut.NotImplementedError  #117 (line in Coconut source)
        if _eitherDay(cs):  #120 (line in Coconut source)
            found = (list)(catMaybes([  #121 (line in Coconut source)
                nextMatch(cs._replace(dayOfMonth=DaysOfMonth(Field(Star()))), now),  #122 (line in Coconut source)
                nextMatch(cs._replace(dayOfWeek=DaysOfWeek(Field(Star()))), now)]))  #123 (line in Coconut source)
            return Just(min(found)) if found else nothing  #125 (line in Coconut source)
        raise _coconut.NotImplementedError  #126 (line in Coconut source)
    @_coconut.typing.overload  #109 (line in Coconut source)
    @_coconut_tco  #109 (line in Coconut source)
    def nextMatch(cs: CronSchedule, now: datetime) -> Maybe[datetime]:  #109 (line in Coconut source)
        """
    nextMatch :: CronSchedule -> UTCTime -> Maybe UTCTime
    -- the next time, after this one, that something with this schedule runs;
    --  nothing if it's only on days like February 30th
    """  #109 (line in Coconut source)

        _coconut_case_instance_4 = _coconut.instance_of(datetime, _coconut.typing.cast(datetime, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #117 (line in Coconut source)
        if _coconut.is_instance(now, _coconut_case_instance_4):  #117 (line in Coconut source)
            raise _coconut.NotImplementedError  #117 (line in Coconut source)
        _coconut.match_must_be_first(_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(datetime, None)), _coconut.typing.cast(UTCTime, None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #120 (line in Coconut source)
        if _eitherDay(cs):  #120 (line in Coconut source)
            found = (list)(catMaybes([  #121 (line in Coconut source)
                nextMatch(cs._replace(dayOfMonth=DaysOfMonth(Field(Star()))), now),  #122 (line in Coconut source)
                nextMatch(cs._replace(dayOfWeek=DaysOfWeek(Field(Star()))), now)]))  #123 (line in Coconut source)
            return Just(min(found)) if found else nothing  #125 (line in Coconut source)
        raise _coconut.NotImplementedError  #126 (line in Coconut source)
    @_coconut_tco  #109 (line in Coconut source)
    def nextMatch(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #109 (line in Coconut source)
        """
    nextMatch :: CronSchedule -> UTCTime -> Maybe UTCTime
    -- the next time, after this one, that something with this schedule runs;
    --  nothing if it's only on days like February 30th
    """  #109 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #109 (line in Coconut source)
else:  #109 (line in Coconut source)
    @_coconut_tco  #109 (line in Coconut source)
    @_coconut_match_params('0 cs, now')  #114 (line in Coconut source)
    def nextMatch(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #109 (line in Coconut source)
        """
    nextMatch :: CronSchedule -> UTCTime -> Maybe UTCTime
    -- the next time, after this one, that something with this schedule runs;
    --  nothing if it's only on days like February 30th
    """  #109 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #109 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #109 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #109 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #109 (line in Coconut source)
        if not _coconut_match_check_3:  #117 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #117 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("cs" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("now" in _coconut_match_kwargs)):  #117 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("cs")  #117 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("now")  #117 (line in Coconut source)
                _coconut_match_set_name_cs = _coconut_match_temp_32  #117 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_33, datetime):  #117 (line in Coconut source)
                    _coconut_match_set_name_now = _coconut_match_temp_33  #117 (line in Coconut source)
                    if not _coconut_match_kwargs:  #117 (line in Coconut source)
                        _coconut_match_check_3 = True  #117 (line in Coconut source)
            if _coconut_match_check_3:  #117 (line in Coconut source)
                cs = _coconut_match_set_name_cs  #117 (line in Coconut source)
                now = _coconut_match_set_name_now  #117 (line in Coconut source)

                return _coconut_tail_call_of(nextMatch(cs, _clock(now)).__fmap__)(lambda t: (  #117 (line in Coconut source)
                    datetime(*toGregorian(t.utctDay), tzinfo=now.tzinfo) + timedelta(seconds=int(t.utctDayTime.seconds()))))  #118 (line in Coconut source)

        if not _coconut_match_check_3:  #120 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #120 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("cs" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("now" in _coconut_match_kwargs)):  #120 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("cs")  #120 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("now")  #120 (line in Coconut source)
                _coconut_match_set_name_cs = _coconut_match_temp_34  #120 (line in Coconut source)
                _coconut_match_set_name_now = _coconut_match_temp_35  #120 (line in Coconut source)
                if not _coconut_match_kwargs:  #120 (line in Coconut source)
                    _coconut_match_check_3 = True  #120 (line in Coconut source)
            if _coconut_match_check_3:  #120 (line in Coconut source)
                cs = _coconut_match_set_name_cs  #120 (line in Coconut source)
                now = _coconut_match_set_name_now  #120 (line in Coconut source)
                if _eitherDay(cs):  #120 (line in Coconut source)

                    found = (list)(catMaybes([  #121 (line in Coconut source)
                        nextMatch(cs._replace(dayOfMonth=DaysOfMonth(Field(Star()))), now),  #122 (line in Coconut source)
                        nextMatch(cs._replace(dayOfWeek=DaysOfWeek(Field(Star()))), now)]))  #123 (line in Coconut source)
                    if found:  #125 (line in Coconut source)
                        return _coconut_tail_call_of(Just)(min(found))  #125 (line in Coconut source)
                    return nothing  #125 (line in Coconut source)
                else:  #120 (line in Coconut source)
                    _coconut_match_check_3 = False  #120 (line in Coconut source)

        if not _coconut_match_check_3:  #126 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #126 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("cs" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("now" in _coconut_match_kwargs)):  #126 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("cs")  #126 (line in Coconut source)
                _coconut_match_temp_37 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("now")  #126 (line in Coconut source)
                _coconut_match_set_name_cs = _coconut_match_temp_36  #126 (line in Coconut source)
                _coconut_match_set_name_now = _coconut_match_temp_37  #126 (line in Coconut source)
                if not _coconut_match_kwargs:  #126 (line in Coconut source)
                    _coconut_match_check_3 = True  #126 (line in Coconut source)
            if _coconut_match_check_3:  #126 (line in Coconut source)
                cs = _coconut_match_set_name_cs  #126 (line in Coconut source)
                now = _coconut_match_set_name_now  #126 (line in Coconut source)

                minutes, hours, days, months, weekdays = _expand(cs)  #127 (line in Coconut source)
# (there's a leap year sooner or later)
                if not (minutes and hours and weekdays and any(  #129 (line in Coconut source)
                    ((isinstance)(fromGregorianValid(2000, m, d), Just) for m in months for d in days[:1]))):  #130 (line in Coconut source)
                    return nothing  #132 (line in Coconut source)
                times = [secondsToDiffTime(h * 3600 + m * 60) for h in hours for m in minutes]  #133 (line in Coconut source)
                start = addUTCTime(60, now).utctDay  #134 (line in Coconut source)
                return _coconut_tail_call_of(Just)(next(  #135 (line in Coconut source)
                    (t for day in _dates(months, days, start) if _weekday(day) in weekdays  #136 (line in Coconut source)
                    for t in map(_coconut_partial(UTCTime, day), times) if t > now)))  #137 (line in Coconut source)



        if _coconut_match_check_3 is False:  #109 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def nextMatch:', _coconut_match_args, _coconut_match_kwargs)  #109 (line in Coconut source)




__all__ = [  #141 (line in Coconut source)
    "restricted",  #142 (line in Coconut source)
    "scheduleMatches",  #143 (line in Coconut source)
    "nextMatch"]  #144 (line in Coconut source)
