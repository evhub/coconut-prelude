#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xa444be51

# Compiled with Coconut version 3.4.0-post_dev75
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



if TYPE_CHECKING:  #9 (line in Coconut source)
    import typing as T  #9 (line in Coconut source)
else:  #9 (line in Coconut source)
    try:  #9 (line in Coconut source)
        T = _coconut.typing  #9 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #9 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #9 (line in Coconut source)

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
from prelude.Data.List.NonEmpty import NonEmpty  #29 (line in Coconut source)
from prelude.System.Cron.Types import BaseField  #30 (line in Coconut source)
from prelude.System.Cron.Types import CommandEntry  #30 (line in Coconut source)
from prelude.System.Cron.Types import CronCommand  #30 (line in Coconut source)
from prelude.System.Cron.Types import CronField  #30 (line in Coconut source)
from prelude.System.Cron.Types import CronSchedule  #30 (line in Coconut source)
from prelude.System.Cron.Types import Crontab  #30 (line in Coconut source)
from prelude.System.Cron.Types import CrontabEntry  #30 (line in Coconut source)
from prelude.System.Cron.Types import EnvVariable  #30 (line in Coconut source)
from prelude.System.Cron.Types import Field  #30 (line in Coconut source)
from prelude.System.Cron.Types import ListField  #30 (line in Coconut source)
from prelude.System.Cron.Types import Star  #30 (line in Coconut source)
from prelude.System.Cron.Types import daily  #30 (line in Coconut source)
from prelude.System.Cron.Types import hourly  #30 (line in Coconut source)
from prelude.System.Cron.Types import mkDayOfMonthSpec  #30 (line in Coconut source)
from prelude.System.Cron.Types import mkDayOfWeekSpec  #30 (line in Coconut source)
from prelude.System.Cron.Types import mkHourSpec  #30 (line in Coconut source)
from prelude.System.Cron.Types import mkMinuteSpec  #30 (line in Coconut source)
from prelude.System.Cron.Types import mkMonthSpec  #30 (line in Coconut source)
from prelude.System.Cron.Types import mkRangeField  #30 (line in Coconut source)
from prelude.System.Cron.Types import mkSpecificField  #30 (line in Coconut source)
from prelude.System.Cron.Types import mkStepField  #30 (line in Coconut source)
from prelude.System.Cron.Types import monthly  #30 (line in Coconut source)
from prelude.System.Cron.Types import weekly  #30 (line in Coconut source)
from prelude.System.Cron.Types import yearly  #30 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #53 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #53 (line in Coconut source)

@_coconut_tco  #54 (line in Coconut source)
def _checked(check: _coconut.typing.Callable[[_coconut_typevar_A_0], Maybe[_coconut_typevar_B_0]], message: str, p: Parser[_coconut_typevar_A_0]) -> Parser[_coconut_typevar_B_0]:  #53 (line in Coconut source)
    """What check makes of the parser's result, or a failure."""  #54 (line in Coconut source)
    return _coconut_tail_call_of(p.__bind__)(lambda x: (lambda made: (Parser.__pure__(made.x) if (isinstance)(made, Just) else Parser.__fail__(message)))(check(x)))  # type: ignore  #55 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_checked)  #53 (line in Coconut source)


@_coconut_tco  #60 (line in Coconut source)
def _names(names: str) -> Parser[int]:  #60 (line in Coconut source)
    """The number of a name, counting from 1."""  #61 (line in Coconut source)
    return _coconut_tail_call_of(choice)([string(name).__fmap__(const(i)) for i, name in enumerate(names.split(), 1)])  #62 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_names)  #60 (line in Coconut source)


