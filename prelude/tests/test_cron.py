#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xc139caa5

# Compiled with Coconut version 3.4.0-post_dev37
# This file was compiled from ../../prelude-source/tests/test_cron.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for the cron package, mostly its own."""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev37', '39', True)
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



import random  #3 (line in Coconut source)
import sys  #4 (line in Coconut source)
if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #5 (line in Coconut source)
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
from prelude.System.Cron.Internal.Schedule import findNextMinuteDelay_  #69 (line in Coconut source)
from prelude import _coconut_op_U3c_U3e  #70 (line in Coconut source)


def parsed(s: str) -> CronSchedule:  #73 (line in Coconut source)
    _coconut_case_match_to_0 = parseCronSchedule(s)  #74 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #75 (line in Coconut source)
    if TYPE_CHECKING:  #75 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #75 (line in Coconut source)
        _coconut_match_set_name_schedule = _coconut_sentinel  #75 (line in Coconut source)
        schedule = _coconut_sentinel  #75 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Right):  #75 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Right, 'Right', 1)  # type: _coconut_matched_fields  #75 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #75 (line in Coconut source)
            _coconut_match_set_name_schedule = _coconut_match_temp_0[0]  #75 (line in Coconut source)
            _coconut_case_match_check_0 = True  #75 (line in Coconut source)
    if _coconut_case_match_check_0:  #75 (line in Coconut source)
        schedule = _coconut_match_set_name_schedule  #75 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #75 (line in Coconut source)
        return schedule  #76 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #77 (line in Coconut source)
        if TYPE_CHECKING:  #77 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #77 (line in Coconut source)
            _coconut_match_set_name_message = _coconut_sentinel  #77 (line in Coconut source)
            message = _coconut_sentinel  #77 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Left):  #77 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, Left, 'Left', 1)  # type: _coconut_matched_fields  #77 (line in Coconut source)
            if _coconut_match_temp_1 is not None:  #77 (line in Coconut source)
                _coconut_match_set_name_message = _coconut_match_temp_1[0]  #77 (line in Coconut source)
                _coconut_case_match_check_0 = True  #77 (line in Coconut source)
        if _coconut_case_match_check_0:  #77 (line in Coconut source)
            message = _coconut_match_set_name_message  #77 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #77 (line in Coconut source)
            raise ValueError(message)  #78 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #74 (line in Coconut source)
        if TYPE_CHECKING:  #74 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #74 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Right, 1)[0] or Right) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #74 (line in Coconut source)
                _coconut.match_already_handled()  #74 (line in Coconut source)
            else:  #74 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #74 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #74 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(parsed)  #73 (line in Coconut source)


@_coconut_tco  #81 (line in Coconut source)
def at(y: int, m: int, d: int, hour: int=0, minute: int=0, second: int=0) -> UTCTime:  #81 (line in Coconut source)
    return _coconut_tail_call_of(UTCTime)(fromGregorian(y, m, d), secondsToDiffTime(hour * 3600 + minute * 60 + second))  #82 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(at)  #81 (line in Coconut source)


F, N, R = Field, SpecificField, RangeField  #85 (line in Coconut source)


@pytest.mark.parametrize("text, schedule", [  #88 (line in Coconut source)
    ("* * * * *", everyMinute),  #89 (line in Coconut source)
    ("1 2 3 * *", everyMinute._replace(minute=Minutes(F(N(1))), hour=Hours(F(N(2))), dayOfMonth=DaysOfMonth(F(N(3))))),  #90 (line in Coconut source)
    ("* * 3,4 * *", everyMinute._replace(dayOfMonth=DaysOfMonth(ListField(NonEmpty(N(3), [N(4),]))))),  #91 (line in Coconut source)
    ("* * 3-4 * *", everyMinute._replace(dayOfMonth=DaysOfMonth(F(R(3, 4))))),  #92 (line in Coconut source)
    ("*/2 * 2-10/4 * *", everyMinute._replace(  #93 (line in Coconut source)
        minute=Minutes(StepField(Star(), 2)), dayOfMonth=DaysOfMonth(StepField(R(2, 10), 4)))),  #94 (line in Coconut source)
    ("* * * 2 1-5", everyMinute._replace(month=Months(F(N(2))), dayOfWeek=DaysOfWeek(F(R(1, 5))))),  #96 (line in Coconut source)
    ("0 0 1 1 *", yearly), ("0 0 1 * *", monthly), ("0 0 * * 0", weekly), ("0 0 * * *", daily), ("0 * * * *", hourly)])  #97 (line in Coconut source)
