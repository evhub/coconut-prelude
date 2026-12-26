#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xc77fcc83

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../prelude-source/System/Cron/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
System.Cron (the cron package): schedules like cron's, to read, write,
describe, look for the next time of, and run things on.

    from prelude.System.Cron import *

    @do
    async def jobs() -> Schedule[Unit]:
        return addJob(putStrLn("time for lunch"), "0 12 * * mon-fri")

    unsafePerformIO(execSchedule(jobs()))

    schedule = fromRight(None, parseCronSchedule("0 12 * * mon-fri"))
    nextMatch(schedule, datetime.now()) == Just(datetime(2026, 12, 24, 12, 0))
    describe(defaultOpts, schedule) == "At 12:00 PM, Monday through Friday"
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__))))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-2])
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



from prelude.System.Cron.Types import BaseField  # NOQA (re-exported)  #18 (line in Coconut source)
from prelude.System.Cron.Types import CronField  # NOQA (re-exported)  #18 (line in Coconut source)
from prelude.System.Cron.Types import mkSpecificField  # NOQA (re-exported)  #18 (line in Coconut source)
from prelude.System.Cron.Types import mkRangeField  # NOQA (re-exported)  #18 (line in Coconut source)
from prelude.System.Cron.Types import mkStepField  # NOQA (re-exported)  #18 (line in Coconut source)
from prelude.System.Cron.Types import Minutes  # NOQA (re-exported)  #18 (line in Coconut source)
from prelude.System.Cron.Types import Hours  # NOQA (re-exported)  #18 (line in Coconut source)
from prelude.System.Cron.Types import DaysOfMonth  # NOQA (re-exported)  #18 (line in Coconut source)
from prelude.System.Cron.Types import Months  # NOQA (re-exported)  #18 (line in Coconut source)
from prelude.System.Cron.Types import DaysOfWeek  # NOQA (re-exported)  #18 (line in Coconut source)
from prelude.System.Cron.Types import mkMinuteSpec  # NOQA (re-exported)  #18 (line in Coconut source)
from prelude.System.Cron.Types import mkHourSpec  # NOQA (re-exported)  #18 (line in Coconut source)
from prelude.System.Cron.Types import mkDayOfMonthSpec  # NOQA (re-exported)  #18 (line in Coconut source)
from prelude.System.Cron.Types import mkMonthSpec  # NOQA (re-exported)  #18 (line in Coconut source)
from prelude.System.Cron.Types import mkDayOfWeekSpec  # NOQA (re-exported)  #18 (line in Coconut source)
from prelude.System.Cron.Types import CronSchedule  # NOQA (re-exported)  #18 (line in Coconut source)
from prelude.System.Cron.Types import everyMinute  # NOQA (re-exported)  #18 (line in Coconut source)
from prelude.System.Cron.Types import hourly  # NOQA (re-exported)  #18 (line in Coconut source)
from prelude.System.Cron.Types import daily  # NOQA (re-exported)  #18 (line in Coconut source)
from prelude.System.Cron.Types import weekly  # NOQA (re-exported)  #18 (line in Coconut source)
from prelude.System.Cron.Types import monthly  # NOQA (re-exported)  #18 (line in Coconut source)
from prelude.System.Cron.Types import yearly  # NOQA (re-exported)  #18 (line in Coconut source)
from prelude.System.Cron.Types import CronCommand  # NOQA (re-exported)  #18 (line in Coconut source)
from prelude.System.Cron.Types import CrontabEntry  # NOQA (re-exported)  #18 (line in Coconut source)
from prelude.System.Cron.Types import Crontab  # NOQA (re-exported)  #18 (line in Coconut source)
from prelude.System.Cron.Types import serializeCronSchedule  # NOQA (re-exported)  #18 (line in Coconut source)
from prelude.System.Cron.Types import serializeCrontab  # NOQA (re-exported)  #18 (line in Coconut source)
from prelude.System.Cron.Types import MinuteSpec  # NOQA (re-exported)  #18 (line in Coconut source)
from prelude.System.Cron.Types import HourSpec  # NOQA (re-exported)  #18 (line in Coconut source)
from prelude.System.Cron.Types import DayOfMonthSpec  # NOQA (re-exported)  #18 (line in Coconut source)
from prelude.System.Cron.Types import MonthSpec  # NOQA (re-exported)  #18 (line in Coconut source)
from prelude.System.Cron.Types import DayOfWeekSpec  # NOQA (re-exported)  #18 (line in Coconut source)
from prelude.System.Cron.Types import Star  # NOQA (re-exported)  #18 (line in Coconut source)
from prelude.System.Cron.Types import SpecificField  # NOQA (re-exported)  #18 (line in Coconut source)
from prelude.System.Cron.Types import RangeField  # NOQA (re-exported)  #18 (line in Coconut source)
from prelude.System.Cron.Types import Field  # NOQA (re-exported)  #18 (line in Coconut source)
from prelude.System.Cron.Types import ListField  # NOQA (re-exported)  #18 (line in Coconut source)
from prelude.System.Cron.Types import StepField  # NOQA (re-exported)  #18 (line in Coconut source)
from prelude.System.Cron.Types import CommandEntry  # NOQA (re-exported)  #18 (line in Coconut source)
from prelude.System.Cron.Types import EnvVariable  # NOQA (re-exported)  #18 (line in Coconut source)
from prelude.System.Cron.Parser import cronScheduleLoose  # NOQA (re-exported)  #60 (line in Coconut source)
from prelude.System.Cron.Parser import cronSchedule  # NOQA (re-exported)  #60 (line in Coconut source)
from prelude.System.Cron.Parser import crontabEntry  # NOQA (re-exported)  #60 (line in Coconut source)
from prelude.System.Cron.Parser import crontab  # NOQA (re-exported)  #60 (line in Coconut source)
from prelude.System.Cron.Parser import parseCronSchedule  # NOQA (re-exported)  #60 (line in Coconut source)
from prelude.System.Cron.Parser import parseCrontab  # NOQA (re-exported)  #60 (line in Coconut source)
from prelude.System.Cron.Parser import parseCrontabEntry  # NOQA (re-exported)  #60 (line in Coconut source)
from prelude.System.Cron.Describe import OptionBuilder  # NOQA (re-exported)  #69 (line in Coconut source)
from prelude.System.Cron.Describe import defaultOpts  # NOQA (re-exported)  #69 (line in Coconut source)
from prelude.System.Cron.Describe import twentyFourHourFormat  # NOQA (re-exported)  #69 (line in Coconut source)
from prelude.System.Cron.Describe import twelveHourFormat  # NOQA (re-exported)  #69 (line in Coconut source)
from prelude.System.Cron.Describe import verbose  # NOQA (re-exported)  #69 (line in Coconut source)
from prelude.System.Cron.Describe import notVerbose  # NOQA (re-exported)  #69 (line in Coconut source)
from prelude.System.Cron.Describe import describe  # NOQA (re-exported)  #69 (line in Coconut source)
from prelude.System.Cron.Schedule import Job  # NOQA (re-exported)  #78 (line in Coconut source)
from prelude.System.Cron.Schedule import ParseError  # NOQA (re-exported)  #78 (line in Coconut source)
from prelude.System.Cron.Schedule import addJob  # NOQA (re-exported)  #78 (line in Coconut source)
from prelude.System.Cron.Schedule import runScheduleT  # NOQA (re-exported)  #78 (line in Coconut source)
from prelude.System.Cron.Schedule import runSchedule  # NOQA (re-exported)  #78 (line in Coconut source)
from prelude.System.Cron.Schedule import forkJob  # NOQA (re-exported)  #78 (line in Coconut source)
from prelude.System.Cron.Schedule import execSchedule  # NOQA (re-exported)  #78 (line in Coconut source)
from prelude.System.Cron.Schedule import ScheduleError  # NOQA (re-exported)  #78 (line in Coconut source)
from prelude.System.Cron.Schedule import ScheduleT  # NOQA (re-exported)  #78 (line in Coconut source)
from prelude.System.Cron.Schedule import Schedule  # NOQA (re-exported)  #78 (line in Coconut source)
from prelude.System.Cron.Internal.Check import scheduleMatches  # NOQA (re-exported)  #90 (line in Coconut source)
from prelude.System.Cron.Internal.Check import nextMatch  # NOQA (re-exported)  #90 (line in Coconut source)