@_coconut_tco  #65 (line in Coconut source)
def _field(number: Parser[int]) -> Parser[CronField]:  #65 (line in Coconut source)
    """A field whose numbers are written as this parser reads them."""  #66 (line in Coconut source)

    @do  #68 (line in Coconut source)
    async def in_range() -> Parser[BaseField]:  #69 (line in Coconut source)
        begin = await number  #70 (line in Coconut source)
        await char("-")  #71 (line in Coconut source)
        return _checked(  #72 (line in Coconut source)
            _coconut_partial(mkRangeField, begin),  #73 (line in Coconut source)
            "start of range must be less than or equal to end",  #74 (line in Coconut source)
            number)  #75 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(in_range, None, lambda: {"Parser": lambda: Parser, "BaseField": lambda: BaseField})  #68 (line in Coconut source)


    base: Parser[BaseField] = choice([  #78 (line in Coconut source)
        in_range(),  #79 (line in Coconut source)
        char("*").__fmap__(const(Star())),  #80 (line in Coconut source)
        _checked(mkSpecificField, "specific field value out of range", number)])  #81 (line in Coconut source)

    @do  #84 (line in Coconut source)
    async def stepped() -> Parser[CronField]:  #85 (line in Coconut source)
        field = await base  #86 (line in Coconut source)
        await char("/")  #87 (line in Coconut source)
        return _checked(_coconut_partial(mkStepField, field), "invalid stepping", decimal)  #88 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(stepped, None, lambda: {"Parser": lambda: Parser, "CronField": lambda: CronField})  #84 (line in Coconut source)


    @do  #90 (line in Coconut source)
    async def several() -> Parser[CronField]:  #91 (line in Coconut source)
        first, *others = await sepBy1(base, char(","))  #92 (line in Coconut source)
        if not others:  #93 (line in Coconut source)
            return Parser.__fail__("invalid singleton list")  #94 (line in Coconut source)
        return Parser.__pure__(ListField(NonEmpty(first, others)))  #95 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(several, None, lambda: {"Parser": lambda: Parser, "CronField": lambda: CronField})  #90 (line in Coconut source)


    return _coconut_tail_call_of(choice)([stepped(), several(), base.__fmap__(Field)])  #97 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_field)  #65 (line in Coconut source)


_months: Parser[int] = (  #100 (line in Coconut source)
    (alt)(_names("jan feb mar apr may jun jul aug sep oct nov dec"), decimal))  #101 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #100 (line in Coconut source)
_days: Parser[int] = (alt)(_names("mon tue wed thu fri sat sun"), decimal)  #103 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #103 (line in Coconut source)


@do  #106 (line in Coconut source)
async def _classic() -> Parser[CronSchedule]:  #107 (line in Coconut source)
    """Five fields with a space between each."""  #108 (line in Coconut source)
    minute = await _checked(mkMinuteSpec, "minutes out of range", _field(decimal))  #109 (line in Coconut source)
    await char(" ")  #110 (line in Coconut source)
    hour = await _checked(mkHourSpec, "hours out of range", _field(decimal))  #111 (line in Coconut source)
    await char(" ")  #112 (line in Coconut source)
    day_of_month = await _checked(  #113 (line in Coconut source)
        mkDayOfMonthSpec, "day of month out of range", _field(decimal))  #114 (line in Coconut source)
    await char(" ")  #116 (line in Coconut source)
    month = await _checked(mkMonthSpec, "month out of range", _field(_months))  #117 (line in Coconut source)
    await char(" ")  #118 (line in Coconut source)
    day_of_week = await _checked(  #119 (line in Coconut source)
        mkDayOfWeekSpec, "day of week out of range", _field(_days))  #120 (line in Coconut source)
    return Parser.__pure__(CronSchedule(minute, hour, day_of_month, month, day_of_week))  #122 (line in Coconut source)


#: cronScheduleLoose :: Parser CronSchedule
#: -- a schedule, with anything after it

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_classic)  #106 (line in Coconut source)


cronScheduleLoose: Parser[CronSchedule] = choice([*(  #127 (line in Coconut source)
        string(name).__fmap__(const(schedule))  #129 (line in Coconut source)
        for name, schedule in [  #130 (line in Coconut source)
            ("@yearly", yearly),  #131 (line in Coconut source)
            ("@monthly", monthly),  #132 (line in Coconut source)
            ("@weekly", weekly),  #133 (line in Coconut source)
            ("@daily", daily),  #134 (line in Coconut source)
            ("@hourly", hourly)]),  #135 (line in Coconut source)
    _classic()])  #138 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #127 (line in Coconut source)

