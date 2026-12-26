#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x4211b32b

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../prelude-source/tests/test_cron.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for the cron package, mostly its own."""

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



import random  #3 (line in Coconut source)
import sys  #4 (line in Coconut source)
if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #5 (line in Coconut source)
from datetime import datetime  #6 (line in Coconut source)
from datetime import timedelta  #6 (line in Coconut source)
from datetime import timezone  #6 (line in Coconut source)

import pytest  #8 (line in Coconut source)

from prelude.System.Cron import mkSpecificField  #10 (line in Coconut source)
from prelude.System.Cron import mkRangeField  #10 (line in Coconut source)
from prelude.System.Cron import mkStepField  #10 (line in Coconut source)
from prelude.System.Cron import Minutes  #10 (line in Coconut source)
from prelude.System.Cron import Hours  #10 (line in Coconut source)
from prelude.System.Cron import DaysOfMonth  #10 (line in Coconut source)
from prelude.System.Cron import Months  #10 (line in Coconut source)
from prelude.System.Cron import DaysOfWeek  #10 (line in Coconut source)
from prelude.System.Cron import mkMinuteSpec  #10 (line in Coconut source)
from prelude.System.Cron import mkHourSpec  #10 (line in Coconut source)
from prelude.System.Cron import mkDayOfMonthSpec  #10 (line in Coconut source)
from prelude.System.Cron import mkMonthSpec  #10 (line in Coconut source)
from prelude.System.Cron import mkDayOfWeekSpec  #10 (line in Coconut source)
from prelude.System.Cron import CronSchedule  #10 (line in Coconut source)
from prelude.System.Cron import everyMinute  #10 (line in Coconut source)
from prelude.System.Cron import hourly  #10 (line in Coconut source)
from prelude.System.Cron import daily  #10 (line in Coconut source)
from prelude.System.Cron import weekly  #10 (line in Coconut source)
from prelude.System.Cron import monthly  #10 (line in Coconut source)
from prelude.System.Cron import yearly  #10 (line in Coconut source)
from prelude.System.Cron import CronCommand  #10 (line in Coconut source)
from prelude.System.Cron import CrontabEntry  #10 (line in Coconut source)
from prelude.System.Cron import Crontab  #10 (line in Coconut source)
from prelude.System.Cron import serializeCronSchedule  #10 (line in Coconut source)
from prelude.System.Cron import serializeCrontab  #10 (line in Coconut source)
from prelude.System.Cron import Star  #10 (line in Coconut source)
from prelude.System.Cron import SpecificField  #10 (line in Coconut source)
from prelude.System.Cron import RangeField  #10 (line in Coconut source)
from prelude.System.Cron import Field  #10 (line in Coconut source)
from prelude.System.Cron import ListField  #10 (line in Coconut source)
from prelude.System.Cron import StepField  #10 (line in Coconut source)
from prelude.System.Cron import CommandEntry  #10 (line in Coconut source)
from prelude.System.Cron import EnvVariable  #10 (line in Coconut source)
from prelude.System.Cron import cronScheduleLoose  #10 (line in Coconut source)
from prelude.System.Cron import parseCronSchedule  #10 (line in Coconut source)
from prelude.System.Cron import parseCrontab  #10 (line in Coconut source)
from prelude.System.Cron import parseCrontabEntry  #10 (line in Coconut source)
from prelude.System.Cron import twentyFourHourFormat  #10 (line in Coconut source)
from prelude.System.Cron import verbose  #10 (line in Coconut source)
from prelude.System.Cron import notVerbose  #10 (line in Coconut source)
from prelude.System.Cron import describe  #10 (line in Coconut source)
from prelude.System.Cron import addJob  #10 (line in Coconut source)
from prelude.System.Cron import runSchedule  #10 (line in Coconut source)
from prelude.System.Cron import execSchedule  #10 (line in Coconut source)
from prelude.System.Cron import Schedule  #10 (line in Coconut source)
from prelude.System.Cron import scheduleMatches  #10 (line in Coconut source)
from prelude.System.Cron import nextMatch  #10 (line in Coconut source)
from prelude.base.do_notation import do  #59 (line in Coconut source)
from prelude.base.io import IO  #60 (line in Coconut source)
from prelude.base.io import unIO  #60 (line in Coconut source)
from prelude.base.show import show  #61 (line in Coconut source)
from prelude.base.types import Just  #62 (line in Coconut source)
from prelude.base.types import Left  #62 (line in Coconut source)
from prelude.base.types import Right  #62 (line in Coconut source)
from prelude.base.types import Unit  #62 (line in Coconut source)
from prelude.base.types import nothing  #62 (line in Coconut source)
from prelude.Control.Concurrent import killThread  #63 (line in Coconut source)
from prelude.Control.Concurrent.MVar import newEmptyMVar  #64 (line in Coconut source)
from prelude.Control.Concurrent.MVar import putMVar  #64 (line in Coconut source)
from prelude.Control.Concurrent.MVar import takeMVar  #64 (line in Coconut source)
from prelude.Data.Attoparsec.Text import parseOnly  #65 (line in Coconut source)
from prelude.Data.List.NonEmpty import NonEmpty  #66 (line in Coconut source)
from prelude.Data.Time.Calendar import Day  #67 (line in Coconut source)
from prelude.Data.Time.Calendar import fromGregorian  #67 (line in Coconut source)
from prelude.Data.Time.Clock import UTCTime  #68 (line in Coconut source)
from prelude.Data.Time.Clock import addUTCTime  #68 (line in Coconut source)
from prelude.Data.Time.Clock import diffUTCTime  #68 (line in Coconut source)
from prelude.Data.Time.Clock import picosecondsToDiffTime  #68 (line in Coconut source)
from prelude.Data.Time.Clock import secondsToDiffTime  #68 (line in Coconut source)
from prelude.System.Cron.Internal.Schedule import findNextMinuteDelay_  #75 (line in Coconut source)
from prelude import _coconut_op_U3c_U3e  #76 (line in Coconut source)


def parsed(s: str) -> CronSchedule:  #79 (line in Coconut source)
    _coconut_case_match_to_0 = parseCronSchedule(s)  #80 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #81 (line in Coconut source)
    if TYPE_CHECKING:  #81 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #81 (line in Coconut source)
        _coconut_match_set_name_schedule = _coconut_sentinel  #81 (line in Coconut source)
        schedule = _coconut_sentinel  #81 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Right):  #81 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Right, 'Right', 1)  # type: _coconut_matched_fields  #81 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #81 (line in Coconut source)
            _coconut_match_set_name_schedule = _coconut_match_temp_0[0]  #81 (line in Coconut source)
            _coconut_case_match_check_0 = True  #81 (line in Coconut source)
    if _coconut_case_match_check_0:  #81 (line in Coconut source)
        schedule = _coconut_match_set_name_schedule  #81 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #81 (line in Coconut source)
        return schedule  #82 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #83 (line in Coconut source)
        if TYPE_CHECKING:  #83 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #83 (line in Coconut source)
            _coconut_match_set_name_message = _coconut_sentinel  #83 (line in Coconut source)
            message = _coconut_sentinel  #83 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Left):  #83 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, Left, 'Left', 1)  # type: _coconut_matched_fields  #83 (line in Coconut source)
            if _coconut_match_temp_1 is not None:  #83 (line in Coconut source)
                _coconut_match_set_name_message = _coconut_match_temp_1[0]  #83 (line in Coconut source)
                _coconut_case_match_check_0 = True  #83 (line in Coconut source)
        if _coconut_case_match_check_0:  #83 (line in Coconut source)
            message = _coconut_match_set_name_message  #83 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #83 (line in Coconut source)
            raise ValueError(message)  #84 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #80 (line in Coconut source)
        if TYPE_CHECKING:  #80 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #80 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Right, 1)[0] or Right) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #80 (line in Coconut source)
                _coconut.match_already_handled()  #80 (line in Coconut source)
            else:  #80 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #80 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #80 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(parsed)  #79 (line in Coconut source)


@_coconut_tco  #87 (line in Coconut source)
def at(  #87 (line in Coconut source)
    y: int,  #88 (line in Coconut source)
    m: int,  #89 (line in Coconut source)
    d: int,  #90 (line in Coconut source)
    hour: int=0,  #91 (line in Coconut source)
    minute: int=0,  #92 (line in Coconut source)
    second: int=0  #93 (line in Coconut source)
    ) -> UTCTime:  #94 (line in Coconut source)
    return _coconut_tail_call_of(UTCTime)(  #95 (line in Coconut source)
        fromGregorian(y, m, d), secondsToDiffTime(hour * 3600 + minute * 60 + second))  #96 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(at)  #87 (line in Coconut source)


F, N, R = Field, SpecificField, RangeField  #100 (line in Coconut source)


@pytest.mark.parametrize("text, schedule", [  #103 (line in Coconut source)
    ("* * * * *", everyMinute), (  #104 (line in Coconut source)
        "1 2 3 * *",  #106 (line in Coconut source)
        everyMinute._replace(  #107 (line in Coconut source)
            minute=Minutes(F(N(1))), hour=Hours(F(N(2))), dayOfMonth=DaysOfMonth(F(N(3))))), (  #108 (line in Coconut source)
        "* * 3,4 * *",  #112 (line in Coconut source)
        everyMinute._replace(dayOfMonth=DaysOfMonth(ListField(NonEmpty(N(3), [N(4),]))))),  #113 (line in Coconut source)
    ("* * 3-4 * *", everyMinute._replace(dayOfMonth=DaysOfMonth(F(R(3, 4))))),  #115 (line in Coconut source)
    ("*/2 * 2-10/4 * *", everyMinute._replace(  #116 (line in Coconut source)
        minute=Minutes(StepField(Star(), 2)),  #117 (line in Coconut source)
        dayOfMonth=DaysOfMonth(StepField(R(2, 10), 4)))), (  #118 (line in Coconut source)
        "* * * 2 1-5",  #121 (line in Coconut source)
        everyMinute._replace(month=Months(F(N(2))), dayOfWeek=DaysOfWeek(F(R(1, 5))))),  #122 (line in Coconut source)
    ("0 0 1 1 *", yearly),  #124 (line in Coconut source)
    ("0 0 1 * *", monthly),  #125 (line in Coconut source)
    ("0 0 * * 0", weekly),  #126 (line in Coconut source)
    ("0 0 * * *", daily),  #127 (line in Coconut source)
    ("0 * * * *", hourly)])  #128 (line in Coconut source)
def test_written(text: str, schedule: CronSchedule):  #130 (line in Coconut source)
    assert parseCronSchedule(text) == Right(schedule)  #131 (line in Coconut source)
    assert serializeCronSchedule(schedule) == text  #132 (line in Coconut source)
    assert show(schedule) == "CronSchedule " + text  #133 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_written)  #103 (line in Coconut source)


def test_parse():  #136 (line in Coconut source)
    assert [parsed(s) for s in ("@yearly", "@Monthly", "@weekly", "@daily", "@HOURLY")] == [  #137 (line in Coconut source)
        yearly, monthly, weekly, daily, hourly]  #138 (line in Coconut source)
    assert parsed("* * * JAN,feb-Dec mon-fri/2") == parsed("* * * 1,2-12 1-5/2")  #140 (line in Coconut source)
    assert parsed("* * * * sun") == parsed("* * * * 7")  #141 (line in Coconut source)
    assert parseOnly(cronScheduleLoose, "* * * * * *") == Right(everyMinute)  #142 (line in Coconut source)
    bad = [  #143 (line in Coconut source)
        "",  #144 (line in Coconut source)
        "* * * *",  #145 (line in Coconut source)
        "* * * * * *",  #146 (line in Coconut source)
        "60 * * * *",  #147 (line in Coconut source)
        "* 24 * * *",  #148 (line in Coconut source)
        "* * 0 * *",  #149 (line in Coconut source)
        "* * 32 * *",  #150 (line in Coconut source)
        "* * * 0 *",  #151 (line in Coconut source)
        "* * * 13 *",  #152 (line in Coconut source)
        "* * * * 8",  #153 (line in Coconut source)
        "1, * * * *",  #154 (line in Coconut source)
        "5-1 * * * *",  #155 (line in Coconut source)
        "*/0 * * * *",  #156 (line in Coconut source)
        "-1 * * * *",  #157 (line in Coconut source)
        "jan * * * *",  #158 (line in Coconut source)
        "* * mon * *",  #159 (line in Coconut source)
        "@never"]  #160 (line in Coconut source)
    assert [s for s in bad if not (isinstance)(parseCronSchedule(s), Left)] == []  #162 (line in Coconut source)



def test_smart_constructors():  #165 (line in Coconut source)
    assert mkSpecificField(-1) == nothing and mkSpecificField(0) == Just(N(0))  #166 (line in Coconut source)
    assert mkRangeField(2, 1) == nothing and mkRangeField(1, 1) == Just(R(1, 1))  #167 (line in Coconut source)
    assert mkStepField(Star(), 0) == nothing and mkStepField(Star(), 1) == Just(  #168 (line in Coconut source)
        StepField(Star(), 1))  #169 (line in Coconut source)
    assert (  #171 (line in Coconut source)
        mkMinuteSpec(F(N(59))) == Just(Minutes(F(N(59))))  #172 (line in Coconut source)
        and mkMinuteSpec(F(N(60))) == nothing)  #173 (line in Coconut source)
    assert mkHourSpec(F(R(20, 24))) == nothing and mkHourSpec(F(Star())) == Just(  #175 (line in Coconut source)
        Hours(F(Star())))  #176 (line in Coconut source)
    assert mkDayOfMonthSpec(ListField(NonEmpty(N(1), [N(0),]))) == nothing  #178 (line in Coconut source)
    assert mkMonthSpec(StepField(Star(), 13)) == nothing  #179 (line in Coconut source)
    assert (  #180 (line in Coconut source)
        mkDayOfWeekSpec(F(N(7))) == Just(DaysOfWeek(F(N(7))))  #181 (line in Coconut source)
        and mkDayOfWeekSpec(F(N(8))) == nothing)  #182 (line in Coconut source)



def test_fields():  #186 (line in Coconut source)
    one = ListField(NonEmpty(N(1), []))  #187 (line in Coconut source)
    assert one == F(N(1)) and hash(one) == hash(F(N(1)))  #188 (line in Coconut source)
    assert F(N(1)) != StepField(N(1), 1) and one != ListField(NonEmpty(N(1), [N(1),]))  #189 (line in Coconut source)



ENTRY = CommandEntry(everyMinute, CronCommand("do stuff"))  #192 (line in Coconut source)
VARIABLE = EnvVariable("FOO", "BAR")  #193 (line in Coconut source)


@pytest.mark.parametrize("text, entries", [  #196 (line in Coconut source)
    ("", []), ("        ", []), ("# comment", []), ("    # comment", []),  #197 (line in Coconut source)
    ("#comment here\nFOO=BAR\n  #another\n* * * * * do stuff", [VARIABLE, ENTRY]),  #198 (line in Coconut source)
    ("  FOO =   BAR", [VARIABLE,]), ("  * * * * *      do stuff", [ENTRY,])])  #199 (line in Coconut source)
def test_crontab(text: str, entries: T.List[CrontabEntry]):  #201 (line in Coconut source)
    assert parseCrontab(text) == Right(Crontab(entries))  #202 (line in Coconut source)
    assert parseCrontab(serializeCrontab(Crontab(entries))) == Right(Crontab(entries))  #203 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_crontab)  #196 (line in Coconut source)


def test_crontab_shows():  #206 (line in Coconut source)
    assert show(Crontab([])) == ""  #207 (line in Coconut source)
    assert show(Crontab([VARIABLE, ENTRY])) == "FOO=BAR\n* * * * * do stuff"  #208 (line in Coconut source)
    assert show(CronCommand("ls")) == 'CronCommand {cronCommand = "ls"}'  #209 (line in Coconut source)
    assert parseCrontabEntry("@daily  back up") == Right(  #210 (line in Coconut source)
        CommandEntry(daily, CronCommand("back up")))  #211 (line in Coconut source)



@pytest.mark.parametrize("schedule, time, expected", [  #215 (line in Coconut source)
    ("* * * * *", at(2012, 5, 25, 1, 2), True),  #216 (line in Coconut source)
    ("* 1 * * *", at(2012, 5, 25, 1, 2), True),  #217 (line in Coconut source)
    ("* * 3-5 * *", at(2012, 5, 4, 1, 2), True),  #218 (line in Coconut source)
    ("* * * 1,2,3 *", at(2012, 2, 3, 1, 2), True),  #219 (line in Coconut source)
    ("* * 10-16/2 * *", at(2012, 5, 12, 1, 2), True),  #220 (line in Coconut source)
    ("* * 10-16/2 * *", at(2012, 5, 13, 1, 2), False),  #221 (line in Coconut source)
    ("*/2 * * * *", at(2012, 5, 13, 1, 4, 1), True),  #222 (line in Coconut source)
    ("*/2 * * * *", at(2012, 5, 13, 1, 5, 1), False),  #223 (line in Coconut source)
    ("* * * * 0", at(2014, 3, 16), True),  #224 (line in Coconut source)
    ("* * * * 7", at(2014, 3, 16), True),  #225 (line in Coconut source)
    ("@weekly", at(2014, 4, 6), True),  #226 (line in Coconut source)
    ("@weekly", at(2014, 6, 4, 0, 10), False),  #227 (line in Coconut source)
    ("@weekly", at(2014, 6, 5, 0, 10), False),  #228 (line in Coconut source)
    # only one of the day of the month and of the week needs to match
    ("* * 1 * 1", at(2014, 11, 1, 0, 10), True),  #230 (line in Coconut source)
    ("* * 1 * 1", at(2014, 11, 3, 0, 10), True),  #231 (line in Coconut source)
    ("* * 1 * 1", at(2014, 11, 4, 0, 10), False),  #232 (line in Coconut source)
    ("* * 1 * *", at(2014, 11, 3, 0, 10), False),  #233 (line in Coconut source)
    ("1-59/2 * * * *", at(2015, 7, 17, 15, 17), True),  #234 (line in Coconut source)
    ("1-59/2 * * * *", at(2015, 7, 17, 15, 18), False),  #235 (line in Coconut source)
    ("0-59/2 * * * *", at(2015, 7, 17, 15, 17), False),  #236 (line in Coconut source)
    ("0-59/2 * * * *", at(2015, 7, 17, 15, 18), True)])  #237 (line in Coconut source)
def test_matches(schedule: str, time: UTCTime, expected: bool):  #239 (line in Coconut source)
    assert scheduleMatches(parsed(schedule), time) == expected  #240 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_matches)  #215 (line in Coconut source)


@_coconut_tco  #243 (line in Coconut source)
def randomField(r: random.Random, least: int, most: int) -> str:  #243 (line in Coconut source)
    base = lambda: r.choice([  #244 (line in Coconut source)
        "*",  #245 (line in Coconut source)
        str(r.randint(least, most)),  #246 (line in Coconut source)
        "-".join(map(str, sorted([r.randint(least, most), r.randint(least, most)])))])  #247 (line in Coconut source)
    return _coconut_tail_call_of(r.choice)([  #249 (line in Coconut source)
        "*",  #250 (line in Coconut source)
        base(),  #251 (line in Coconut source)
        f"{base()}/{r.randint(max(least, 1), most)}",  #252 (line in Coconut source)
        ",".join((base() for _ in range(r.randint(2, 4))))])  #253 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(randomField)  #243 (line in Coconut source)


@_coconut_tco  #257 (line in Coconut source)
def randomSchedule(r: random.Random) -> CronSchedule:  #257 (line in Coconut source)
    return _coconut_tail_call_of(parsed)(  #258 (line in Coconut source)
        " ".join(  #259 (line in Coconut source)
            (randomField(r, *ends)  #260 (line in Coconut source)
            for ends in [(0, 59), (0, 23), (1, 31), (1, 12), (0, 7)])))  #261 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(randomSchedule)  #257 (line in Coconut source)


@pytest.mark.parametrize("seed", range(60))  #266 (line in Coconut source)
def test_next_match(seed: int):  #267 (line in Coconut source)
    r = random.Random(seed)  #268 (line in Coconut source)
    schedule = randomSchedule(r)  #269 (line in Coconut source)
    now = at(  #270 (line in Coconut source)
        r.randint(1970, 2100),  #271 (line in Coconut source)
        r.randint(1, 12),  #272 (line in Coconut source)
        r.randint(1, 28),  #273 (line in Coconut source)
        r.randint(0, 23),  #274 (line in Coconut source)
        r.randint(0, 59),  #275 (line in Coconut source)
        r.randint(0, 59))  #276 (line in Coconut source)
    minute, _ = findNextMinuteDelay_(now)  #278 (line in Coconut source)
    _coconut_case_match_to_1 = nextMatch(schedule, now)  #279 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #280 (line in Coconut source)
    if TYPE_CHECKING:  #280 (line in Coconut source)
        _coconut_match_set_name_found = _coconut_sentinel  #280 (line in Coconut source)
        found = _coconut_sentinel  #280 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Just):  #280 (line in Coconut source)
        _coconut_match_temp_2 = _coconut_match_fields(_coconut_case_match_to_1, Just, 'Just', 1)  # type: _coconut_matched_fields  #280 (line in Coconut source)
        if _coconut_match_temp_2 is not None:  #280 (line in Coconut source)
            _coconut_match_set_name_found = _coconut_match_temp_2[0]  #280 (line in Coconut source)
            _coconut_case_match_check_1 = True  #280 (line in Coconut source)
    if _coconut_case_match_check_1:  #280 (line in Coconut source)
        found = _coconut_match_set_name_found  #280 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #280 (line in Coconut source)
        assert scheduleMatches(schedule, found)  #281 (line in Coconut source)
        minutes = int(diffUTCTime(found, minute).seconds() // 60)  #282 (line in Coconut source)
        assert minutes >= 0, TYPE_CHECKING or _coconut_assert_msg('minutes >= 0', 'minutes', minutes)  #283 (line in Coconut source)
        # nothing before it matches (or not in the day before it, if that's a long time)
        assert not any(  #285 (line in Coconut source)
            (scheduleMatches(schedule, addUTCTime(60 * i, minute))  #286 (line in Coconut source)
            for i in range(max(0, minutes - 1440), minutes)))  #287 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #289 (line in Coconut source)
        assert not any(  #290 (line in Coconut source)
            (scheduleMatches(schedule, addUTCTime(86400 * i, minute))  #291 (line in Coconut source)
            for i in range(366)))  #292 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_next_match)  #266 (line in Coconut source)


def test_next_match_examples():  #296 (line in Coconut source)
    never = everyMinute._replace(  #297 (line in Coconut source)
        month=Months(F(N(9))), dayOfMonth=DaysOfMonth(ListField(NonEmpty(N(31), []))),  #298 (line in Coconut source)
        dayOfWeek=DaysOfWeek(ListField(NonEmpty(Star(), []))))  #299 (line in Coconut source)
    assert nextMatch(never, at(1970, 1, 1)) == nothing  #301 (line in Coconut source)
    assert nextMatch(parsed("0 0 30 2 *"), at(1970, 1, 1)) == nothing  #302 (line in Coconut source)
    assert nextMatch(parsed("0 0 29 2 *"), at(2096, 3, 1)) == Just(at(2104, 2, 29))  #303 (line in Coconut source)
    assert nextMatch(parsed("0 0 29 2 1"), at(2024, 2, 27)) == Just(at(2024, 2, 29))  #304 (line in Coconut source)
    assert nextMatch(parsed("59 23 31 12 *"), at(2020, 12, 31, 23, 59)) == Just(  #305 (line in Coconut source)
        at(2021, 12, 31, 23, 59))  #306 (line in Coconut source)
    assert nextMatch(everyMinute, at(2020, 12, 31, 23, 59, 30)) == Just(at(2021, 1, 1))  #308 (line in Coconut source)



def test_datetimes():  #311 (line in Coconut source)
    lunch = parsed("0 12 * * mon-fri")  #312 (line in Coconut source)
    assert nextMatch(lunch, datetime(2026, 12, 25, 12, 0, 0, 1)) == Just(  #313 (line in Coconut source)
        datetime(2026, 12, 28, 12, 0))  #314 (line in Coconut source)
    tz = timezone(timedelta(hours=9))  #316 (line in Coconut source)
    assert nextMatch(lunch, datetime(2026, 12, 23, 3, tzinfo=tz)) == Just(  #317 (line in Coconut source)
        datetime(2026, 12, 23, 12, tzinfo=tz))  #318 (line in Coconut source)
    assert scheduleMatches(lunch, datetime(2026, 12, 23, 12, 0, 59))  #320 (line in Coconut source)
    assert not scheduleMatches(lunch, datetime(2026, 12, 23, 12, 1))  #321 (line in Coconut source)



_DAY = 58906  #324 (line in Coconut source)
SECOND = 10**12  #325 (line in Coconut source)


@pytest.mark.parametrize("day, pico, next_day, next_seconds, delay", [  #328 (line in Coconut source)
    (_DAY, 29085749437046123, _DAY, 29100, 14250563),  #329 (line in Coconut source)
    (_DAY, 32357749437046123, _DAY, 32400, 42250563),  #330 (line in Coconut source)
    (_DAY, 32400123456789012, _DAY, 32460, 59876543),  #331 (line in Coconut source)
    (_DAY, 86387123456789012, _DAY + 1, 0, 12876543),  #332 (line in Coconut source)
    (_DAY, 32400 * SECOND, _DAY, 32460, 60000000)])  #333 (line in Coconut source)
def test_next_minute(day: int, pico: int, next_day: int, next_seconds: int, delay: int):  #335 (line in Coconut source)
    now = UTCTime(Day(day), picosecondsToDiffTime(pico))  #336 (line in Coconut source)
    assert findNextMinuteDelay_(now) == (  #337 (line in Coconut source)
        UTCTime(Day(next_day), secondsToDiffTime(next_seconds)), delay)  #338 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_next_minute)  #328 (line in Coconut source)


@do  #342 (line in Coconut source)
async def three() -> Schedule[Unit]:  #343 (line in Coconut source)
    await addJob(IO(lambda: ()), "* * * * *")  #344 (line in Coconut source)
    await addJob(IO(lambda: ()), "0 * * * *")  #345 (line in Coconut source)
    return addJob(IO(lambda: ()), "0 0 * * *")  #346 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(three)  #342 (line in Coconut source)


def test_schedule(capsys):  #349 (line in Coconut source)
    _coconut_case_match_to_2 = runSchedule(three())  #350 (line in Coconut source)
    _coconut_case_match_check_2 = False  # type: _coconut.bool  #351 (line in Coconut source)
    if TYPE_CHECKING:  #351 (line in Coconut source)
        _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #351 (line in Coconut source)
        _coconut_match_set_name_jobs = _coconut_sentinel  #351 (line in Coconut source)
        jobs = _coconut_sentinel  #351 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_2, Right):  #351 (line in Coconut source)
        _coconut_match_temp_3 = _coconut_match_fields(_coconut_case_match_to_2, Right, 'Right', 1)  # type: _coconut_matched_fields  #351 (line in Coconut source)
        if _coconut_match_temp_3 is not None:  #351 (line in Coconut source)
            _coconut_match_temp_4 = _coconut_match_temp_3[0]  #351 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list) or _coconut.isinstance(_coconut_match_temp_4, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_4) == 2):  #351 (line in Coconut source)
                _coconut_match_set_name_jobs = _coconut_match_temp_4[1]  #351 (line in Coconut source)
                _coconut_case_match_check_2 = True  #351 (line in Coconut source)
    if _coconut_case_match_check_2:  #351 (line in Coconut source)
        jobs = _coconut_match_set_name_jobs  #351 (line in Coconut source)
    if _coconut_case_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_4, _coconut.str_like_types)):  #351 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case Right((_, jobs))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #351 (line in Coconut source)
    if _coconut_case_match_check_2 is True:  #351 (line in Coconut source)
        assert list(map(show, jobs)) == [  #352 (line in Coconut source)
            "(Job CronSchedule 0 0 * * *)",  #353 (line in Coconut source)
            "(Job CronSchedule 0 * * * *)",  #354 (line in Coconut source)
            "(Job CronSchedule * * * * *)"]  #355 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #357 (line in Coconut source)
        if TYPE_CHECKING:  #357 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #357 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, Left):  #357 (line in Coconut source)
            _coconut_match_temp_5 = _coconut_match_fields(_coconut_case_match_to_2, Left, 'Left', 1)  # type: _coconut_matched_fields  #357 (line in Coconut source)
            if _coconut_match_temp_5 is not None:  #357 (line in Coconut source)
                _coconut_case_match_check_2 = True  #357 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #357 (line in Coconut source)
            assert False  #358 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #350 (line in Coconut source)
        if TYPE_CHECKING:  #350 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #350 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #350 (line in Coconut source)
                _coconut.match_already_handled()  #350 (line in Coconut source)
            elif _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #350 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_2)  #350 (line in Coconut source)
                _coconut_exhaustiveness_field_0 = _coconut.data_fields_tuple(_coconut.fields_of(Right)(_coconut_case_match_to_2))[0]  #350 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.tuple) and _coconut.len(_coconut_exhaustiveness_field_0) == 2:  #350 (line in Coconut source)
                    _coconut.match_already_handled()  #350 (line in Coconut source)
                else:  #350 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut.tuple_leftover(_coconut_exhaustiveness_field_0, _coconut_exhaustiveness_field_0 if not _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #350 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_exhaustiveness_field_0)  #350 (line in Coconut source)
            else:  #350 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_2)  #350 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_2)  #350 (line in Coconut source)

    wrong = three().__bind__(lambda _: addJob(IO(lambda: ()), "sometimes"))  #359 (line in Coconut source)
    assert (isinstance)(runSchedule(wrong), Left)  #360 (line in Coconut source)
    assert unIO(execSchedule(wrong)) == []  #361 (line in Coconut source)
    assert "ParseError" in capsys.readouterr().out  #362 (line in Coconut source)



def test_run_schedule(monkeypatch):  #365 (line in Coconut source)
    """Each minute only takes a millisecond, and they're all at noon."""  #366 (line in Coconut source)
    monkeypatch.setattr(  #367 (line in Coconut source)
        sys.modules["prelude.System.Cron.Schedule"],  #368 (line in Coconut source)
        "findNextMinuteDelay",  #369 (line in Coconut source)
        IO(lambda: (at(2020, 1, 1, 12), 1000)))  #370 (line in Coconut source)
    noon, midnight = unIO(newEmptyMVar), unIO(newEmptyMVar)  #372 (line in Coconut source)

    @do  #374 (line in Coconut source)
    async def jobs() -> Schedule[Unit]:  #375 (line in Coconut source)
        await addJob(putMVar(noon, "ran"), "0 12 * * *")  #376 (line in Coconut source)
        return addJob(putMVar(midnight, "ran"), "@daily")  #377 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(jobs, None, lambda: {"Schedule": lambda: Schedule, "Unit": lambda: Unit})  #374 (line in Coconut source)


    threads = unIO(execSchedule(jobs()))  #379 (line in Coconut source)
    assert (unIO(takeMVar(noon)), unIO(takeMVar(noon))) == ("ran", "ran")  #380 (line in Coconut source)
    assert len(threads) == 2  #381 (line in Coconut source)
    assert [unIO(killThread(t)) for t in threads] == [(), ()]  #382 (line in Coconut source)



