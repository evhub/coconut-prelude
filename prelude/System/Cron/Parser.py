#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x4a2d2850

# Compiled with Coconut version 3.4.0-post_dev36
# This file was compiled from ../../../prelude-source/System/Cron/Parser.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
System.Cron.Parser (from the cron package): schedules and crontabs as they're
usually written.

    parseCronSchedule("*/15 9-17 * * mon-fri")
    parseCronSchedule("@daily")
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev36', '39', True)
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



if TYPE_CHECKING:  #9 (line in Coconut source)
    import typing as T  #9 (line in Coconut source)
else:  #9 (line in Coconut source)
    try:  #9 (line in Coconut source)
        T = _coconut.typing  #9 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #9 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #9 (line in Coconut source)

from prelude.base.classes import alt  #11 (line in Coconut source)
from prelude.base.classes import seqAl  #11 (line in Coconut source)
from prelude.base.classes import seqAr  #11 (line in Coconut source)
from prelude.base.do_notation import do  #12 (line in Coconut source)
from prelude.base.types import Either  #13 (line in Coconut source)
from prelude.base.types import Just  #13 (line in Coconut source)
from prelude.base.types import Maybe  #13 (line in Coconut source)
from prelude.Data.Attoparsec.Text import Parser  #14 (line in Coconut source)
from prelude.Data.Attoparsec.Text import char  #14 (line in Coconut source)
from prelude.Data.Attoparsec.Text import choice  #14 (line in Coconut source)
from prelude.Data.Attoparsec.Text import decimal  #14 (line in Coconut source)
from prelude.Data.Attoparsec.Text import endOfInput  #14 (line in Coconut source)
from prelude.Data.Attoparsec.Text import notInClass  #14 (line in Coconut source)
from prelude.Data.Attoparsec.Text import parseOnly  #14 (line in Coconut source)
from prelude.Data.Attoparsec.Text import sepBy  #14 (line in Coconut source)
from prelude.Data.Attoparsec.Text import sepBy1  #14 (line in Coconut source)
from prelude.Data.Attoparsec.Text import skipMany  #14 (line in Coconut source)
from prelude.Data.Attoparsec.Text import skipSpace  #14 (line in Coconut source)
from prelude.Data.Attoparsec.Text import skipWhile  #14 (line in Coconut source)
from prelude.Data.Attoparsec.Text import string  #14 (line in Coconut source)
from prelude.Data.Attoparsec.Text import takeTill  #14 (line in Coconut source)
from prelude.Data.Attoparsec.Text import takeWhile1  #14 (line in Coconut source)
from prelude.Data.List.NonEmpty import NonEmpty  #18 (line in Coconut source)
from prelude.System.Cron.Types import BaseField  #19 (line in Coconut source)
from prelude.System.Cron.Types import CommandEntry  #19 (line in Coconut source)
from prelude.System.Cron.Types import CronCommand  #19 (line in Coconut source)
from prelude.System.Cron.Types import CronField  #19 (line in Coconut source)
from prelude.System.Cron.Types import CronSchedule  #19 (line in Coconut source)
from prelude.System.Cron.Types import Crontab  #19 (line in Coconut source)
from prelude.System.Cron.Types import CrontabEntry  #19 (line in Coconut source)
from prelude.System.Cron.Types import EnvVariable  #19 (line in Coconut source)
from prelude.System.Cron.Types import Field  #19 (line in Coconut source)
from prelude.System.Cron.Types import ListField  #19 (line in Coconut source)
from prelude.System.Cron.Types import Star  #19 (line in Coconut source)
from prelude.System.Cron.Types import daily  #19 (line in Coconut source)
from prelude.System.Cron.Types import hourly  #19 (line in Coconut source)
from prelude.System.Cron.Types import mkDayOfMonthSpec  #19 (line in Coconut source)
from prelude.System.Cron.Types import mkDayOfWeekSpec  #19 (line in Coconut source)
from prelude.System.Cron.Types import mkHourSpec  #19 (line in Coconut source)
from prelude.System.Cron.Types import mkMinuteSpec  #19 (line in Coconut source)
from prelude.System.Cron.Types import mkMonthSpec  #19 (line in Coconut source)
from prelude.System.Cron.Types import mkRangeField  #19 (line in Coconut source)
from prelude.System.Cron.Types import mkSpecificField  #19 (line in Coconut source)
from prelude.System.Cron.Types import mkStepField  #19 (line in Coconut source)
from prelude.System.Cron.Types import monthly  #19 (line in Coconut source)
from prelude.System.Cron.Types import weekly  #19 (line in Coconut source)
from prelude.System.Cron.Types import yearly  #19 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #26 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #26 (line in Coconut source)