#: cronSchedule :: Parser CronSchedule
#: -- just a schedule, like "0 12 * * 1-5" or "@hourly". Months and days of the
#: --  week can have names, in lowercase
cronSchedule: Parser[CronSchedule] = seqAl(cronScheduleLoose, endOfInput)  #144 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #144 (line in Coconut source)


@do  #147 (line in Coconut source)
async def _variable() -> Parser[CrontabEntry]:  #148 (line in Coconut source)
    name = await takeWhile1(notInClass(" ="))  #149 (line in Coconut source)
    await skipSpace  #150 (line in Coconut source)
    await char("=")  #151 (line in Coconut source)
    await skipSpace  #152 (line in Coconut source)
    value = await takeWhile1(_coconut_forward_compose(((lambda _coconut_obj: _coconut_obj.isspace()) if TYPE_CHECKING else _coconut.operator.methodcaller("isspace")), (_coconut.operator.not_)))  #153 (line in Coconut source)
    await skipWhile(lambda c: c in " \t")  #154 (line in Coconut source)
    return Parser.__pure__(EnvVariable(name, value))  #155 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_variable)  #147 (line in Coconut source)


@do  #158 (line in Coconut source)
async def _command() -> Parser[CrontabEntry]:  #159 (line in Coconut source)
    schedule = await cronScheduleLoose  #160 (line in Coconut source)
    await skipSpace  #161 (line in Coconut source)
    command = await takeTill((_coconut_complex_partial(_coconut.operator.eq, {1: "\n"}, 2, ())))  #162 (line in Coconut source)
    return Parser.__pure__(CommandEntry(schedule, CronCommand(command)))  #163 (line in Coconut source)


#: crontabEntry :: Parser CrontabEntry
#: -- a line like "0 0 * * * backup" or "NAME=value"

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_command)  #158 (line in Coconut source)


crontabEntry: Parser[CrontabEntry] = seqAr(skipSpace, (alt)(_variable(), _command()))  #168 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #168 (line in Coconut source)

_comment: Parser[T.Any] = seqAr(seqAr(skipSpace, char("#")), skipWhile((_coconut_complex_partial(_coconut.operator.ne, {1: "\n"}, 2, ()))))  #170 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #170 (line in Coconut source)

#: crontab :: Parser Crontab
#: -- the lines of a crontab, with comments that start with #
crontab: Parser[Crontab] = sepBy(  #174 (line in Coconut source)
    seqAr(skipMany(_comment), crontabEntry), char("\n")  #175 (line in Coconut source)
    ).__fmap__(Crontab)  #176 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #174 (line in Coconut source)


@_coconut_tco  #179 (line in Coconut source)
def parseCronSchedule(s: str) -> Either[str, CronSchedule]:  #179 (line in Coconut source)
    """
    parseCronSchedule :: Text -> Either String CronSchedule
    -- in any mix of cases
    """  #183 (line in Coconut source)
    return _coconut_tail_call_of(parseOnly)(cronSchedule, s.lower())  #184 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseCronSchedule)  #179 (line in Coconut source)


@_coconut_tco  #187 (line in Coconut source)
def parseCrontab(s: str) -> Either[str, Crontab]:  #187 (line in Coconut source)
    """parseCrontab :: Text -> Either String Crontab"""  #188 (line in Coconut source)
    return _coconut_tail_call_of(parseOnly)(crontab, s)  #189 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseCrontab)  #187 (line in Coconut source)


@_coconut_tco  #192 (line in Coconut source)
def parseCrontabEntry(s: str) -> Either[str, CrontabEntry]:  #192 (line in Coconut source)
    """parseCrontabEntry :: Text -> Either String CrontabEntry"""  #193 (line in Coconut source)
    return _coconut_tail_call_of(parseOnly)(crontabEntry, s)  #194 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseCrontabEntry)  #192 (line in Coconut source)


__all__ = [  #197 (line in Coconut source)
    "cronScheduleLoose",  #198 (line in Coconut source)
    "cronSchedule",  #199 (line in Coconut source)
    "crontabEntry",  #200 (line in Coconut source)
    "crontab",  #201 (line in Coconut source)
    "parseCronSchedule",  #202 (line in Coconut source)
    "parseCrontab",  #203 (line in Coconut source)
    "parseCrontabEntry"]  #204 (line in Coconut source)