def test_written(text: str, schedule: CronSchedule):  #99 (line in Coconut source)
    assert parseCronSchedule(text) == Right(schedule)  #100 (line in Coconut source)
    assert serializeCronSchedule(schedule) == text  #101 (line in Coconut source)
    assert show(schedule) == "CronSchedule " + text  #102 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_written)  #88 (line in Coconut source)


def test_parse():  #105 (line in Coconut source)
    assert [parsed(s) for s in ("@yearly", "@Monthly", "@weekly", "@daily", "@HOURLY")] == [  #106 (line in Coconut source)
        yearly, monthly, weekly, daily, hourly]  #107 (line in Coconut source)
    assert parsed("* * * JAN,feb-Dec mon-fri/2") == parsed("* * * 1,2-12 1-5/2")  #109 (line in Coconut source)
    assert parsed("* * * * sun") == parsed("* * * * 7")  #110 (line in Coconut source)
    assert parseOnly(cronScheduleLoose, "* * * * * *") == Right(everyMinute)  #111 (line in Coconut source)
    bad = [  #112 (line in Coconut source)
        "", "* * * *", "* * * * * *", "60 * * * *", "* 24 * * *", "* * 0 * *", "* * 32 * *", "* * * 0 *", "* * * 13 *",  #113 (line in Coconut source)
        "* * * * 8", "1, * * * *", "5-1 * * * *", "*/0 * * * *", "-1 * * * *", "jan * * * *", "* * mon * *", "@never"]  #114 (line in Coconut source)
    assert [s for s in bad if not (isinstance)(parseCronSchedule(s), Left)] == []  #116 (line in Coconut source)



def test_smart_constructors():  #119 (line in Coconut source)
    assert mkSpecificField(-1) == nothing and mkSpecificField(0) == Just(N(0))  #120 (line in Coconut source)
    assert mkRangeField(2, 1) == nothing and mkRangeField(1, 1) == Just(R(1, 1))  #121 (line in Coconut source)
    assert mkStepField(Star(), 0) == nothing and mkStepField(Star(), 1) == Just(StepField(Star(), 1))  #122 (line in Coconut source)
    assert mkMinuteSpec(F(N(59))) == Just(Minutes(F(N(59)))) and mkMinuteSpec(F(N(60))) == nothing  #123 (line in Coconut source)
    assert mkHourSpec(F(R(20, 24))) == nothing and mkHourSpec(F(Star())) == Just(Hours(F(Star())))  #124 (line in Coconut source)
    assert mkDayOfMonthSpec(ListField(NonEmpty(N(1), [N(0),]))) == nothing  #125 (line in Coconut source)
    assert mkMonthSpec(StepField(Star(), 13)) == nothing  #126 (line in Coconut source)
    assert mkDayOfWeekSpec(F(N(7))) == Just(DaysOfWeek(F(N(7)))) and mkDayOfWeekSpec(F(N(8))) == nothing  #127 (line in Coconut source)



def test_fields():  #130 (line in Coconut source)
    one = ListField(NonEmpty(N(1), []))  #131 (line in Coconut source)
    assert one == F(N(1)) and hash(one) == hash(F(N(1)))  #132 (line in Coconut source)
    assert F(N(1)) != StepField(N(1), 1) and one != ListField(NonEmpty(N(1), [N(1),]))  #133 (line in Coconut source)



ENTRY = CommandEntry(everyMinute, CronCommand("do stuff"))  #136 (line in Coconut source)
VARIABLE = EnvVariable("FOO", "BAR")  #137 (line in Coconut source)


@pytest.mark.parametrize("text, entries", [  #140 (line in Coconut source)
    ("", []), ("        ", []), ("# comment", []), ("    # comment", []),  #141 (line in Coconut source)
    ("#comment here\nFOO=BAR\n  #another\n* * * * * do stuff", [VARIABLE, ENTRY]),  #142 (line in Coconut source)
    ("  FOO =   BAR", [VARIABLE,]), ("  * * * * *      do stuff", [ENTRY,])])  #143 (line in Coconut source)