@pytest.mark.parametrize("schedule, long, short", [(  #385 (line in Coconut source)
        "* * * * *",  #387 (line in Coconut source)
        "Every minute, every hour, every day, every day of the week",  #388 (line in Coconut source)
        "Every minute"), (  #389 (line in Coconut source)
        "1 2 3 * *",  #392 (line in Coconut source)
        "At 02:01, on day 3 of the month, every day of the week",  #393 (line in Coconut source)
        "At 02:01, on day 3 of the month"),  #394 (line in Coconut source)
    ("* * 3,5 * *", "Every minute, every hour, on days 3 and 5 of the month, every day of the week",  #396 (line in Coconut source)
     "Every minute, on days 3 and 5 of the month"),  #397 (line in Coconut source)
    ("* * 3-4 * *", "Every minute, every hour, between days 3 and 4 of the month, every day of the week",  #398 (line in Coconut source)
     "Every minute, between days 3 and 4 of the month"),  #399 (line in Coconut source)
    ("*/2 * 2-10/4 * *",  #400 (line in Coconut source)
     "Every 2 minutes, every hour, every 4 days, between days 2 and 10 of the month, every day of the week",  #401 (line in Coconut source)
     "Every 2 minutes, every 4 days, between days 2 and 10 of the month"),  #402 (line in Coconut source)
    ("1-59/2 * * 2 3-5",  #403 (line in Coconut source)
     "Every 2 minutes, minutes 1 through 59 past the hour, every hour, every day, Wednesday through Friday, only in February",  #404 (line in Coconut source)
     "Every 2 minutes, minutes 1 through 59 past the hour, Wednesday through Friday, only in February"), (  #405 (line in Coconut source)
        "* * * * 0-5",  #407 (line in Coconut source)
        "Every minute, every hour, every day, Sunday through Friday",  #408 (line in Coconut source)
        "Every minute, Sunday through Friday"), (  #409 (line in Coconut source)
        "* * * * 5-7",  #412 (line in Coconut source)
        "Every minute, every hour, every day, Friday through Sunday",  #413 (line in Coconut source)
        "Every minute, Friday through Sunday"), (  #414 (line in Coconut source)
        "* * * * 0-7",  #417 (line in Coconut source)
        "Every minute, every hour, every day, Sunday through Sunday",  #418 (line in Coconut source)
        "Every minute, Sunday through Sunday"),  #419 (line in Coconut source)
    ("1 13 * * *", "At 13:01, every day, every day of the week", "At 13:01"),  #421 (line in Coconut source)
    ("1-10 12 * * *", "Every minute between 12:01 and 12:10, every day, every day of the week",  #422 (line in Coconut source)
     "Every minute between 12:01 and 12:10"), (  #423 (line in Coconut source)
        "1 2,3 * * *",  #425 (line in Coconut source)
        "At 02:01 and 03:01, every day, every day of the week",  #426 (line in Coconut source)
        "At 02:01 and 03:01"),  #427 (line in Coconut source)
    ("1 2,3,4-13 * * *",  #429 (line in Coconut source)
     "At 02:01, 03:01 and at 1 minutes past the hour between 04:00 and 13:00, every day, every day of the week",  #430 (line in Coconut source)
     "At 02:01, 03:01 and at 1 minutes past the hour between 04:00 and 13:00"),  #431 (line in Coconut source)
    ("1 2,* * * *", "At 1 minutes past the hour, every hour, every day, every day of the week",  #432 (line in Coconut source)
     "At 1 minutes past the hour"),  #433 (line in Coconut source)
    ("10-15 1-3 * * *",  #434 (line in Coconut source)
     "Minutes 10 through 15 past the hour, between 01:00 and 03:00, every day, every day of the week",  #435 (line in Coconut source)
     "Minutes 10 through 15 past the hour, between 01:00 and 03:00"),  #436 (line in Coconut source)
    ("10-15 * * * *", "Minutes 10 through 15 past the hour, every hour, every day, every day of the week",  #437 (line in Coconut source)
     "Minutes 10 through 15 past the hour"),  #438 (line in Coconut source)
    ("10-15 3/3 * * *",  #439 (line in Coconut source)
     "Minutes 10 through 15 past the hour, every 3 hours, starting at 03:00, every day, every day of the week",  #440 (line in Coconut source)
     "Minutes 10 through 15 past the hour, every 3 hours, starting at 03:00"), (  #441 (line in Coconut source)
        "2,* 3 * * *",  #443 (line in Coconut source)
        "Every minute, at 03:00, every day, every day of the week",  #444 (line in Coconut source)
        "Every minute, at 03:00"),  #445 (line in Coconut source)
    ("10-15/3 10/5 * * *",  #447 (line in Coconut source)
     "Every 3 minutes, minutes 10 through 15 past the hour, every 5 hours, starting at 10:00, every day, every day of the week",  #448 (line in Coconut source)
     "Every 3 minutes, minutes 10 through 15 past the hour, every 5 hours, starting at 10:00")])  #449 (line in Coconut source)