@_coconut_tco  #26 (line in Coconut source)
def _checked(check: _coconut.typing.Callable[[_coconut_typevar_A_0], Maybe[_coconut_typevar_B_0]], message: str, p: Parser[_coconut_typevar_A_0]) -> Parser[_coconut_typevar_B_0]:  #26 (line in Coconut source)
    """What check makes of the parser's result, or a failure."""  #27 (line in Coconut source)
    return _coconut_tail_call_of(p.__bind__)(lambda x: (lambda made: (Parser.__pure__(made.x) if (isinstance)(made, Just) else Parser.__fail__(message)))(check(x)))  # type: ignore  #28 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_checked)  #26 (line in Coconut source)


@_coconut_tco  #33 (line in Coconut source)
def _names(names: str) -> Parser[int]:  #33 (line in Coconut source)
    """The number of a name, counting from 1."""  #34 (line in Coconut source)
    return _coconut_tail_call_of(choice)([string(name).__fmap__(const(i)) for i, name in enumerate(names.split(), 1)])  #35 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_names)  #33 (line in Coconut source)


@_coconut_tco  #38 (line in Coconut source)
def _field(number: Parser[int]) -> Parser[CronField]:  #38 (line in Coconut source)
    """A field whose numbers are written as this parser reads them."""  #39 (line in Coconut source)

    @do  #41 (line in Coconut source)
    async def in_range() -> Parser[BaseField]:  #42 (line in Coconut source)
        begin = await number  #43 (line in Coconut source)
        await char("-")  #44 (line in Coconut source)
        return _checked(_coconut_partial(mkRangeField, begin), "start of range must be less than or equal to end", number)  #45 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(in_range, None, lambda: {"Parser": lambda: Parser, "BaseField": lambda: BaseField})  #41 (line in Coconut source)


    base: Parser[BaseField] = choice([  #47 (line in Coconut source)
        in_range(),  #48 (line in Coconut source)
        char("*").__fmap__(const(Star())),  #49 (line in Coconut source)
        _checked(mkSpecificField, "specific field value out of range", number)])  #50 (line in Coconut source)

    @do  #53 (line in Coconut source)
    async def stepped() -> Parser[CronField]:  #54 (line in Coconut source)
        field = await base  #55 (line in Coconut source)
        await char("/")  #56 (line in Coconut source)
        return _checked(_coconut_partial(mkStepField, field), "invalid stepping", decimal)  #57 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(stepped, None, lambda: {"Parser": lambda: Parser, "CronField": lambda: CronField})  #53 (line in Coconut source)


    @do  #59 (line in Coconut source)
    async def several() -> Parser[CronField]:  #60 (line in Coconut source)
        first, *others = await sepBy1(base, char(","))  #61 (line in Coconut source)
        if not others:  #62 (line in Coconut source)
            return Parser.__fail__("invalid singleton list")  #63 (line in Coconut source)
        return Parser.__pure__(ListField(NonEmpty(first, others)))  #64 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(several, None, lambda: {"Parser": lambda: Parser, "CronField": lambda: CronField})  #59 (line in Coconut source)


    return _coconut_tail_call_of(choice)([stepped(), several(), base.__fmap__(Field)])  #66 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_field)  #38 (line in Coconut source)


_months: Parser[int] = (alt)(_names("jan feb mar apr may jun jul aug sep oct nov dec"), decimal)  #69 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #69 (line in Coconut source)
_days: Parser[int] = (alt)(_names("mon tue wed thu fri sat sun"), decimal)  #70 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #70 (line in Coconut source)


@do  #73 (line in Coconut source)
async def _classic() -> Parser[CronSchedule]:  #74 (line in Coconut source)
    """Five fields with a space between each."""  #75 (line in Coconut source)
    minute = await _checked(mkMinuteSpec, "minutes out of range", _field(decimal))  #76 (line in Coconut source)
    await char(" ")  #77 (line in Coconut source)
    hour = await _checked(mkHourSpec, "hours out of range", _field(decimal))  #78 (line in Coconut source)
    await char(" ")  #79 (line in Coconut source)
    day_of_month = await _checked(mkDayOfMonthSpec, "day of month out of range", _field(decimal))  #80 (line in Coconut source)
    await char(" ")  #81 (line in Coconut source)
    month = await _checked(mkMonthSpec, "month out of range", _field(_months))  #82 (line in Coconut source)
    await char(" ")  #83 (line in Coconut source)
    day_of_week = await _checked(mkDayOfWeekSpec, "day of week out of range", _field(_days))  #84 (line in Coconut source)
    return Parser.__pure__(CronSchedule(minute, hour, day_of_month, month, day_of_week))  #85 (line in Coconut source)


#: cronScheduleLoose :: Parser CronSchedule
#: -- a schedule, with anything after it

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_classic)  #73 (line in Coconut source)