def test_crontab(text: str, entries: T.List[CrontabEntry]):  #145 (line in Coconut source)
    assert parseCrontab(text) == Right(Crontab(entries))  #146 (line in Coconut source)
    assert parseCrontab(serializeCrontab(Crontab(entries))) == Right(Crontab(entries))  #147 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_crontab)  #140 (line in Coconut source)


def test_crontab_shows():  #150 (line in Coconut source)
    assert show(Crontab([])) == ""  #151 (line in Coconut source)
    assert show(Crontab([VARIABLE, ENTRY])) == "FOO=BAR\n* * * * * do stuff"  #152 (line in Coconut source)
    assert show(CronCommand("ls")) == 'CronCommand {cronCommand = "ls"}'  #153 (line in Coconut source)
    assert parseCrontabEntry("@daily  back up") == Right(CommandEntry(daily, CronCommand("back up")))  #154 (line in Coconut source)



@pytest.mark.parametrize("schedule, time, expected", [  #157 (line in Coconut source)
    ("* * * * *", at(2012, 5, 25, 1, 2), True),  #158 (line in Coconut source)
    ("* 1 * * *", at(2012, 5, 25, 1, 2), True),  #159 (line in Coconut source)
    ("* * 3-5 * *", at(2012, 5, 4, 1, 2), True),  #160 (line in Coconut source)
    ("* * * 1,2,3 *", at(2012, 2, 3, 1, 2), True),  #161 (line in Coconut source)
    ("* * 10-16/2 * *", at(2012, 5, 12, 1, 2), True),  #162 (line in Coconut source)
    ("* * 10-16/2 * *", at(2012, 5, 13, 1, 2), False),  #163 (line in Coconut source)
    ("*/2 * * * *", at(2012, 5, 13, 1, 4, 1), True),  #164 (line in Coconut source)
    ("*/2 * * * *", at(2012, 5, 13, 1, 5, 1), False),  #165 (line in Coconut source)
    ("* * * * 0", at(2014, 3, 16), True),  #166 (line in Coconut source)
    ("* * * * 7", at(2014, 3, 16), True),  #167 (line in Coconut source)
    ("@weekly", at(2014, 4, 6), True),  #168 (line in Coconut source)
    ("@weekly", at(2014, 6, 4, 0, 10), False),  #169 (line in Coconut source)
    ("@weekly", at(2014, 6, 5, 0, 10), False),  #170 (line in Coconut source)
    ("* * 1 * 1", at(2014, 11, 1, 0, 10), True),  #172 (line in Coconut source)
    ("* * 1 * 1", at(2014, 11, 3, 0, 10), True),  #173 (line in Coconut source)
    ("* * 1 * 1", at(2014, 11, 4, 0, 10), False),  #174 (line in Coconut source)
    ("* * 1 * *", at(2014, 11, 3, 0, 10), False),  #175 (line in Coconut source)
    ("1-59/2 * * * *", at(2015, 7, 17, 15, 17), True),  #176 (line in Coconut source)
    ("1-59/2 * * * *", at(2015, 7, 17, 15, 18), False),  #177 (line in Coconut source)
    ("0-59/2 * * * *", at(2015, 7, 17, 15, 17), False),  #178 (line in Coconut source)
    ("0-59/2 * * * *", at(2015, 7, 17, 15, 18), True)])  #179 (line in Coconut source)
def test_matches(schedule: str, time: UTCTime, expected: bool):  #181 (line in Coconut source)
    assert scheduleMatches(parsed(schedule), time) == expected  #182 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_matches)  #157 (line in Coconut source)


@_coconut_tco  #185 (line in Coconut source)
def randomField(r: random.Random, least: int, most: int) -> str:  #185 (line in Coconut source)
    base = lambda: r.choice([  #186 (line in Coconut source)
        "*", str(r.randint(least, most)), "-".join(map(str, sorted([r.randint(least, most), r.randint(least, most)])))])  #187 (line in Coconut source)
    return _coconut_tail_call_of(r.choice)([  #189 (line in Coconut source)
        "*", base(), f"{base()}/{r.randint(max(least, 1), most)}", ",".join((base() for _ in range(r.randint(2, 4))))])  #190 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(randomField)  #185 (line in Coconut source)


@_coconut_tco  #194 (line in Coconut source)
def randomSchedule(r: random.Random) -> CronSchedule:  #194 (line in Coconut source)
    return _coconut_tail_call_of(parsed)(" ".join((randomField(r, *ends) for ends in [(0, 59), (0, 23), (1, 31), (1, 12), (0, 7)])))  #195 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(randomSchedule)  #194 (line in Coconut source)


