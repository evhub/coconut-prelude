#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xf5e62441

# Compiled with Coconut version 3.4.0-post_dev36
# This file was compiled from ../../../prelude-source/Toml/Parser/Value.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Toml.Parser.Value (the tomland package): parsers of values.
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



from fractions import Fraction  #5 (line in Coconut source)
if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #6 (line in Coconut source)

from prelude import _coconut_op_U2a_U3e  #8 (line in Coconut source)
from prelude import _coconut_op_U3c_U24  #8 (line in Coconut source)
from prelude import _coconut_op_U3c_U7c_U3e  #8 (line in Coconut source)
from prelude.base.classes import pure  #9 (line in Coconut source)
from prelude.base.do_notation import do  #10 (line in Coconut source)
from prelude.base.types import Just  #11 (line in Coconut source)
from prelude.base.types import Nothing  #11 (line in Coconut source)
from prelude.base.types import either  #11 (line in Coconut source)
from prelude.base.types import maybe  #11 (line in Coconut source)
from prelude.Control.Monad.Fail import fail  #12 (line in Coconut source)
from prelude.Data.Time import Day as Day_  #13 (line in Coconut source)
from prelude.Data.Time import LocalTime  #13 (line in Coconut source)
from prelude.Data.Time import TimeOfDay  #13 (line in Coconut source)
from prelude.Data.Time import ZonedTime  #13 (line in Coconut source)
from prelude.Data.Time import fromGregorianValid  #13 (line in Coconut source)
from prelude.Data.Time import makeTimeOfDayValid  #13 (line in Coconut source)
from prelude.Data.Time import minutesToTimeZone  #13 (line in Coconut source)
from prelude.Text.Megaparsec import Parsec  #16 (line in Coconut source)
from prelude.Text.Megaparsec import between  #16 (line in Coconut source)
from prelude.Text.Megaparsec import lazy  #16 (line in Coconut source)
from prelude.Text.Megaparsec import option  #16 (line in Coconut source)
from prelude.Text.Megaparsec import optional  #16 (line in Coconut source)
from prelude.Text.Megaparsec import sepBy1  #16 (line in Coconut source)
from prelude.Text.Megaparsec import sepEndBy  #16 (line in Coconut source)
from prelude.Text.Megaparsec import takeWhile1P  #16 (line in Coconut source)
from prelude.Text.Megaparsec import takeP  #16 (line in Coconut source)
from prelude.Text.Megaparsec import try_  #16 (line in Coconut source)
from prelude.Text.Megaparsec import _coconut_op_U3c_U3f_U3e  #16 (line in Coconut source)
from prelude.Text.Megaparsec.Char import char  #19 (line in Coconut source)
from prelude.Text.Megaparsec.Char import string  #19 (line in Coconut source)
from prelude.Text.Megaparsec.Char.Lexer import signed  #20 (line in Coconut source)
from prelude.Toml.Parser.Core import lexeme  #21 (line in Coconut source)
from prelude.Toml.Parser.Core import sc  #21 (line in Coconut source)
from prelude.Toml.Parser.Core import text  #21 (line in Coconut source)
from prelude.Toml.Parser.String import textP  #22 (line in Coconut source)
from prelude.Toml.Type.Value import AnyValue  #23 (line in Coconut source)
from prelude.Toml.Type.Value import Bool  #23 (line in Coconut source)
from prelude.Toml.Type.Value import Day  #23 (line in Coconut source)
from prelude.Toml.Type.Value import Double  #23 (line in Coconut source)
from prelude.Toml.Type.Value import Hours  #23 (line in Coconut source)
from prelude.Toml.Type.Value import Integer  #23 (line in Coconut source)
from prelude.Toml.Type.Value import Local  #23 (line in Coconut source)
from prelude.Toml.Type.Value import Text  #23 (line in Coconut source)
from prelude.Toml.Type.Value import Value  #23 (line in Coconut source)
from prelude.Toml.Type.Value import Zoned  #23 (line in Coconut source)
from prelude.Toml.Type.Value import array  #23 (line in Coconut source)