def test_describe(schedule: str, long: str, short: str):  #451 (line in Coconut source)
    assert describe((_coconut_op_U3c_U3e)(twentyFourHourFormat, verbose), parsed(schedule)) == long  #452 (line in Coconut source)
    assert describe((_coconut_op_U3c_U3e)(twentyFourHourFormat, notVerbose), parsed(schedule)) == short  #453 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_describe)  #385 (line in Coconut source)


@pytest.mark.parametrize("schedule, expected", [  #456 (line in Coconut source)
    ("1 2 3 * *", "At 02:01 AM, on day 3 of the month, every day of the week"),  #457 (line in Coconut source)
    ("1 13 * * *", "At 01:01 PM, every day, every day of the week"), (  #458 (line in Coconut source)
        "1-10 12 * * *",  #460 (line in Coconut source)
        "Every minute between 12:01 PM and 12:10 PM, every day, every day of the week"),  #461 (line in Coconut source)
    ("1 2,3 * * *", "At 02:01 AM and 03:01 AM, every day, every day of the week"),  #463 (line in Coconut source)
    ("1 2,3,4-13 * * *",  #464 (line in Coconut source)
     "At 02:01 AM, 03:01 AM and at 1 minutes past the hour between 04:00 AM and 01:00 PM, every day, every day of the week")])  #465 (line in Coconut source)
def test_describe_twelve_hours(schedule: str, expected: str):  #467 (line in Coconut source)
    assert describe(verbose, parsed(schedule)) == expected  #468 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_describe_twelve_hours)  #456 (line in Coconut source)