@pytest.mark.parametrize("seed", range(60))  #198 (line in Coconut source)
def test_next_match(seed: int):  #199 (line in Coconut source)
    r = random.Random(seed)  #200 (line in Coconut source)
    schedule = randomSchedule(r)  #201 (line in Coconut source)
    now = at(  #202 (line in Coconut source)
        r.randint(1970, 2100), r.randint(1, 12), r.randint(1, 28), r.randint(0, 23), r.randint(0, 59), r.randint(0, 59))  #203 (line in Coconut source)
    minute, _ = findNextMinuteDelay_(now)  #205 (line in Coconut source)
    _coconut_case_match_to_1 = nextMatch(schedule, now)  #206 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #207 (line in Coconut source)
    if TYPE_CHECKING:  #207 (line in Coconut source)
        _coconut_match_set_name_found = _coconut_sentinel  #207 (line in Coconut source)
        found = _coconut_sentinel  #207 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Just):  #207 (line in Coconut source)
        _coconut_match_temp_2 = _coconut_match_fields(_coconut_case_match_to_1, Just, 'Just', 1)  # type: _coconut_matched_fields  #207 (line in Coconut source)
        if _coconut_match_temp_2 is not None:  #207 (line in Coconut source)
            _coconut_match_set_name_found = _coconut_match_temp_2[0]  #207 (line in Coconut source)
            _coconut_case_match_check_1 = True  #207 (line in Coconut source)
    if _coconut_case_match_check_1:  #207 (line in Coconut source)
        found = _coconut_match_set_name_found  #207 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #207 (line in Coconut source)
        assert scheduleMatches(schedule, found)  #208 (line in Coconut source)
        minutes = int(diffUTCTime(found, minute).seconds() // 60)  #209 (line in Coconut source)
        assert minutes >= 0, _coconut_assert_msg('minutes >= 0', 'minutes', minutes)  #210 (line in Coconut source)
# nothing before it matches (or not in the day before it, if that's a long time)
        assert not any(  #212 (line in Coconut source)
            (scheduleMatches(schedule, addUTCTime(60 * i, minute)) for i in range(max(0, minutes - 1440), minutes)))  #213 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #215 (line in Coconut source)
        assert not any((scheduleMatches(schedule, addUTCTime(86400 * i, minute)) for i in range(366)))  #216 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_next_match)  #198 (line in Coconut source)


def test_next_match_examples():  #219 (line in Coconut source)
    never = everyMinute._replace(  #220 (line in Coconut source)
        month=Months(F(N(9))), dayOfMonth=DaysOfMonth(ListField(NonEmpty(N(31), []))),  #221 (line in Coconut source)
        dayOfWeek=DaysOfWeek(ListField(NonEmpty(Star(), []))))  #222 (line in Coconut source)
    assert nextMatch(never, at(1970, 1, 1)) == nothing  #224 (line in Coconut source)
    assert nextMatch(parsed("0 0 30 2 *"), at(1970, 1, 1)) == nothing  #225 (line in Coconut source)
    assert nextMatch(parsed("0 0 29 2 *"), at(2096, 3, 1)) == Just(at(2104, 2, 29))  #226 (line in Coconut source)
    assert nextMatch(parsed("0 0 29 2 1"), at(2024, 2, 27)) == Just(at(2024, 2, 29))  #227 (line in Coconut source)
    assert nextMatch(parsed("59 23 31 12 *"), at(2020, 12, 31, 23, 59)) == Just(at(2021, 12, 31, 23, 59))  #228 (line in Coconut source)
    assert nextMatch(everyMinute, at(2020, 12, 31, 23, 59, 30)) == Just(at(2021, 1, 1))  #229 (line in Coconut source)



def test_datetimes():  #232 (line in Coconut source)
    lunch = parsed("0 12 * * mon-fri")  #233 (line in Coconut source)
    assert nextMatch(lunch, datetime(2026, 12, 25, 12, 0, 0, 1)) == Just(datetime(2026, 12, 28, 12, 0))  #234 (line in Coconut source)
    tz = timezone(timedelta(hours=9))  #235 (line in Coconut source)
    assert nextMatch(lunch, datetime(2026, 12, 23, 3, tzinfo=tz)) == Just(datetime(2026, 12, 23, 12, tzinfo=tz))  #236 (line in Coconut source)
    assert scheduleMatches(lunch, datetime(2026, 12, 23, 12, 0, 59))  #237 (line in Coconut source)
    assert not scheduleMatches(lunch, datetime(2026, 12, 23, 12, 1))  #238 (line in Coconut source)



_DAY = 58906  #241 (line in Coconut source)
SECOND = 10**12  #242 (line in Coconut source)


@pytest.mark.parametrize("day, pico, next_day, next_seconds, delay", [  #245 (line in Coconut source)
    (_DAY, 29085749437046123, _DAY, 29100, 14250563),  #246 (line in Coconut source)
    (_DAY, 32357749437046123, _DAY, 32400, 42250563),  #247 (line in Coconut source)
    (_DAY, 32400123456789012, _DAY, 32460, 59876543),  #248 (line in Coconut source)
    (_DAY, 86387123456789012, _DAY + 1, 0, 12876543),  #249 (line in Coconut source)
    (_DAY, 32400 * SECOND, _DAY, 32460, 60000000)])  #250 (line in Coconut source)
def test_next_minute(day: int, pico: int, next_day: int, next_seconds: int, delay: int):  #252 (line in Coconut source)
    now = UTCTime(Day(day), picosecondsToDiffTime(pico))  #253 (line in Coconut source)
    assert findNextMinuteDelay_(now) == (UTCTime(Day(next_day), secondsToDiffTime(next_seconds)), delay)  #254 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_next_minute)  #245 (line in Coconut source)


@do  #257 (line in Coconut source)
async def three() -> Schedule[Unit]:  #258 (line in Coconut source)
    await addJob(IO(lambda: ()), "* * * * *")  #259 (line in Coconut source)
    await addJob(IO(lambda: ()), "0 * * * *")  #260 (line in Coconut source)
    return addJob(IO(lambda: ()), "0 0 * * *")  #261 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(three)  #257 (line in Coconut source)


def test_schedule(capsys):  #264 (line in Coconut source)
    _coconut_case_match_to_2 = runSchedule(three())  #265 (line in Coconut source)
    _coconut_case_match_check_2 = False  # type: _coconut.bool  #266 (line in Coconut source)
    if TYPE_CHECKING:  #266 (line in Coconut source)
        _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #266 (line in Coconut source)
        _coconut_match_set_name_jobs = _coconut_sentinel  #266 (line in Coconut source)
        jobs = _coconut_sentinel  #266 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_2, Right):  #266 (line in Coconut source)
        _coconut_match_temp_3 = _coconut_match_fields(_coconut_case_match_to_2, Right, 'Right', 1)  # type: _coconut_matched_fields  #266 (line in Coconut source)
        if _coconut_match_temp_3 is not None:  #266 (line in Coconut source)
            _coconut_match_temp_4 = _coconut_match_temp_3[0]  #266 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list) or _coconut.isinstance(_coconut_match_temp_4, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_4) == 2):  #266 (line in Coconut source)
                _coconut_match_set_name_jobs = _coconut_match_temp_4[1]  #266 (line in Coconut source)
                _coconut_case_match_check_2 = True  #266 (line in Coconut source)
    if _coconut_case_match_check_2:  #266 (line in Coconut source)
        jobs = _coconut_match_set_name_jobs  #266 (line in Coconut source)
    if _coconut_case_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_4, _coconut.str_like_types)):  #266 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case Right((_, jobs)):\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #266 (line in Coconut source)
    if _coconut_case_match_check_2 is True:  #266 (line in Coconut source)
        assert list(map(show, jobs)) == [  #267 (line in Coconut source)
            "(Job CronSchedule 0 0 * * *)", "(Job CronSchedule 0 * * * *)", "(Job CronSchedule * * * * *)"]  #268 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #270 (line in Coconut source)
        if TYPE_CHECKING:  #270 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #270 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, Left):  #270 (line in Coconut source)
            _coconut_match_temp_5 = _coconut_match_fields(_coconut_case_match_to_2, Left, 'Left', 1)  # type: _coconut_matched_fields  #270 (line in Coconut source)
            if _coconut_match_temp_5 is not None:  #270 (line in Coconut source)
                _coconut_case_match_check_2 = True  #270 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #270 (line in Coconut source)
            assert False  #271 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #265 (line in Coconut source)
        if TYPE_CHECKING:  #265 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #265 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #265 (line in Coconut source)
                _coconut.match_already_handled()  #265 (line in Coconut source)
            elif _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #265 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_2)  #265 (line in Coconut source)
                _coconut_exhaustiveness_field_0 = _coconut.fields_of(Right)(_coconut_case_match_to_2)[0]  #265 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.tuple) and _coconut.len(_coconut_exhaustiveness_field_0) == 2:  #265 (line in Coconut source)
                    _coconut.match_already_handled()  #265 (line in Coconut source)
                else:  #265 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut.tuple_leftover(_coconut_exhaustiveness_field_0, _coconut_exhaustiveness_field_0 if not _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #265 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_exhaustiveness_field_0)  #265 (line in Coconut source)
            else:  #265 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_2)  #265 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_2)  #265 (line in Coconut source)

    wrong = three().__bind__(lambda _: addJob(IO(lambda: ()), "sometimes"))  #272 (line in Coconut source)
    assert (isinstance)(runSchedule(wrong), Left)  #273 (line in Coconut source)
    assert unIO(execSchedule(wrong)) == []  #274 (line in Coconut source)
    assert "ParseError" in capsys.readouterr().out  #275 (line in Coconut source)