@_coconut_tco  #26 (line in Coconut source)
def _digits(name: str, base: int) -> Parsec[str]:  #26 (line in Coconut source)
    """Digits, with underscores between some of them, which are left out."""  #27 (line in Coconut source)
    return _coconut_tail_call_of(sepBy1(  #28 (line in Coconut source)
        takeWhile1P(Just(name), lambda c: c in "0123456789abcdefABCDEF"[:base if base <= 10 else None]), char("_")  #29 (line in Coconut source)
        ).__fmap__)("".join)  #30 (line in Coconut source)


#: decimalP, but as a str
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_digits)  #26 (line in Coconut source)


_decimal: Parsec[str] = _digits("digit", 10).__bind__(  #34 (line in Coconut source)
    lambda s: fail("Leading zero.") if len(s) > 1 and s[0] == "0" else pure(s))  #35 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #34 (line in Coconut source)


@_coconut_tco  #39 (line in Coconut source)
def _prefixed(prefix: str, name: str, base: int) -> Parsec[int]:  #39 (line in Coconut source)
    return _coconut_tail_call_of((_coconut_op_U2a_U3e))(try_(string(prefix)), _digits(name, base).__fmap__(_coconut_complex_partial(int, {1: base}, 2, ())))  #40 (line in Coconut source)


#: integerP :: Parser Integer
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_prefixed)  #39 (line in Coconut source)


integerP: Parsec[int] = (_coconut_op_U3c_U3f_U3e)(lexeme((_coconut_op_U3c_U7c_U3e)((_coconut_op_U3c_U7c_U3e)((_coconut_op_U3c_U7c_U3e)(  #44 (line in Coconut source)
    _prefixed("0b", "binary digit", 2),  #45 (line in Coconut source)
    _prefixed("0o", "octal digit", 8)),  #46 (line in Coconut source)
    _prefixed("0x", "hexadecimal digit", 16)),  #47 (line in Coconut source)
    signed(pure(()), _decimal.__fmap__(int)))),  #48 (line in Coconut source)
    "integer")  #49 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #44 (line in Coconut source)


@do  #52 (line in Coconut source)
async def _float() -> Parsec[float]:  #53 (line in Coconut source)
    whole = await _decimal  #54 (line in Coconut source)
    point = await option("", ((_coconut_op_U2a_U3e)(char("."), _digits("digit", 10))).__fmap__(lambda s: "." + s))  #55 (line in Coconut source)
    exponent = await option("", _exponent)  #56 (line in Coconut source)
    return pure(float(whole + point + exponent)) if point or exponent else fail("Not a float")  #57 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_float)  #52 (line in Coconut source)


_exponent: Parsec[str] = (_coconut_op_U2a_U3e)(((_coconut_op_U3c_U7c_U3e)(char("e"), char("E"))), option("", (_coconut_op_U3c_U7c_U3e)(char("+"), char("-"))).__bind__(  #60 (line in Coconut source)
    lambda sign: _digits("digit", 10).__fmap__(lambda s: "e" + sign + s)))  #61 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #60 (line in Coconut source)

#: doubleP :: Parser Double
doubleP: Parsec[float] = (_coconut_op_U3c_U3f_U3e)(lexeme(signed(  #65 (line in Coconut source)
    pure(()), (_coconut_op_U3c_U7c_U3e)((_coconut_op_U3c_U7c_U3e)(_float(), ((_coconut_op_U3c_U24)(float("inf"), string("inf")))), ((_coconut_op_U3c_U24)(float("nan"), string("nan")))))),  #66 (line in Coconut source)
    "double")  #67 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #65 (line in Coconut source)

#: boolP :: Parser Bool
boolP: Parsec[bool] = (_coconut_op_U3c_U3f_U3e)((_coconut_op_U3c_U7c_U3e)(((_coconut_op_U3c_U24)(False, text("false"))), ((_coconut_op_U3c_U24)(True, text("true")))), "bool")  #70 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #70 (line in Coconut source)


# Dates and times:


@_coconut_tco  #76 (line in Coconut source)
def _number(n: int) -> Parsec[int]:  #76 (line in Coconut source)
    """An int of n digits."""  #77 (line in Coconut source)
    return _coconut_tail_call_of(takeP(Just("digit"), n).__bind__)(lambda s: pure(int(s)) if s.isdecimal() and s.isascii() else fail("Not a number"))  #78 (line in Coconut source)


#: Two digits, and up to twelve after a point.
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_number)  #76 (line in Coconut source)


_seconds: Parsec[T.Any] = _number(2).__bind__(lambda whole: option(  #82 (line in Coconut source)
    whole, ((_coconut_op_U2a_U3e)(char("."), takeWhile1P(Just("digit"), str.isdecimal))).__fmap__(lambda s: whole + Fraction(f"0.{s[:12]}"))))  #83 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #82 (line in Coconut source)


@do  #87 (line in Coconut source)
async def _hours() -> Parsec[TimeOfDay]:  #88 (line in Coconut source)
    hours = await _number(2)  #89 (line in Coconut source)
    minutes = await ((_coconut_op_U2a_U3e)(char(":"), _number(2)))  #90 (line in Coconut source)
    seconds = await ((_coconut_op_U2a_U3e)(char(":"), _seconds))  #91 (line in Coconut source)
    return maybe(  #92 (line in Coconut source)
        fail(f"Invalid time of day: {hours}:{minutes}:{seconds}"), pure, makeTimeOfDayValid(hours, minutes, seconds))  #93 (line in Coconut source)


#: hoursP :: Parser TimeOfDay

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_hours)  #87 (line in Coconut source)


hoursP: Parsec[TimeOfDay] = _hours()  #98 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #98 (line in Coconut source)


@do  #101 (line in Coconut source)
async def _day() -> Parsec[Day_]:  #102 (line in Coconut source)
    year = await _number(4)  #103 (line in Coconut source)
    month = await ((_coconut_op_U2a_U3e)(char("-"), _number(2)))  #104 (line in Coconut source)
    day = await ((_coconut_op_U2a_U3e)(char("-"), _number(2)))  #105 (line in Coconut source)
    return maybe(fail(f"Invalid date: {year}-{month}-{day}"), pure, fromGregorianValid(year, month, day))  #106 (line in Coconut source)


#: dayP :: Parser Day

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_day)  #101 (line in Coconut source)


dayP: Parsec[Day_] = _day()  #110 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #110 (line in Coconut source)


@do  #113 (line in Coconut source)
async def _offset() -> Parsec[int]:  #114 (line in Coconut source)
    """The minutes of a time zone after its sign."""  #115 (line in Coconut source)
    hours = await _number(2)  #116 (line in Coconut source)
    minutes = await ((_coconut_op_U2a_U3e)(char(":"), _number(2)))  #117 (line in Coconut source)
    return pure(hours * 60 + minutes)  #118 (line in Coconut source)


#: timeOffsetP :: Parser Int

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_offset)  #113 (line in Coconut source)


timeOffsetP: Parsec[int] = (  #122 (line in Coconut source)
    (_coconut_op_U3c_U7c_U3e)((_coconut_op_U3c_U7c_U3e)(((_coconut_op_U3c_U24)(0, ((_coconut_op_U3c_U7c_U3e)(char("Z"), char("z"))))), ((_coconut_op_U2a_U3e)(  #123 (line in Coconut source)
    char("+"), _offset()))), ((_coconut_op_U2a_U3e)(  #124 (line in Coconut source)
    char("-"), _offset())).__fmap__((_coconut_minus))))  #125 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #122 (line in Coconut source)