cronScheduleLoose: Parser[CronSchedule] = choice([*(  #90 (line in Coconut source)
        string(name).__fmap__(const(schedule))  #92 (line in Coconut source)
        for name, schedule in [  #93 (line in Coconut source)
            ("@yearly", yearly), ("@monthly", monthly), ("@weekly", weekly), ("@daily", daily), ("@hourly", hourly)]),  #94 (line in Coconut source)
    _classic()])  #97 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #90 (line in Coconut source)

#: cronSchedule :: Parser CronSchedule
#: -- just a schedule, like "0 12 * * 1-5" or "@hourly". Months and days of the
#: --  week can have names, in lowercase
cronSchedule: Parser[CronSchedule] = seqAl(cronScheduleLoose, endOfInput)  #103 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #103 (line in Coconut source)


@do  #106 (line in Coconut source)
async def _variable() -> Parser[CrontabEntry]:  #107 (line in Coconut source)
    name = await takeWhile1(notInClass(" ="))  #108 (line in Coconut source)
    await skipSpace  #109 (line in Coconut source)
    await char("=")  #110 (line in Coconut source)
    await skipSpace  #111 (line in Coconut source)
    value = await takeWhile1(_coconut_forward_compose(((lambda _coconut_obj: _coconut_obj.isspace()) if TYPE_CHECKING else _coconut.operator.methodcaller("isspace")), (_coconut.operator.not_)))  #112 (line in Coconut source)
    await skipWhile(lambda c: c in " \t")  #113 (line in Coconut source)
    return Parser.__pure__(EnvVariable(name, value))  #114 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_variable)  #106 (line in Coconut source)


@do  #117 (line in Coconut source)
async def _command() -> Parser[CrontabEntry]:  #118 (line in Coconut source)
    schedule = await cronScheduleLoose  #119 (line in Coconut source)
    await skipSpace  #120 (line in Coconut source)
    command = await takeTill((_coconut_complex_partial(_coconut.operator.eq, {1: "\n"}, 2, ())))  #121 (line in Coconut source)
    return Parser.__pure__(CommandEntry(schedule, CronCommand(command)))  #122 (line in Coconut source)


#: crontabEntry :: Parser CrontabEntry
#: -- a line like "0 0 * * * backup" or "NAME=value"

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_command)  #117 (line in Coconut source)


crontabEntry: Parser[CrontabEntry] = seqAr(skipSpace, (alt)(_variable(), _command()))  #127 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #127 (line in Coconut source)

_comment: Parser[T.Any] = seqAr(seqAr(skipSpace, char("#")), skipWhile((_coconut_complex_partial(_coconut.operator.ne, {1: "\n"}, 2, ()))))  #129 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #129 (line in Coconut source)

#: crontab :: Parser Crontab
#: -- the lines of a crontab, with comments that start with #
crontab: Parser[Crontab] = sepBy(seqAr(skipMany(_comment), crontabEntry), char("\n")).__fmap__(Crontab)  #133 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #133 (line in Coconut source)


@_coconut_tco  #136 (line in Coconut source)
def parseCronSchedule(s: str) -> Either[str, CronSchedule]:  #136 (line in Coconut source)
    """
    parseCronSchedule :: Text -> Either String CronSchedule
    -- in any mix of cases
    """  #140 (line in Coconut source)
    return _coconut_tail_call_of(parseOnly)(cronSchedule, s.lower())  #141 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseCronSchedule)  #136 (line in Coconut source)


@_coconut_tco  #144 (line in Coconut source)
def parseCrontab(s: str) -> Either[str, Crontab]:  #144 (line in Coconut source)
    """parseCrontab :: Text -> Either String Crontab"""  #145 (line in Coconut source)
    return _coconut_tail_call_of(parseOnly)(crontab, s)  #146 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseCrontab)  #144 (line in Coconut source)


@_coconut_tco  #149 (line in Coconut source)
def parseCrontabEntry(s: str) -> Either[str, CrontabEntry]:  #149 (line in Coconut source)
    """parseCrontabEntry :: Text -> Either String CrontabEntry"""  #150 (line in Coconut source)
    return _coconut_tail_call_of(parseOnly)(crontabEntry, s)  #151 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseCrontabEntry)  #149 (line in Coconut source)


__all__ = [  #154 (line in Coconut source)
    "cronScheduleLoose",  #155 (line in Coconut source)
    "cronSchedule",  #156 (line in Coconut source)
    "crontabEntry",  #157 (line in Coconut source)
    "crontab",  #158 (line in Coconut source)
    "parseCronSchedule",  #159 (line in Coconut source)
    "parseCrontab",  #160 (line in Coconut source)
    "parseCrontabEntry"]  #161 (line in Coconut source)
