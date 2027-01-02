#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xec6b50db

# Compiled with Coconut version 3.4.0-post_dev144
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
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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



if TYPE_CHECKING:  #8 (line in Coconut source)
    import typing as T  #8 (line in Coconut source)
else:  #8 (line in Coconut source)
    try:  #8 (line in Coconut source)
        T = _coconut.typing  #8 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #8 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #8 (line in Coconut source)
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
from prelude.Data.Time.Clock import DiffTime  #20 (line in Coconut source)
from prelude.Data.Time.Clock import UTCTime  #20 (line in Coconut source)
from prelude.Data.Time.Clock import addUTCTime  #20 (line in Coconut source)
from prelude.Data.Time.Clock import secondsToDiffTime  #20 (line in Coconut source)
from prelude.System.Cron.Types import CronField  #21 (line in Coconut source)
from prelude.System.Cron.Types import CronSchedule  #21 (line in Coconut source)
from prelude.System.Cron.Types import DaysOfMonth  #21 (line in Coconut source)
from prelude.System.Cron.Types import DaysOfWeek  #21 (line in Coconut source)
from prelude.System.Cron.Types import Field  #21 (line in Coconut source)
from prelude.System.Cron.Types import ListField  #21 (line in Coconut source)
from prelude.System.Cron.Types import RangeField  #21 (line in Coconut source)
from prelude.System.Cron.Types import SpecificField  #21 (line in Coconut source)
from prelude.System.Cron.Types import Star  #21 (line in Coconut source)
from prelude.System.Cron.Types import StepField  #21 (line in Coconut source)


class _Expanded(_coconut.NamedTuple("_Expanded", [("minutes", 'T.List[int]'), ("hours", 'T.List[int]'), ("days", 'T.List[int]'), ("months", 'T.List[int]'), ("weekdays", 'T.List[int]')])):  #35 (line in Coconut source)
    """The numbers that each part of a schedule matches, in order."""  #42 (line in Coconut source)


    __slots__ = ()  #35 (line in Coconut source)
    _coconut_is_data = True  #35 (line in Coconut source)
    __match_args__ = ('minutes', 'hours', 'days', 'months', 'weekdays')  #35 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #35 (line in Coconut source)
    def __eq__(self, other):  #35 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #35 (line in Coconut source)
    def __hash__(self):  #35 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #35 (line in Coconut source)
    if not TYPE_CHECKING:  #35 (line in Coconut source)
        minutes: T.List[int]  #35 (line in Coconut source)
        hours: T.List[int]  #35 (line in Coconut source)
        days: T.List[int]  #35 (line in Coconut source)
        months: T.List[int]  #35 (line in Coconut source)
        weekdays: T.List[int]  #35 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #35 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #35 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #35 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #35 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #35 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (minutes, hours, days, months, weekdays,) = _coconut.data_field_getters(5)  #35 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #35 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('minutes', 'hours', 'days', 'months', 'weekdays'))  #35 (line in Coconut source)

if TYPE_CHECKING:  #45 (line in Coconut source)
    @_coconut_tco  #45 (line in Coconut source)
    def _expandField(least: int, most: int, field: T.Any) -> _coconut.typing.Iterable[int]:  #45 (line in Coconut source)
        """What a field matches, of the numbers from least to most."""  #45 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #45 (line in Coconut source)
            if _coconut.isinstance(field, _coconut.unhandled_data_type(Star, 0)[0] or Star) or _coconut.isinstance(field, _coconut.unhandled_data_type(SpecificField, 1)[0] or SpecificField) or _coconut.isinstance(field, _coconut.unhandled_data_type(RangeField, 2)[0] or RangeField) or _coconut.isinstance(field, _coconut.unhandled_data_type(Field, 1)[0] or Field) or _coconut.isinstance(field, _coconut.unhandled_data_type(ListField, 1)[0] or ListField):  #45 (line in Coconut source)
                pass  #45 (line in Coconut source)
            elif _coconut.isinstance(field, _coconut.unhandled_data_type(StepField, 2)[0] or StepField):  #45 (line in Coconut source)
                _coconut.match_unhandled(field)  #45 (line in Coconut source)
                _coconut_exhaustiveness_field_0 = _coconut.data_fields_tuple(_coconut.fields_of(StepField)(field))[0]  #45 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.unhandled_data_type(Star, 0)[0] or Star) or _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.unhandled_data_type(SpecificField, 1)[0] or SpecificField) or _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.unhandled_data_type(RangeField, 2)[0] or RangeField):  #45 (line in Coconut source)
                    pass  #45 (line in Coconut source)
                else:  #45 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_exhaustiveness_field_0)  #45 (line in Coconut source)
            else:  #45 (line in Coconut source)
                _coconut.match_must_be_total(field)  #45 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, Star, 'Star', 0)  # type: _coconut_matched_fields  #48 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, SpecificField, 'SpecificField', 1)  # type: _coconut_matched_fields  #49 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, RangeField, 'RangeField', 2)  # type: _coconut_matched_fields  #50 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, Field, 'Field', 1)  # type: _coconut_matched_fields  #51 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, ListField, 'ListField', 1)  # type: _coconut_matched_fields  #52 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, StepField, 'StepField', 2)  # type: _coconut_matched_fields  #57 (line in Coconut source)
        _coconut_case_fields_6 = _coconut_match_fields(None, Star, 'Star', 0)  # type: _coconut_matched_fields  #57 (line in Coconut source)
        _coconut_case_fields_7 = _coconut_match_fields(None, StepField, 'StepField', 2)  # type: _coconut_matched_fields  #58 (line in Coconut source)
        _coconut_case_fields_8 = _coconut_match_fields(None, SpecificField, 'SpecificField', 1)  # type: _coconut_matched_fields  #58 (line in Coconut source)
        _coconut_case_fields_9 = _coconut_match_fields(None, StepField, 'StepField', 2)  # type: _coconut_matched_fields  #59 (line in Coconut source)
        _coconut_case_fields_10 = _coconut_match_fields(None, RangeField, 'RangeField', 2)  # type: _coconut_matched_fields  #59 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Star, _coconut.typing.cast(Star, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #48 (line in Coconut source)
        if _coconut.is_instance(field, _coconut_case_instance_0):  #48 (line in Coconut source)
            return range(least, most + 1)  #48 (line in Coconut source)
        if _coconut.isinstance(field, SpecificField):  #49 (line in Coconut source)
            _coconut_case_n_0 = _coconut.data_fields_tuple(_coconut.fields_of(SpecificField)(field))[0]  #49 (line in Coconut source)
            return (_coconut_case_n_0,)  #49 (line in Coconut source)
        if _coconut.isinstance(field, RangeField):  #50 (line in Coconut source)
            _coconut_case_begin_0 = _coconut.data_fields_tuple(_coconut.fields_of(RangeField)(field))[0]  #50 (line in Coconut source)
            _coconut_case_end_0 = _coconut.data_fields_tuple(_coconut.fields_of(RangeField)(field))[1]  #50 (line in Coconut source)
            return range(_coconut_case_begin_0, _coconut_case_end_0 + 1)  #50 (line in Coconut source)
        if _coconut.isinstance(field, Field):  #51 (line in Coconut source)
            f = _coconut.data_fields_tuple(_coconut.fields_of(Field)(field))[0]  #51 (line in Coconut source)
            return _expandField(least, most, f)  #51 (line in Coconut source)
        if _coconut.isinstance(field, ListField):  #52 (line in Coconut source)
            fs = _coconut.data_fields_tuple(_coconut.fields_of(ListField)(field))[0]  #52 (line in Coconut source)
            return ((flatten)(  #55 (line in Coconut source)
                (map)(_coconut_partial(_expandField, least, most),  #54 (line in Coconut source)
                toList(fs))))  #53 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(Star, _coconut.typing.cast(Star, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #57 (line in Coconut source)
        if _coconut.isinstance(field, StepField) and _coconut.bool():  #57 (line in Coconut source)
            _coconut_case_item_0 = _coconut.data_fields_tuple(_coconut.fields_of(StepField)(field))[0]  #57 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_0, _coconut_case_instance_1)  #57 (line in Coconut source)
            _coconut_case_step_0 = _coconut.data_fields_tuple(_coconut.fields_of(StepField)(field))[1]  #57 (line in Coconut source)
            return range(least, most + 1, _coconut_case_step_0)  #57 (line in Coconut source)
        if _coconut.isinstance(field, StepField) and _coconut.bool():  #58 (line in Coconut source)
            _coconut_case_item_1 = _coconut.data_fields_tuple(_coconut.fields_of(StepField)(field))[0]  #58 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, SpecificField)  #58 (line in Coconut source)
            _coconut_case_n_1 = _coconut.data_fields_tuple(_coconut.fields_of(SpecificField)(_coconut_case_item_1))[0]  #58 (line in Coconut source)
            _coconut_case_step_1 = _coconut.data_fields_tuple(_coconut.fields_of(StepField)(field))[1]  #58 (line in Coconut source)
            return range(_coconut_case_n_1, most + 1, _coconut_case_step_1)  #58 (line in Coconut source)
        if _coconut.isinstance(field, StepField) and _coconut.bool():  #62 (line in Coconut source)
            _coconut_case_item_2 = _coconut.data_fields_tuple(_coconut.fields_of(StepField)(field))[0]  #62 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_2, RangeField)  #62 (line in Coconut source)
            _coconut_case_begin_1 = _coconut.data_fields_tuple(_coconut.fields_of(RangeField)(_coconut_case_item_2))[0]  #62 (line in Coconut source)
            _coconut_case_end_1 = _coconut.data_fields_tuple(_coconut.fields_of(RangeField)(_coconut_case_item_2))[1]  #62 (line in Coconut source)
            _coconut_case_step_2 = _coconut.data_fields_tuple(_coconut.fields_of(StepField)(field))[1]  #62 (line in Coconut source)
            return range(_coconut_case_begin_1, min(_coconut_case_end_1, most) + 1, _coconut_case_step_2)  #63 (line in Coconut source)


        raise _coconut.NotImplementedError  #45 (line in Coconut source)