def test_run_schedule(monkeypatch):  #278 (line in Coconut source)
    """Each minute only takes a millisecond, and they're all at noon."""  #279 (line in Coconut source)
    monkeypatch.setattr(  #280 (line in Coconut source)
        sys.modules["prelude.System.Cron.Schedule"], "findNextMinuteDelay", IO(lambda: (at(2020, 1, 1, 12), 1000)))  #281 (line in Coconut source)
    noon, midnight = unIO(newEmptyMVar), unIO(newEmptyMVar)  #283 (line in Coconut source)

    @do  #285 (line in Coconut source)
    async def jobs() -> Schedule[Unit]:  #286 (line in Coconut source)
        await addJob(putMVar(noon, "ran"), "0 12 * * *")  #287 (line in Coconut source)
        return addJob(putMVar(midnight, "ran"), "@daily")  #288 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(jobs, None, lambda: {"Schedule": lambda: Schedule, "Unit": lambda: Unit})  #285 (line in Coconut source)


    threads = unIO(execSchedule(jobs()))  #290 (line in Coconut source)
    assert (unIO(takeMVar(noon)), unIO(takeMVar(noon))) == ("ran", "ran")  #291 (line in Coconut source)
    assert len(threads) == 2  #292 (line in Coconut source)
    assert [unIO(killThread(t)) for t in threads] == [(), ()]  #293 (line in Coconut source)