@do  #129 (line in Coconut source)
async def _day_local_zoned() -> Parsec[Value]:  #130 (line in Coconut source)
    day = await try_(dayP)  #131 (line in Coconut source)
    hours = await optional(try_((_coconut_op_U2a_U3e)(((_coconut_op_U3c_U7c_U3e)((_coconut_op_U3c_U7c_U3e)(char("T"), char("t")), char(" "))), hoursP)))  #132 (line in Coconut source)
    _coconut_case_match_to_0 = hours  #133 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #134 (line in Coconut source)
    if TYPE_CHECKING:  #134 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #134 (line in Coconut source)
        _coconut_match_set_name_time = _coconut_sentinel  #134 (line in Coconut source)
        time = _coconut_sentinel  #134 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Just):  #134 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #134 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #134 (line in Coconut source)
            _coconut_match_set_name_time = _coconut_match_temp_0[0]  #134 (line in Coconut source)
            _coconut_case_match_check_0 = True  #134 (line in Coconut source)
    if _coconut_case_match_check_0:  #134 (line in Coconut source)
        time = _coconut_match_set_name_time  #134 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #134 (line in Coconut source)
        offset = await optional(try_(timeOffsetP))  #135 (line in Coconut source)
        return pure(maybe(  #136 (line in Coconut source)
            Local(LocalTime(day, time)),  #137 (line in Coconut source)
            lambda minutes: Zoned(ZonedTime(LocalTime(day, time), minutesToTimeZone(minutes))),  #138 (line in Coconut source)
            offset))  #139 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #141 (line in Coconut source)
        if TYPE_CHECKING:  #141 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #141 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Nothing):  #141 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #141 (line in Coconut source)
            if _coconut_match_temp_1 is not None:  #141 (line in Coconut source)
                _coconut_case_match_check_0 = True  #141 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #141 (line in Coconut source)
            return pure(Day(day))  #142 (line in Coconut source)


#: dateTimeP :: Parser UValue
    if _coconut_case_match_check_0 is False:  #133 (line in Coconut source)
        if TYPE_CHECKING:  #133 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #133 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #133 (line in Coconut source)
                _coconut.match_already_handled()  #133 (line in Coconut source)
            else:  #133 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #133 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #133 (line in Coconut source)
            try: assert not _coconut.isinstance(hours, (_coconut.unhandled_data_type(Just, 1)[0] or Just, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing))  #133 (line in Coconut source)
            finally: pass  #133 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_day_local_zoned)  #129 (line in Coconut source)


dateTimeP: Parsec[Value] = (_coconut_op_U3c_U3f_U3e)(lexeme((_coconut_op_U3c_U7c_U3e)(try_(hoursP).__fmap__(Hours), _day_local_zoned())), "datetime")  #146 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #146 (line in Coconut source)


# Any value:


#: arrayP :: Parser [UValue]
#: -- whose values have the same type
arrayP: Parsec[Value] = (_coconut_op_U3c_U3f_U3e)(lexeme(between((_coconut_op_U2a_U3e)(  #154 (line in Coconut source)
    char("["), sc),  #155 (line in Coconut source)
    char("]"),  #156 (line in Coconut source)
    sepEndBy(lazy(lambda: anyValueP), text(",")).__bind__(lambda vs: either(_coconut_base_compose(str, (fail, 0, False)), pure, array(vs))))),  #157 (line in Coconut source)
    "array")  #158 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #154 (line in Coconut source)

#: anyValueP :: Parser AnyValue
anyValueP: Parsec[AnyValue] = ((_coconut_op_U3c_U7c_U3e)((_coconut_op_U3c_U7c_U3e)((_coconut_op_U3c_U7c_U3e)((_coconut_op_U3c_U7c_U3e)((_coconut_op_U3c_U7c_U3e)(  #161 (line in Coconut source)
    textP.__fmap__(Text),  #162 (line in Coconut source)
    boolP.__fmap__(Bool)),  #163 (line in Coconut source)
    arrayP),  #164 (line in Coconut source)
    dateTimeP),  #165 (line in Coconut source)
    try_(doubleP).__fmap__(Double)),  #166 (line in Coconut source)
    integerP.__fmap__(Integer)))  #167 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #161 (line in Coconut source)


__all__ = [  #171 (line in Coconut source)
    "integerP",  #172 (line in Coconut source)
    "doubleP",  #173 (line in Coconut source)
    "boolP",  #174 (line in Coconut source)
    "hoursP",  #175 (line in Coconut source)
    "dayP",  #176 (line in Coconut source)
    "timeOffsetP",  #177 (line in Coconut source)
    "dateTimeP",  #178 (line in Coconut source)
    "arrayP",  #179 (line in Coconut source)
    "anyValueP"]  #180 (line in Coconut source)