else:  #45 (line in Coconut source)
    @_coconut_tco  #45 (line in Coconut source)
    @_coconut_match_params('3 least, most, field', {"least": 'int', "most": 'int', "field": 'T.Any', "return": '_coconut.typing.Iterable[int]'})  #45 (line in Coconut source)
    def _expandField(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #45 (line in Coconut source)
        """What a field matches, of the numbers from least to most."""  #45 (line in Coconut source)
        while True:  #45 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #45 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #45 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #45 (line in Coconut source)
            if not TYPE_CHECKING:  #45 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_sentinel  #45 (line in Coconut source)
            if not _coconut_match_check_0:  #48 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("least" not in _coconut_match_kwargs) and ("most" not in _coconut_match_kwargs):  #48 (line in Coconut source)
                    _coconut_match_set_name_least = _coconut_match_args[0]  #48 (line in Coconut source)
                    _coconut_match_set_name_most = _coconut_match_args[1]  #48 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[2]  #48 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_1, Star if TYPE_CHECKING or _coconut_type(Star) is _coconut_type else _coconut_checkable(Star)):  #48 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut_match_fields(_coconut_match_temp_1, Star, 'Star', 0)  # type: _coconut_matched_fields  #48 (line in Coconut source)
                        if _coconut_match_temp_2 is not None:  #48 (line in Coconut source)
                            if not _coconut_match_kwargs:  #48 (line in Coconut source)
                                _coconut_match_check_0 = True  #48 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_2 is None:  #48 (line in Coconut source)
                            _coconut_match_check_0 = None  #48 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_1, Star, 'Star', 0, ())  #48 (line in Coconut source)
                if _coconut_match_check_0:  #48 (line in Coconut source)
                    least = _coconut_match_set_name_least  #48 (line in Coconut source)
                    most = _coconut_match_set_name_most  #48 (line in Coconut source)

                    return range(least, most + 1)  #48 (line in Coconut source)

            if not _coconut_match_check_0:  #49 (line in Coconut source)
                if _coconut_match_args_len == 3:  #49 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[2]  #49 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_3, SpecificField if TYPE_CHECKING or _coconut_type(SpecificField) is _coconut_type else _coconut_checkable(SpecificField)):  #49 (line in Coconut source)
                        _coconut_match_temp_4 = _coconut_match_fields(_coconut_match_temp_3, SpecificField, 'SpecificField', 1)  # type: _coconut_matched_fields  #49 (line in Coconut source)
                        if _coconut_match_temp_4 is not None:  #49 (line in Coconut source)
                            _coconut_match_set_name_n = _coconut_match_temp_4[0]  #49 (line in Coconut source)
                            if not _coconut_match_kwargs:  #49 (line in Coconut source)
                                _coconut_match_check_0 = True  #49 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_4 is None:  #49 (line in Coconut source)
                            _coconut_match_check_0 = None  #49 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_3, SpecificField, 'SpecificField', 1, ())  #49 (line in Coconut source)
                if _coconut_match_check_0:  #49 (line in Coconut source)
                    n = _coconut_match_set_name_n  #49 (line in Coconut source)

                    return (n,)  #49 (line in Coconut source)

            if not _coconut_match_check_0:  #50 (line in Coconut source)
                if _coconut_match_args_len == 3:  #50 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[2]  #50 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_5, RangeField if TYPE_CHECKING or _coconut_type(RangeField) is _coconut_type else _coconut_checkable(RangeField)):  #50 (line in Coconut source)
                        _coconut_match_temp_6 = _coconut_match_fields(_coconut_match_temp_5, RangeField, 'RangeField', 2)  # type: _coconut_matched_fields  #50 (line in Coconut source)
                        if _coconut_match_temp_6 is not None:  #50 (line in Coconut source)
                            _coconut_match_set_name_begin = _coconut_match_temp_6[0]  #50 (line in Coconut source)
                            _coconut_match_set_name_end = _coconut_match_temp_6[1]  #50 (line in Coconut source)
                            if not _coconut_match_kwargs:  #50 (line in Coconut source)
                                _coconut_match_check_0 = True  #50 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_6 is None:  #50 (line in Coconut source)
                            _coconut_match_check_0 = None  #50 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_5, RangeField, 'RangeField', 2, ())  #50 (line in Coconut source)
                if _coconut_match_check_0:  #50 (line in Coconut source)
                    begin = _coconut_match_set_name_begin  #50 (line in Coconut source)
                    end = _coconut_match_set_name_end  #50 (line in Coconut source)

                    return range(begin, end + 1)  #50 (line in Coconut source)

            if not _coconut_match_check_0:  #51 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("least" not in _coconut_match_kwargs) and ("most" not in _coconut_match_kwargs):  #51 (line in Coconut source)
                    _coconut_match_set_name_least = _coconut_match_args[0]  #51 (line in Coconut source)
                    _coconut_match_set_name_most = _coconut_match_args[1]  #51 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[2]  #51 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_7, Field if TYPE_CHECKING or _coconut_type(Field) is _coconut_type else _coconut_checkable(Field)):  #51 (line in Coconut source)
                        _coconut_match_temp_8 = _coconut_match_fields(_coconut_match_temp_7, Field, 'Field', 1)  # type: _coconut_matched_fields  #51 (line in Coconut source)
                        if _coconut_match_temp_8 is not None:  #51 (line in Coconut source)
                            _coconut_match_set_name_f = _coconut_match_temp_8[0]  #51 (line in Coconut source)
                            if not _coconut_match_kwargs:  #51 (line in Coconut source)
                                _coconut_match_check_0 = True  #51 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_8 is None:  #51 (line in Coconut source)
                            _coconut_match_check_0 = None  #51 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_7, Field, 'Field', 1, ())  #51 (line in Coconut source)
                if _coconut_match_check_0:  #51 (line in Coconut source)
                    least = _coconut_match_set_name_least  #51 (line in Coconut source)
                    most = _coconut_match_set_name_most  #51 (line in Coconut source)
                    f = _coconut_match_set_name_f  #51 (line in Coconut source)

                    try:  #51 (line in Coconut source)
                        _coconut_tre_check_0 = _expandField is _coconut_recursive_func_0  #51 (line in Coconut source)
                    except _coconut.NameError:  #51 (line in Coconut source)
                        _coconut_tre_check_0 = False  #51 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #51 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = (least, most, f,), {}  #51 (line in Coconut source)
                        continue  #51 (line in Coconut source)
                    else:  #51 (line in Coconut source)
                        return _coconut_tail_call_of(_expandField)(least, most, f)  #51 (line in Coconut source)


            if not _coconut_match_check_0:  #52 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("least" not in _coconut_match_kwargs) and ("most" not in _coconut_match_kwargs):  #52 (line in Coconut source)
                    _coconut_match_set_name_least = _coconut_match_args[0]  #52 (line in Coconut source)
                    _coconut_match_set_name_most = _coconut_match_args[1]  #52 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_args[2]  #52 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_9, ListField if TYPE_CHECKING or _coconut_type(ListField) is _coconut_type else _coconut_checkable(ListField)):  #52 (line in Coconut source)
                        _coconut_match_temp_10 = _coconut_match_fields(_coconut_match_temp_9, ListField, 'ListField', 1)  # type: _coconut_matched_fields  #52 (line in Coconut source)
                        if _coconut_match_temp_10 is not None:  #52 (line in Coconut source)
                            _coconut_match_set_name_fs = _coconut_match_temp_10[0]  #52 (line in Coconut source)
                            if not _coconut_match_kwargs:  #52 (line in Coconut source)
                                _coconut_match_check_0 = True  #52 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_10 is None:  #52 (line in Coconut source)
                            _coconut_match_check_0 = None  #52 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_9, ListField, 'ListField', 1, ())  #52 (line in Coconut source)
                if _coconut_match_check_0:  #52 (line in Coconut source)
                    least = _coconut_match_set_name_least  #52 (line in Coconut source)
                    most = _coconut_match_set_name_most  #52 (line in Coconut source)
                    fs = _coconut_match_set_name_fs  #52 (line in Coconut source)

                    return ((flatten)(  #55 (line in Coconut source)
                        (map)(_coconut_partial(_expandField, least, most),  #54 (line in Coconut source)
                        toList(fs))))  #53 (line in Coconut source)

            if not _coconut_match_check_0:  #57 (line in Coconut source)
                if not TYPE_CHECKING:  #57 (line in Coconut source)
                    _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[2], StepField if TYPE_CHECKING or _coconut_type(StepField) is _coconut_type else _coconut_checkable(StepField))) if _coconut_match_args_len == 3 else False  #57 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_0:  #57 (line in Coconut source)
                    if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("least" not in _coconut_match_kwargs) and ("most" not in _coconut_match_kwargs):  #57 (line in Coconut source)
                        _coconut_match_set_name_least = _coconut_match_args[0]  #57 (line in Coconut source)
                        _coconut_match_set_name_most = _coconut_match_args[1]  #57 (line in Coconut source)
                        _coconut_match_temp_11 = _coconut_match_args[2]  #57 (line in Coconut source)
                        if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_11, StepField if TYPE_CHECKING or _coconut_type(StepField) is _coconut_type else _coconut_checkable(StepField))):  #57 (line in Coconut source)
                            _coconut_match_temp_0 = _coconut_match_fields(_coconut_match_temp_11, StepField, 'StepField', 2)  # type: _coconut_matched_fields  #57 (line in Coconut source)
                            if _coconut_match_temp_0 is not None:  #57 (line in Coconut source)
                                _coconut_match_temp_12 = _coconut_match_temp_0[0]  #57 (line in Coconut source)
                                _coconut_match_set_name_step = _coconut_match_temp_0[1]  #57 (line in Coconut source)
                                if _coconut.isinstance(_coconut_match_temp_12, Star if TYPE_CHECKING or _coconut_type(Star) is _coconut_type else _coconut_checkable(Star)):  #57 (line in Coconut source)
                                    _coconut_match_temp_13 = _coconut_match_fields(_coconut_match_temp_12, Star, 'Star', 0)  # type: _coconut_matched_fields  #57 (line in Coconut source)
                                    if _coconut_match_temp_13 is not None:  #57 (line in Coconut source)
                                        if not _coconut_match_kwargs:  #57 (line in Coconut source)
                                            _coconut_match_check_0 = True  #57 (line in Coconut source)
                                    elif not TYPE_CHECKING and _coconut_match_temp_13 is None:  #57 (line in Coconut source)
                                        _coconut_match_check_0 = None  #57 (line in Coconut source)
                                        _coconut_match_left_out_0 = (_coconut_match_temp_12, Star, 'Star', 0, ())  #57 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_0 is None:  #57 (line in Coconut source)
                                _coconut_match_check_0 = None  #57 (line in Coconut source)
                                _coconut_match_left_out_0 = (_coconut_match_temp_11, StepField, 'StepField', 2, ())  #57 (line in Coconut source)
                    if _coconut_match_check_0:  #57 (line in Coconut source)
                        least = _coconut_match_set_name_least  #57 (line in Coconut source)
                        most = _coconut_match_set_name_most  #57 (line in Coconut source)
                        step = _coconut_match_set_name_step  #57 (line in Coconut source)

                        return range(least, most + 1, step)  #57 (line in Coconut source)

            if not _coconut_match_check_0:  #58 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_0:  #58 (line in Coconut source)
                    if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("most" not in _coconut_match_kwargs):  #58 (line in Coconut source)
                        _coconut_match_set_name_most = _coconut_match_args[1]  #58 (line in Coconut source)
                        _coconut_match_temp_14 = _coconut_match_args[2]  #58 (line in Coconut source)
                        if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_14, StepField if TYPE_CHECKING or _coconut_type(StepField) is _coconut_type else _coconut_checkable(StepField))):  #58 (line in Coconut source)
                            _coconut_match_temp_15 = _coconut_match_fields(_coconut_match_temp_14, StepField, 'StepField', 2) if TYPE_CHECKING or _coconut_match_temp_0 is not _coconut_match_temp_14 else _coconut_match_temp_14  # type: _coconut_matched_fields  #58 (line in Coconut source)
                            if _coconut_match_temp_15 is not None:  #58 (line in Coconut source)
                                _coconut_match_temp_16 = _coconut_match_temp_15[0]  #58 (line in Coconut source)
                                _coconut_match_set_name_step = _coconut_match_temp_15[1]  #58 (line in Coconut source)
                                if _coconut.isinstance(_coconut_match_temp_16, SpecificField if TYPE_CHECKING or _coconut_type(SpecificField) is _coconut_type else _coconut_checkable(SpecificField)):  #58 (line in Coconut source)
                                    _coconut_match_temp_17 = _coconut_match_fields(_coconut_match_temp_16, SpecificField, 'SpecificField', 1)  # type: _coconut_matched_fields  #58 (line in Coconut source)
                                    if _coconut_match_temp_17 is not None:  #58 (line in Coconut source)
                                        _coconut_match_set_name_n = _coconut_match_temp_17[0]  #58 (line in Coconut source)
                                        if not _coconut_match_kwargs:  #58 (line in Coconut source)
                                            _coconut_match_check_0 = True  #58 (line in Coconut source)
                                    elif not TYPE_CHECKING and _coconut_match_temp_17 is None:  #58 (line in Coconut source)
                                        _coconut_match_check_0 = None  #58 (line in Coconut source)
                                        _coconut_match_left_out_0 = (_coconut_match_temp_16, SpecificField, 'SpecificField', 1, ())  #58 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_15 is None:  #58 (line in Coconut source)
                                _coconut_match_check_0 = None  #58 (line in Coconut source)
                                _coconut_match_left_out_0 = (_coconut_match_temp_14, StepField, 'StepField', 2, ())  #58 (line in Coconut source)
                    if _coconut_match_check_0:  #58 (line in Coconut source)
                        most = _coconut_match_set_name_most  #58 (line in Coconut source)
                        n = _coconut_match_set_name_n  #58 (line in Coconut source)
                        step = _coconut_match_set_name_step  #58 (line in Coconut source)

                        return range(n, most + 1, step)  #58 (line in Coconut source)

            if not _coconut_match_check_0:  #59 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_0:  #59 (line in Coconut source)
                    if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("most" not in _coconut_match_kwargs):  #59 (line in Coconut source)
                        _coconut_match_set_name_most = _coconut_match_args[1]  #59 (line in Coconut source)
                        _coconut_match_temp_18 = _coconut_match_args[2]  #59 (line in Coconut source)
                        if (not TYPE_CHECKING or  #59 (line in Coconut source)
                            _coconut.isinstance(_coconut_match_temp_18,  #61 (line in Coconut source)
                            StepField if TYPE_CHECKING or _coconut_type(StepField) is _coconut_type else _coconut_checkable(StepField))):  #62 (line in Coconut source)
                            _coconut_match_temp_19 = _coconut_match_fields(_coconut_match_temp_18, StepField, 'StepField', 2) if TYPE_CHECKING or _coconut_match_temp_0 is not _coconut_match_temp_18 else _coconut_match_temp_18  # type: _coconut_matched_fields  #59 (line in Coconut source)
                            if _coconut_match_temp_19 is not None:  #59 (line in Coconut source)
                                _coconut_match_temp_20 = _coconut_match_temp_19[0]  #59 (line in Coconut source)
                                _coconut_match_set_name_step = _coconut_match_temp_19[1]  #59 (line in Coconut source)
                                if _coconut.isinstance(_coconut_match_temp_20, RangeField if TYPE_CHECKING or _coconut_type(RangeField) is _coconut_type else _coconut_checkable(RangeField)):  #59 (line in Coconut source)
                                    _coconut_match_temp_21 = _coconut_match_fields(_coconut_match_temp_20, RangeField, 'RangeField', 2)  # type: _coconut_matched_fields  #59 (line in Coconut source)
                                    if _coconut_match_temp_21 is not None:  #59 (line in Coconut source)
                                        _coconut_match_set_name_begin = _coconut_match_temp_21[0]  #59 (line in Coconut source)
                                        _coconut_match_set_name_end = _coconut_match_temp_21[1]  #59 (line in Coconut source)
                                        if not _coconut_match_kwargs:  #59 (line in Coconut source)
                                            _coconut_match_check_0 = True  #59 (line in Coconut source)
                                    elif not TYPE_CHECKING and _coconut_match_temp_21 is None:  #59 (line in Coconut source)
                                        _coconut_match_check_0 = None  #59 (line in Coconut source)
                                        _coconut_match_left_out_0 = (_coconut_match_temp_20, RangeField, 'RangeField', 2, ())  #59 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_19 is None:  #59 (line in Coconut source)
                                _coconut_match_check_0 = None  #59 (line in Coconut source)
                                _coconut_match_left_out_0 = (_coconut_match_temp_18, StepField, 'StepField', 2, ())  #59 (line in Coconut source)
                    if _coconut_match_check_0:  #59 (line in Coconut source)
                        most = _coconut_match_set_name_most  #59 (line in Coconut source)
                        begin = _coconut_match_set_name_begin  #59 (line in Coconut source)
                        end = _coconut_match_set_name_end  #59 (line in Coconut source)
                        step = _coconut_match_set_name_step  #59 (line in Coconut source)

                        return range(begin, min(end, most) + 1, step)  #63 (line in Coconut source)



            if not _coconut_match_check_0:  #45 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _expandField', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #45 (line in Coconut source)
            return None  #45 (line in Coconut source)

    _coconut_recursive_func_0 = _expandField  #45 (line in Coconut source)