__all__ = [  #96 (line in Coconut source)
    "BaseField",  #97 (line in Coconut source)
    "CronField",  #98 (line in Coconut source)
    "mkSpecificField",  #99 (line in Coconut source)
    "mkRangeField",  #100 (line in Coconut source)
    "mkStepField",  #101 (line in Coconut source)
    "Minutes",  #102 (line in Coconut source)
    "Hours",  #103 (line in Coconut source)
    "DaysOfMonth",  #104 (line in Coconut source)
    "Months",  #105 (line in Coconut source)
    "DaysOfWeek",  #106 (line in Coconut source)
    "mkMinuteSpec",  #107 (line in Coconut source)
    "mkHourSpec",  #108 (line in Coconut source)
    "mkDayOfMonthSpec",  #109 (line in Coconut source)
    "mkMonthSpec",  #110 (line in Coconut source)
    "mkDayOfWeekSpec",  #111 (line in Coconut source)
    "CronSchedule",  #112 (line in Coconut source)
    "everyMinute",  #113 (line in Coconut source)
    "hourly",  #114 (line in Coconut source)
    "daily",  #115 (line in Coconut source)
    "weekly",  #116 (line in Coconut source)
    "monthly",  #117 (line in Coconut source)
    "yearly",  #118 (line in Coconut source)
    "CronCommand",  #119 (line in Coconut source)
    "CrontabEntry",  #120 (line in Coconut source)
    "Crontab",  #121 (line in Coconut source)
    "serializeCronSchedule",  #122 (line in Coconut source)
    "serializeCrontab",  #123 (line in Coconut source)
    "MinuteSpec",  #124 (line in Coconut source)
    "HourSpec",  #125 (line in Coconut source)
    "DayOfMonthSpec",  #126 (line in Coconut source)
    "MonthSpec",  #127 (line in Coconut source)
    "DayOfWeekSpec",  #128 (line in Coconut source)
    "Star",  #129 (line in Coconut source)
    "SpecificField",  #130 (line in Coconut source)
    "RangeField",  #131 (line in Coconut source)
    "Field",  #132 (line in Coconut source)
    "ListField",  #133 (line in Coconut source)
    "StepField",  #134 (line in Coconut source)
    "CommandEntry",  #135 (line in Coconut source)
    "EnvVariable",  #136 (line in Coconut source)
    "cronScheduleLoose",  #137 (line in Coconut source)
    "cronSchedule",  #138 (line in Coconut source)
    "crontabEntry",  #139 (line in Coconut source)
    "crontab",  #140 (line in Coconut source)
    "parseCronSchedule",  #141 (line in Coconut source)
    "parseCrontab",  #142 (line in Coconut source)
    "parseCrontabEntry",  #143 (line in Coconut source)
    "OptionBuilder",  #144 (line in Coconut source)
    "defaultOpts",  #145 (line in Coconut source)
    "twentyFourHourFormat",  #146 (line in Coconut source)
    "twelveHourFormat",  #147 (line in Coconut source)
    "verbose",  #148 (line in Coconut source)
    "notVerbose",  #149 (line in Coconut source)
    "describe",  #150 (line in Coconut source)
    "Job",  #151 (line in Coconut source)
    "ParseError",  #152 (line in Coconut source)
    "addJob",  #153 (line in Coconut source)
    "runScheduleT",  #154 (line in Coconut source)
    "runSchedule",  #155 (line in Coconut source)
    "forkJob",  #156 (line in Coconut source)
    "execSchedule",  #157 (line in Coconut source)
    "ScheduleError",  #158 (line in Coconut source)
    "ScheduleT",  #159 (line in Coconut source)
    "Schedule",  #160 (line in Coconut source)
    "scheduleMatches",  #161 (line in Coconut source)
    "nextMatch"]  #162 (line in Coconut source)