@pytest.mark.parametrize("schedule, long, short", [  #296 (line in Coconut source)
    ("* * * * *", "Every minute, every hour, every day, every day of the week", "Every minute"),  #297 (line in Coconut source)
    ("1 2 3 * *", "At 02:01, on day 3 of the month, every day of the week", "At 02:01, on day 3 of the month"),  #298 (line in Coconut source)
    ("* * 3,5 * *", "Every minute, every hour, on days 3 and 5 of the month, every day of the week",  #299 (line in Coconut source)
     "Every minute, on days 3 and 5 of the month"),  #300 (line in Coconut source)
    ("* * 3-4 * *", "Every minute, every hour, between days 3 and 4 of the month, every day of the week",  #301 (line in Coconut source)
     "Every minute, between days 3 and 4 of the month"),  #302 (line in Coconut source)
    ("*/2 * 2-10/4 * *",  #303 (line in Coconut source)
     "Every 2 minutes, every hour, every 4 days, between days 2 and 10 of the month, every day of the week",  #304 (line in Coconut source)
     "Every 2 minutes, every 4 days, between days 2 and 10 of the month"),  #305 (line in Coconut source)
    ("1-59/2 * * 2 3-5",  #306 (line in Coconut source)
     "Every 2 minutes, minutes 1 through 59 past the hour, every hour, every day, Wednesday through Friday, only in February",  #307 (line in Coconut source)
     "Every 2 minutes, minutes 1 through 59 past the hour, Wednesday through Friday, only in February"), (  #308 (line in Coconut source)
        "* * * * 0-5",  #310 (line in Coconut source)
        "Every minute, every hour, every day, Sunday through Friday",  #311 (line in Coconut source)
        "Every minute, Sunday through Friday"), (  #312 (line in Coconut source)
        "* * * * 5-7",  #315 (line in Coconut source)
        "Every minute, every hour, every day, Friday through Sunday",  #316 (line in Coconut source)
        "Every minute, Friday through Sunday"), (  #317 (line in Coconut source)
        "* * * * 0-7",  #320 (line in Coconut source)
        "Every minute, every hour, every day, Sunday through Sunday",  #321 (line in Coconut source)
        "Every minute, Sunday through Sunday"),  #322 (line in Coconut source)
    ("1 13 * * *", "At 13:01, every day, every day of the week", "At 13:01"),  #324 (line in Coconut source)
    ("1-10 12 * * *", "Every minute between 12:01 and 12:10, every day, every day of the week",  #325 (line in Coconut source)
     "Every minute between 12:01 and 12:10"),  #326 (line in Coconut source)
    ("1 2,3 * * *", "At 02:01 and 03:01, every day, every day of the week", "At 02:01 and 03:01"),  #327 (line in Coconut source)
    ("1 2,3,4-13 * * *",  #328 (line in Coconut source)
     "At 02:01, 03:01 and at 1 minutes past the hour between 04:00 and 13:00, every day, every day of the week",  #329 (line in Coconut source)
     "At 02:01, 03:01 and at 1 minutes past the hour between 04:00 and 13:00"),  #330 (line in Coconut source)
    ("1 2,* * * *", "At 1 minutes past the hour, every hour, every day, every day of the week",  #331 (line in Coconut source)
     "At 1 minutes past the hour"),  #332 (line in Coconut source)
    ("10-15 1-3 * * *",  #333 (line in Coconut source)
     "Minutes 10 through 15 past the hour, between 01:00 and 03:00, every day, every day of the week",  #334 (line in Coconut source)
     "Minutes 10 through 15 past the hour, between 01:00 and 03:00"),  #335 (line in Coconut source)
    ("10-15 * * * *", "Minutes 10 through 15 past the hour, every hour, every day, every day of the week",  #336 (line in Coconut source)
     "Minutes 10 through 15 past the hour"),  #337 (line in Coconut source)
    ("10-15 3/3 * * *",  #338 (line in Coconut source)
     "Minutes 10 through 15 past the hour, every 3 hours, starting at 03:00, every day, every day of the week",  #339 (line in Coconut source)
     "Minutes 10 through 15 past the hour, every 3 hours, starting at 03:00"),  #340 (line in Coconut source)
    ("2,* 3 * * *", "Every minute, at 03:00, every day, every day of the week", "Every minute, at 03:00"),  #341 (line in Coconut source)
    ("10-15/3 10/5 * * *",  #342 (line in Coconut source)
     "Every 3 minutes, minutes 10 through 15 past the hour, every 5 hours, starting at 10:00, every day, every day of the week",  #343 (line in Coconut source)
     "Every 3 minutes, minutes 10 through 15 past the hour, every 5 hours, starting at 10:00")])  #344 (line in Coconut source)