def _expand(cs: CronSchedule) -> _Expanded:  #66 (line in Coconut source)
    _coconut_where_numbers_0 = lambda least, most, field: sorted(set(_expandField(least, most, field)))  #73 (line in Coconut source)


    return _Expanded(  #66 (line in Coconut source)
        _coconut_where_numbers_0(0, 59, cs.minute.minuteSpec),  #67 (line in Coconut source)
        _coconut_where_numbers_0(0, 23, cs.hour.hourSpec),  #68 (line in Coconut source)
        _coconut_where_numbers_0(1, 31, cs.dayOfMonth.dayOfMonthSpec),  #69 (line in Coconut source)
        _coconut_where_numbers_0(1, 12, cs.month.monthSpec),  #70 (line in Coconut source)
        sorted({n % 7 for n in _expandField(0, 7, cs.dayOfWeek.dayOfWeekSpec)}))  #71 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_expand)  #66 (line in Coconut source)


if TYPE_CHECKING:  #76 (line in Coconut source)
    def restricted(field: CronField) -> bool:  #76 (line in Coconut source)
        """
    restricted :: CronField -> Bool
    -- whether a field isn't just a star
    """  #76 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #76 (line in Coconut source)
            if _coconut.isinstance(field, _coconut.unhandled_data_type(Field, 1)[0] or Field) or _coconut.isinstance(field, _coconut.unhandled_data_type(ListField, 1)[0] or ListField) or _coconut.isinstance(field, _coconut.unhandled_data_type(StepField, 2)[0] or StepField):  #76 (line in Coconut source)
                pass  #76 (line in Coconut source)
            else:  #76 (line in Coconut source)
                _coconut.match_must_be_total(field)  #76 (line in Coconut source)
        _coconut_case_fields_11 = _coconut_match_fields(None, Field, 'Field', 1)  # type: _coconut_matched_fields  #82 (line in Coconut source)
        _coconut_case_fields_12 = _coconut_match_fields(None, ListField, 'ListField', 1)  # type: _coconut_matched_fields  #83 (line in Coconut source)
        _coconut_case_fields_13 = _coconut_match_fields(None, StepField, 'StepField', 2)  # type: _coconut_matched_fields  #84 (line in Coconut source)
        if _coconut.isinstance(field, Field):  #82 (line in Coconut source)
            _coconut_case_f_0 = _coconut.data_fields_tuple(_coconut.fields_of(Field)(field))[0]  #82 (line in Coconut source)
            return _coconut_case_f_0 != Star()  #82 (line in Coconut source)
        if _coconut.isinstance(field, ListField):  #83 (line in Coconut source)
            fs = _coconut.data_fields_tuple(_coconut.fields_of(ListField)(field))[0]  #83 (line in Coconut source)
            return Star() not in toList(fs)  #83 (line in Coconut source)
        if _coconut.isinstance(field, StepField):  #84 (line in Coconut source)
            _coconut_case_f_1 = _coconut.data_fields_tuple(_coconut.fields_of(StepField)(field))[0]  #84 (line in Coconut source)
            step = _coconut.data_fields_tuple(_coconut.fields_of(StepField)(field))[1]  #84 (line in Coconut source)
            return (_coconut_case_f_1, step) != (Star(), 1)  #84 (line in Coconut source)


        raise _coconut.NotImplementedError  #76 (line in Coconut source)
else:  #76 (line in Coconut source)
    @_coconut_match_params('1 field', {"field": 'CronField', "return": 'bool'})  #76 (line in Coconut source)
    def restricted(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #76 (line in Coconut source)
        """
    restricted :: CronField -> Bool
    -- whether a field isn't just a star
    """  #76 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #76 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #76 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #76 (line in Coconut source)
        if not _coconut_match_check_1:  #82 (line in Coconut source)
            if _coconut_match_args_len == 1:  #82 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[0]  #82 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_22, Field if TYPE_CHECKING or _coconut_type(Field) is _coconut_type else _coconut_checkable(Field)):  #82 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_fields(_coconut_match_temp_22, Field, 'Field', 1)  # type: _coconut_matched_fields  #82 (line in Coconut source)
                    if _coconut_match_temp_23 is not None:  #82 (line in Coconut source)
                        _coconut_match_set_name_f = _coconut_match_temp_23[0]  #82 (line in Coconut source)
                        if not _coconut_match_kwargs:  #82 (line in Coconut source)
                            _coconut_match_check_1 = True  #82 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_23 is None:  #82 (line in Coconut source)
                        _coconut_match_check_1 = None  #82 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_22, Field, 'Field', 1, ())  #82 (line in Coconut source)
            if _coconut_match_check_1:  #82 (line in Coconut source)
                f = _coconut_match_set_name_f  #82 (line in Coconut source)

                return f != Star()  #82 (line in Coconut source)

        if not _coconut_match_check_1:  #83 (line in Coconut source)
            if _coconut_match_args_len == 1:  #83 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[0]  #83 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_24, ListField if TYPE_CHECKING or _coconut_type(ListField) is _coconut_type else _coconut_checkable(ListField)):  #83 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_fields(_coconut_match_temp_24, ListField, 'ListField', 1)  # type: _coconut_matched_fields  #83 (line in Coconut source)
                    if _coconut_match_temp_25 is not None:  #83 (line in Coconut source)
                        _coconut_match_set_name_fs = _coconut_match_temp_25[0]  #83 (line in Coconut source)
                        if not _coconut_match_kwargs:  #83 (line in Coconut source)
                            _coconut_match_check_1 = True  #83 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_25 is None:  #83 (line in Coconut source)
                        _coconut_match_check_1 = None  #83 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_24, ListField, 'ListField', 1, ())  #83 (line in Coconut source)
            if _coconut_match_check_1:  #83 (line in Coconut source)
                fs = _coconut_match_set_name_fs  #83 (line in Coconut source)

                return Star() not in toList(fs)  #83 (line in Coconut source)

        if not _coconut_match_check_1:  #84 (line in Coconut source)
            if _coconut_match_args_len == 1:  #84 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[0]  #84 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_26, StepField if TYPE_CHECKING or _coconut_type(StepField) is _coconut_type else _coconut_checkable(StepField)):  #84 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_fields(_coconut_match_temp_26, StepField, 'StepField', 2)  # type: _coconut_matched_fields  #84 (line in Coconut source)
                    if _coconut_match_temp_27 is not None:  #84 (line in Coconut source)
                        _coconut_match_set_name_f = _coconut_match_temp_27[0]  #84 (line in Coconut source)
                        _coconut_match_set_name_step = _coconut_match_temp_27[1]  #84 (line in Coconut source)
                        if not _coconut_match_kwargs:  #84 (line in Coconut source)
                            _coconut_match_check_1 = True  #84 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_27 is None:  #84 (line in Coconut source)
                        _coconut_match_check_1 = None  #84 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_26, StepField, 'StepField', 2, ())  #84 (line in Coconut source)
            if _coconut_match_check_1:  #84 (line in Coconut source)
                f = _coconut_match_set_name_f  #84 (line in Coconut source)
                step = _coconut_match_set_name_step  #84 (line in Coconut source)

                return (f, step) != (Star(), 1)  #84 (line in Coconut source)



        if not _coconut_match_check_1:  #76 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def restricted', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_1)  #76 (line in Coconut source)




@_coconut_tco  #87 (line in Coconut source)
def _eitherDay(cs: CronSchedule) -> bool:  #87 (line in Coconut source)
    """Whether it's enough for either the day of the month or the day of the week to match."""  #88 (line in Coconut source)
    if TYPE_CHECKING:  #89 (line in Coconut source)
        return restricted(cs.dayOfMonth.dayOfMonthSpec) and restricted(cs.dayOfWeek.dayOfWeekSpec)  #89 (line in Coconut source)
    else:  #89 (line in Coconut source)
        _coconut_tail_operand_0 = restricted(cs.dayOfMonth.dayOfMonthSpec)  #89 (line in Coconut source)
        if not _coconut_tail_operand_0:  #89 (line in Coconut source)
            return _coconut_tail_operand_0  #89 (line in Coconut source)
        return _coconut_tail_call_of(restricted)(cs.dayOfWeek.dayOfWeekSpec)  #89 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_eitherDay)  #87 (line in Coconut source)


def _weekday(day: Day) -> int:  #92 (line in Coconut source)
    """The day of the week, from 0 for Sunday."""  #93 (line in Coconut source)
    return (day.toModifiedJulianDay + 3) % 7  #94 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_weekday)  #92 (line in Coconut source)


@_coconut_tco  #97 (line in Coconut source)
def _clock(t: datetime) -> UTCTime:  #97 (line in Coconut source)
    """What a clock shows, as if it were in UTC."""  #98 (line in Coconut source)
    return _coconut_tail_call_of(UTCTime)(  #99 (line in Coconut source)
        fromGregorian(t.year, t.month, t.day),  #100 (line in Coconut source)
        secondsToDiffTime(t.hour * 3600 + t.minute * 60 + t.second) + DiffTime(  #101 (line in Coconut source)
            t.microsecond * 10**6))  #102 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_clock)  #97 (line in Coconut source)


if TYPE_CHECKING:  #107 (line in Coconut source)
    @_coconut_tco  #107 (line in Coconut source)
    def scheduleMatches(cs: CronSchedule, t: _coconut.typing.Union[UTCTime, datetime]) -> bool:  #107 (line in Coconut source)
        """
    scheduleMatches :: CronSchedule -> UTCTime -> Bool
    -- whether something with this schedule runs in this minute
    """  #107 (line in Coconut source)

        _coconut_case_fields_14 = _coconut_match_fields(None, UTCTime, 'UTCTime', 2)  # type: _coconut_matched_fields  #114 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(datetime, _coconut.typing.cast(datetime, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #113 (line in Coconut source)
        if _coconut.is_instance(t, _coconut_case_instance_2):  #113 (line in Coconut source)
            _coconut_case_t_0 = t  #113 (line in Coconut source)
            return scheduleMatches(cs, _clock(_coconut_case_t_0))  #113 (line in Coconut source)
        if _coconut.isinstance(t, UTCTime):  #114 (line in Coconut source)
            day = _coconut.data_fields_tuple(_coconut.fields_of(UTCTime)(t))[0]  #114 (line in Coconut source)
            time = _coconut.data_fields_tuple(_coconut.fields_of(UTCTime)(t))[1]  #114 (line in Coconut source)
            minutes, hours, days, months, weekdays = _expand(cs)  #115 (line in Coconut source)
            _, month, day_of_month = toGregorian(day)  #116 (line in Coconut source)
            hour, minute = divmod(int(time.seconds() // 60), 60)  #117 (line in Coconut source)
            matches = (day_of_month in days, _weekday(day) in weekdays)  #118 (line in Coconut source)
            return (  #119 (line in Coconut source)
                minute in minutes and hour in hours and month in months  #120 (line in Coconut source)
                and (any(matches) if _eitherDay(cs) else all(matches)))  #121 (line in Coconut source)


        raise _coconut.NotImplementedError  #107 (line in Coconut source)
else:  #107 (line in Coconut source)
    @_coconut_tco  #107 (line in Coconut source)
    @_coconut_match_params('0 cs, t', {"cs": 'CronSchedule', "t": '_coconut.typing.Union[UTCTime, datetime]', "return": 'bool'})  #107 (line in Coconut source)
    def scheduleMatches(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #107 (line in Coconut source)
        """
    scheduleMatches :: CronSchedule -> UTCTime -> Bool
    -- whether something with this schedule runs in this minute
    """  #107 (line in Coconut source)
        while True:  #107 (line in Coconut source)

            _coconut_match_check_2 = False  # type: _coconut.bool  #107 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #107 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #107 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #107 (line in Coconut source)
            if not _coconut_match_check_2:  #113 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #113 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("cs" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("t" in _coconut_match_kwargs)):  #113 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("cs")  #113 (line in Coconut source)
                    _coconut_match_temp_29 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("t")  #113 (line in Coconut source)
                    _coconut_match_set_name_cs = _coconut_match_temp_28  #113 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_29, datetime):  #113 (line in Coconut source)
                        _coconut_match_set_name_t = _coconut_match_temp_29  #113 (line in Coconut source)
                        if not _coconut_match_kwargs:  #113 (line in Coconut source)
                            _coconut_match_check_2 = True  #113 (line in Coconut source)
                if _coconut_match_check_2:  #113 (line in Coconut source)
                    cs = _coconut_match_set_name_cs  #113 (line in Coconut source)
                    t = _coconut_match_set_name_t  #113 (line in Coconut source)

                    try:  #113 (line in Coconut source)
                        _coconut_tre_check_0 = scheduleMatches is _coconut_recursive_func_1  #113 (line in Coconut source)
                    except _coconut.NameError:  #113 (line in Coconut source)
                        _coconut_tre_check_0 = False  #113 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #113 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = (cs, _clock(t),), {}  #113 (line in Coconut source)
                        continue  #113 (line in Coconut source)
                    else:  #113 (line in Coconut source)
                        return _coconut_tail_call_of(scheduleMatches)(cs, _clock(t))  #113 (line in Coconut source)


            if not _coconut_match_check_2:  #114 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #114 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("cs" not in _coconut_match_kwargs):  #114 (line in Coconut source)
                    _coconut_match_set_name_cs = _coconut_match_args[0]  #114 (line in Coconut source)
                    _coconut_match_temp_30 = _coconut_match_args[1]  #114 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_30, UTCTime if TYPE_CHECKING or _coconut_type(UTCTime) is _coconut_type else _coconut_checkable(UTCTime)):  #114 (line in Coconut source)
                        _coconut_match_temp_31 = _coconut_match_fields(_coconut_match_temp_30, UTCTime, 'UTCTime', 2)  # type: _coconut_matched_fields  #114 (line in Coconut source)
                        if _coconut_match_temp_31 is not None:  #114 (line in Coconut source)
                            _coconut_match_set_name_day = _coconut_match_temp_31[0]  #114 (line in Coconut source)
                            _coconut_match_set_name_time = _coconut_match_temp_31[1]  #114 (line in Coconut source)
                            if not _coconut_match_kwargs:  #114 (line in Coconut source)
                                _coconut_match_check_2 = True  #114 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_31 is None:  #114 (line in Coconut source)
                            _coconut_match_check_2 = None  #114 (line in Coconut source)
                            _coconut_match_left_out_2 = (_coconut_match_temp_30, UTCTime, 'UTCTime', 2, ())  #114 (line in Coconut source)
                if _coconut_match_check_2:  #114 (line in Coconut source)
                    cs = _coconut_match_set_name_cs  #114 (line in Coconut source)
                    day = _coconut_match_set_name_day  #114 (line in Coconut source)
                    time = _coconut_match_set_name_time  #114 (line in Coconut source)

                    minutes, hours, days, months, weekdays = _expand(cs)  #115 (line in Coconut source)
                    _, month, day_of_month = toGregorian(day)  #116 (line in Coconut source)
                    hour, minute = divmod(int(time.seconds() // 60), 60)  #117 (line in Coconut source)
                    matches = (day_of_month in days, _weekday(day) in weekdays)  #118 (line in Coconut source)
                    return (minute in minutes and hour in hours and month in months  #120 (line in Coconut source)
                        and (any(matches) if _eitherDay(cs) else all(matches)))  #121 (line in Coconut source)



            if not _coconut_match_check_2:  #107 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def scheduleMatches', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_2 is None and _coconut_match_left_out_2)  #107 (line in Coconut source)
            return None  #107 (line in Coconut source)

    _coconut_recursive_func_1 = scheduleMatches  #107 (line in Coconut source)



@_coconut_tco  #125 (line in Coconut source)
def _dates(months: T.List[int], days: T.List[int], start: Day) -> _coconut.typing.Iterable[Day]:  #125 (line in Coconut source)
    """All of these days of these months, from the start's month on."""  #126 (line in Coconut source)
    year, month, _ = toGregorian(start)  #127 (line in Coconut source)
    first = ((year, m) for m in months if m >= month)  #128 (line in Coconut source)
    later = ((y, m) for y in count(year + 1) for m in months)  #129 (line in Coconut source)
    return _coconut_tail_call_of(catMaybes)(  #130 (line in Coconut source)
        (fromGregorianValid(y, m, d) for y, m in _coconut.itertools.chain.from_iterable(_coconut_func() for _coconut_func in (_coconut_eager_thunk(lambda: first), _coconut_eager_thunk(lambda: later))) for d in days))  #131 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_dates)  #125 (line in Coconut source)


if TYPE_CHECKING:  #135 (line in Coconut source)
    @_coconut.typing.overload  #135 (line in Coconut source)
    @_coconut_tco  #135 (line in Coconut source)
    def nextMatch(cs: CronSchedule, now: UTCTime) -> Maybe[UTCTime]:  #135 (line in Coconut source)
        """
    nextMatch :: CronSchedule -> UTCTime -> Maybe UTCTime
    -- the next time, after this one, that something with this schedule runs;
    --  nothing if it's only on days like February 30th
    """  #135 (line in Coconut source)

        _coconut_case_instance_3 = _coconut.instance_of(datetime, _coconut.typing.cast(datetime, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #143 (line in Coconut source)
        if _coconut.is_instance(now, _coconut_case_instance_3):  #143 (line in Coconut source)
            raise _coconut.NotImplementedError  #143 (line in Coconut source)
        if _eitherDay(cs):  #147 (line in Coconut source)
            found = (list)(catMaybes([  #148 (line in Coconut source)
                nextMatch(cs._replace(dayOfMonth=DaysOfMonth(Field(Star()))), now),  #149 (line in Coconut source)
                nextMatch(cs._replace(dayOfWeek=DaysOfWeek(Field(Star()))), now)]))  #150 (line in Coconut source)
            return Just(min(found)) if found else nothing  #152 (line in Coconut source)
        _coconut_case_cs_0 = _coconut_sentinel  #153 (line in Coconut source)
        minutes, hours, days, months, weekdays = _expand(_coconut_case_cs_0)  #154 (line in Coconut source)
        # (there's a leap year sooner or later)
        if not (minutes and hours and weekdays and any(  #156 (line in Coconut source)
            ((isinstance)(fromGregorianValid(2000, m, d), Just)  #157 (line in Coconut source)
            for m in months  #158 (line in Coconut source)
            for d in days[:1]))):  #159 (line in Coconut source)
            return nothing  #161 (line in Coconut source)
        times = [secondsToDiffTime(h * 3600 + m * 60) for h in hours for m in minutes]  #162 (line in Coconut source)
        start = addUTCTime(60, now).utctDay  #163 (line in Coconut source)
        return Just(next(  #164 (line in Coconut source)
            (t for day in _dates(months, days, start) if _weekday(day) in weekdays  #165 (line in Coconut source)
            for t in map(_coconut_partial(UTCTime, day), times) if t > now)))  #166 (line in Coconut source)


    @_coconut.typing.overload  #135 (line in Coconut source)
    @_coconut_tco  #135 (line in Coconut source)
    def nextMatch(cs: CronSchedule, now: datetime) -> Maybe[datetime]:  #135 (line in Coconut source)
        """
    nextMatch :: CronSchedule -> UTCTime -> Maybe UTCTime
    -- the next time, after this one, that something with this schedule runs;
    --  nothing if it's only on days like February 30th
    """  #135 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #135 (line in Coconut source)
    @_coconut_tco  #135 (line in Coconut source)
    def nextMatch(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #135 (line in Coconut source)
        """
    nextMatch :: CronSchedule -> UTCTime -> Maybe UTCTime
    -- the next time, after this one, that something with this schedule runs;
    --  nothing if it's only on days like February 30th
    """  #135 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #135 (line in Coconut source)
else:  #135 (line in Coconut source)
    @_coconut_tco  #135 (line in Coconut source)
    @_coconut_match_params('0 cs, now')  #135 (line in Coconut source)
    def nextMatch(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #135 (line in Coconut source)
        """
    nextMatch :: CronSchedule -> UTCTime -> Maybe UTCTime
    -- the next time, after this one, that something with this schedule runs;
    --  nothing if it's only on days like February 30th
    """  #135 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #135 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #135 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #135 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #135 (line in Coconut source)
        if not _coconut_match_check_3:  #143 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #143 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("cs" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("now" in _coconut_match_kwargs)):  #143 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("cs")  #143 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("now")  #143 (line in Coconut source)
                _coconut_match_set_name_cs = _coconut_match_temp_32  #143 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_33, datetime):  #143 (line in Coconut source)
                    _coconut_match_set_name_now = _coconut_match_temp_33  #143 (line in Coconut source)
                    if not _coconut_match_kwargs:  #143 (line in Coconut source)
                        _coconut_match_check_3 = True  #143 (line in Coconut source)
            if _coconut_match_check_3:  #143 (line in Coconut source)
                cs = _coconut_match_set_name_cs  #143 (line in Coconut source)
                now = _coconut_match_set_name_now  #143 (line in Coconut source)

                return _coconut_tail_call_of(nextMatch(cs, _clock(now)).__fmap__)(lambda t: (  #143 (line in Coconut source)
                    datetime(*toGregorian(t.utctDay), tzinfo=now.tzinfo)  #144 (line in Coconut source)
                    + timedelta(seconds=int(t.utctDayTime.seconds()))))  #145 (line in Coconut source)

        if not _coconut_match_check_3:  #147 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #147 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("cs" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("now" in _coconut_match_kwargs)):  #147 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("cs")  #147 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("now")  #147 (line in Coconut source)
                _coconut_match_set_name_cs = _coconut_match_temp_34  #147 (line in Coconut source)
                _coconut_match_set_name_now = _coconut_match_temp_35  #147 (line in Coconut source)
                if not _coconut_match_kwargs:  #147 (line in Coconut source)
                    _coconut_match_check_3 = True  #147 (line in Coconut source)
            if _coconut_match_check_3:  #147 (line in Coconut source)
                cs = _coconut_match_set_name_cs  #147 (line in Coconut source)
                now = _coconut_match_set_name_now  #147 (line in Coconut source)
                if _eitherDay(cs):  #147 (line in Coconut source)

                    found = (list)(catMaybes([  #148 (line in Coconut source)
                        nextMatch(cs._replace(dayOfMonth=DaysOfMonth(Field(Star()))), now),  #149 (line in Coconut source)
                        nextMatch(cs._replace(dayOfWeek=DaysOfWeek(Field(Star()))), now)]))  #150 (line in Coconut source)
                    if found:  #152 (line in Coconut source)
                        return _coconut_tail_call_of(Just)(min(found))  #152 (line in Coconut source)
                    return nothing  #152 (line in Coconut source)
                else:  #147 (line in Coconut source)
                    _coconut_match_check_3 = False  #147 (line in Coconut source)

        if not _coconut_match_check_3:  #153 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #153 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("cs" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("now" in _coconut_match_kwargs)):  #153 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("cs")  #153 (line in Coconut source)
                _coconut_match_temp_37 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("now")  #153 (line in Coconut source)
                _coconut_match_set_name_cs = _coconut_match_temp_36  #153 (line in Coconut source)
                _coconut_match_set_name_now = _coconut_match_temp_37  #153 (line in Coconut source)
                if not _coconut_match_kwargs:  #153 (line in Coconut source)
                    _coconut_match_check_3 = True  #153 (line in Coconut source)
            if _coconut_match_check_3:  #153 (line in Coconut source)
                cs = _coconut_match_set_name_cs  #153 (line in Coconut source)
                now = _coconut_match_set_name_now  #153 (line in Coconut source)

                minutes, hours, days, months, weekdays = _expand(cs)  #154 (line in Coconut source)

                if not (minutes and hours and weekdays and any(  #156 (line in Coconut source)
                    ((isinstance)(fromGregorianValid(2000, m, d), Just)  #157 (line in Coconut source)
                    for m in months  #158 (line in Coconut source)
                    for d in days[:1]))):  #159 (line in Coconut source)
                    return nothing  #161 (line in Coconut source)
                times = [secondsToDiffTime(h * 3600 + m * 60) for h in hours for m in minutes]  #162 (line in Coconut source)
                start = addUTCTime(60, now).utctDay  #163 (line in Coconut source)
                return _coconut_tail_call_of(Just)(next(  #164 (line in Coconut source)
                    (t for day in _dates(months, days, start) if _weekday(day) in weekdays  #165 (line in Coconut source)
                    for t in map(_coconut_partial(UTCTime, day), times) if t > now)))  #166 (line in Coconut source)



        if _coconut_match_check_3 is False:  #135 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def nextMatch', _coconut_match_args, _coconut_match_kwargs)  #135 (line in Coconut source)




__all__ = [  #170 (line in Coconut source)
    "restricted",  #171 (line in Coconut source)
    "scheduleMatches",  #172 (line in Coconut source)
    "nextMatch"]  #173 (line in Coconut source)