def test_describe(schedule: str, long: str, short: str):  #346 (line in Coconut source)
    assert describe((_coconut_op_U3c_U3e)(twentyFourHourFormat, verbose), parsed(schedule)) == long  #347 (line in Coconut source)
    assert describe((_coconut_op_U3c_U3e)(twentyFourHourFormat, notVerbose), parsed(schedule)) == short  #348 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_describe)  #296 (line in Coconut source)


@pytest.mark.parametrize("schedule, expected", [  #351 (line in Coconut source)
    ("1 2 3 * *", "At 02:01 AM, on day 3 of the month, every day of the week"),  #352 (line in Coconut source)
    ("1 13 * * *", "At 01:01 PM, every day, every day of the week"),  #353 (line in Coconut source)
    ("1-10 12 * * *", "Every minute between 12:01 PM and 12:10 PM, every day, every day of the week"),  #354 (line in Coconut source)
    ("1 2,3 * * *", "At 02:01 AM and 03:01 AM, every day, every day of the week"),  #355 (line in Coconut source)
    ("1 2,3,4-13 * * *",  #356 (line in Coconut source)
     "At 02:01 AM, 03:01 AM and at 1 minutes past the hour between 04:00 AM and 01:00 PM, every day, every day of the week")])  #357 (line in Coconut source)
def test_describe_twelve_hours(schedule: str, expected: str):  #359 (line in Coconut source)
    assert describe(verbose, parsed(schedule)) == expected  #360 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_describe_twelve_hours)  #351 (line in Coconut source)
