#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x70b28ca4

# Compiled with Coconut version 3.4.0-post_dev75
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



from fractions import Fraction  #5 (line in Coconut source)
if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)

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
from prelude.Text.Megaparsec import Parsec  #22 (line in Coconut source)
from prelude.Text.Megaparsec import between  #22 (line in Coconut source)
from prelude.Text.Megaparsec import lazy  #22 (line in Coconut source)
from prelude.Text.Megaparsec import option  #22 (line in Coconut source)
from prelude.Text.Megaparsec import optional  #22 (line in Coconut source)
from prelude.Text.Megaparsec import sepBy1  #22 (line in Coconut source)
from prelude.Text.Megaparsec import sepEndBy  #22 (line in Coconut source)
from prelude.Text.Megaparsec import takeWhile1P  #22 (line in Coconut source)
from prelude.Text.Megaparsec import takeP  #22 (line in Coconut source)
from prelude.Text.Megaparsec import try_  #22 (line in Coconut source)
from prelude.Text.Megaparsec import _coconut_op_U3c_U3f_U3e  #22 (line in Coconut source)
from prelude.Text.Megaparsec.Char import char  #35 (line in Coconut source)
from prelude.Text.Megaparsec.Char import string  #35 (line in Coconut source)
from prelude.Text.Megaparsec.Char.Lexer import signed  #36 (line in Coconut source)
from prelude.Toml.Parser.Core import lexeme  #37 (line in Coconut source)
from prelude.Toml.Parser.Core import sc  #37 (line in Coconut source)
from prelude.Toml.Parser.Core import text  #37 (line in Coconut source)
from prelude.Toml.Parser.String import textP  #38 (line in Coconut source)
from prelude.Toml.Type.Value import AnyValue  #39 (line in Coconut source)
from prelude.Toml.Type.Value import Bool  #39 (line in Coconut source)
from prelude.Toml.Type.Value import Day  #39 (line in Coconut source)
from prelude.Toml.Type.Value import Double  #39 (line in Coconut source)
from prelude.Toml.Type.Value import Hours  #39 (line in Coconut source)
from prelude.Toml.Type.Value import Integer  #39 (line in Coconut source)
from prelude.Toml.Type.Value import Local  #39 (line in Coconut source)
from prelude.Toml.Type.Value import Text  #39 (line in Coconut source)
from prelude.Toml.Type.Value import Value  #39 (line in Coconut source)
from prelude.Toml.Type.Value import Zoned  #39 (line in Coconut source)
from prelude.Toml.Type.Value import array  #39 (line in Coconut source)


@_coconut_tco  #54 (line in Coconut source)
def _digits(name: str, base: int) -> Parsec[str]:  #54 (line in Coconut source)
    """Digits, with underscores between some of them, which are left out."""  #55 (line in Coconut source)
    return _coconut_tail_call_of(sepBy1(  #56 (line in Coconut source)
        takeWhile1P(  #57 (line in Coconut source)
            Just(name),  #58 (line in Coconut source)
            lambda c: c in "0123456789abcdefABCDEF"[:base if base <= 10 else None]),  #59 (line in Coconut source)
        char("_")  #61 (line in Coconut source)
        ).__fmap__)("".join)  #62 (line in Coconut source)


#: decimalP, but as a str
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_digits)  #54 (line in Coconut source)


_decimal: Parsec[str] = _digits("digit", 10).__bind__(  #66 (line in Coconut source)
    lambda s: fail("Leading zero.") if len(s) > 1 and s[0] == "0" else pure(s))  #67 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #66 (line in Coconut source)


@_coconut_tco  #71 (line in Coconut source)
def _prefixed(prefix: str, name: str, base: int) -> Parsec[int]:  #71 (line in Coconut source)
    return _coconut_tail_call_of((_coconut_op_U2a_U3e))(try_(string(prefix)), _digits(name, base).__fmap__(_coconut_complex_partial(int, {1: base}, 2, ())))  #72 (line in Coconut source)


#: integerP :: Parser Integer
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_prefixed)  #71 (line in Coconut source)


integerP: Parsec[int] = (_coconut_op_U3c_U3f_U3e)(lexeme((_coconut_op_U3c_U7c_U3e)((_coconut_op_U3c_U7c_U3e)((_coconut_op_U3c_U7c_U3e)(  #76 (line in Coconut source)
    _prefixed("0b", "binary digit", 2),  #77 (line in Coconut source)
    _prefixed("0o", "octal digit", 8)),  #78 (line in Coconut source)
    _prefixed("0x", "hexadecimal digit", 16)),  #79 (line in Coconut source)
    signed(pure(()), _decimal.__fmap__(int)))),  #80 (line in Coconut source)
    "integer")  #81 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #76 (line in Coconut source)


@do  #84 (line in Coconut source)
async def _float() -> Parsec[float]:  #85 (line in Coconut source)
    whole = await _decimal  #86 (line in Coconut source)
    point = await option("", ((_coconut_op_U2a_U3e)(char("."), _digits("digit", 10))).__fmap__(lambda s: "." + s))  #87 (line in Coconut source)
    exponent = await option("", _exponent)  #88 (line in Coconut source)
    return (  #89 (line in Coconut source)
        pure(float(whole + point + exponent))  #90 (line in Coconut source)
        if point or exponent  #91 (line in Coconut source)
        else fail("Not a float"))  #92 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_float)  #84 (line in Coconut source)


_exponent: Parsec[str] = (_coconut_op_U2a_U3e)(((_coconut_op_U3c_U7c_U3e)(char("e"), char("E"))), option("", (_coconut_op_U3c_U7c_U3e)(char("+"), char("-"))).__bind__(  #96 (line in Coconut source)
    lambda sign: _digits("digit", 10).__fmap__(lambda s: "e" + sign + s)))  #97 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #96 (line in Coconut source)

#: doubleP :: Parser Double
doubleP: Parsec[float] = (_coconut_op_U3c_U3f_U3e)(lexeme(signed(  #101 (line in Coconut source)
    pure(()), (_coconut_op_U3c_U7c_U3e)((_coconut_op_U3c_U7c_U3e)(  #102 (line in Coconut source)
    _float(), ((_coconut_op_U3c_U24)(float("inf"), string("inf")))), ((_coconut_op_U3c_U24)(float("nan"), string("nan")))))),  #103 (line in Coconut source)
    "double")  #104 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #101 (line in Coconut source)

#: boolP :: Parser Bool
boolP: Parsec[bool] = (_coconut_op_U3c_U3f_U3e)((_coconut_op_U3c_U7c_U3e)(((_coconut_op_U3c_U24)(False, text("false"))), ((_coconut_op_U3c_U24)(True, text("true")))), "bool")  #107 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #107 (line in Coconut source)


# Dates and times:


@_coconut_tco  #113 (line in Coconut source)
def _number(n: int) -> Parsec[int]:  #113 (line in Coconut source)
    """An int of n digits."""  #114 (line in Coconut source)
    return _coconut_tail_call_of(takeP(Just("digit"), n).__bind__)(  #115 (line in Coconut source)
        lambda s: pure(int(s)) if s.isdecimal() and s.isascii() else fail("Not a number"))  #116 (line in Coconut source)


#: Two digits, and up to twelve after a point.
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_number)  #113 (line in Coconut source)


_seconds: Parsec[T.Any] = _number(2).__bind__(lambda whole: option(  #121 (line in Coconut source)
    whole,  #122 (line in Coconut source)
    ((_coconut_op_U2a_U3e)(char("."), takeWhile1P(Just("digit"), str.isdecimal))).__fmap__(  #123 (line in Coconut source)
        lambda s: whole + Fraction(f"0.{s[:12]}"))))  #124 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #121 (line in Coconut source)


@do  #129 (line in Coconut source)
async def _hours() -> Parsec[TimeOfDay]:  #130 (line in Coconut source)
    hours = await _number(2)  #131 (line in Coconut source)
    minutes = await ((_coconut_op_U2a_U3e)(char(":"), _number(2)))  #132 (line in Coconut source)
    seconds = await ((_coconut_op_U2a_U3e)(char(":"), _seconds))  #133 (line in Coconut source)
    return maybe(  #134 (line in Coconut source)
        fail(f"Invalid time of day: {hours}:{minutes}:{seconds}"),  #135 (line in Coconut source)
        pure,  #136 (line in Coconut source)
        makeTimeOfDayValid(hours, minutes, seconds))  #137 (line in Coconut source)


#: hoursP :: Parser TimeOfDay

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_hours)  #129 (line in Coconut source)


hoursP: Parsec[TimeOfDay] = _hours()  #142 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #142 (line in Coconut source)


@do  #145 (line in Coconut source)
async def _day() -> Parsec[Day_]:  #146 (line in Coconut source)
    year = await _number(4)  #147 (line in Coconut source)
    month = await ((_coconut_op_U2a_U3e)(char("-"), _number(2)))  #148 (line in Coconut source)
    day = await ((_coconut_op_U2a_U3e)(char("-"), _number(2)))  #149 (line in Coconut source)
    return maybe(  #150 (line in Coconut source)
        fail(f"Invalid date: {year}-{month}-{day}"),  #151 (line in Coconut source)
        pure,  #152 (line in Coconut source)
        fromGregorianValid(year, month, day))  #153 (line in Coconut source)


#: dayP :: Parser Day

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_day)  #145 (line in Coconut source)


dayP: Parsec[Day_] = _day()  #158 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #158 (line in Coconut source)


@do  #161 (line in Coconut source)
async def _offset() -> Parsec[int]:  #162 (line in Coconut source)
    """The minutes of a time zone after its sign."""  #163 (line in Coconut source)
    hours = await _number(2)  #164 (line in Coconut source)
    minutes = await ((_coconut_op_U2a_U3e)(char(":"), _number(2)))  #165 (line in Coconut source)
    return pure(hours * 60 + minutes)  #166 (line in Coconut source)


#: timeOffsetP :: Parser Int

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_offset)  #161 (line in Coconut source)


timeOffsetP: Parsec[int] = (  #170 (line in Coconut source)
    (_coconut_op_U3c_U7c_U3e)((_coconut_op_U3c_U7c_U3e)(((_coconut_op_U3c_U24)(0, ((_coconut_op_U3c_U7c_U3e)(char("Z"), char("z"))))), ((_coconut_op_U2a_U3e)(  #171 (line in Coconut source)
    char("+"), _offset()))), ((_coconut_op_U2a_U3e)(  #172 (line in Coconut source)
    char("-"), _offset())).__fmap__((_coconut_minus))))  #173 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #170 (line in Coconut source)


@do  #177 (line in Coconut source)
async def _day_local_zoned() -> Parsec[Value]:  #178 (line in Coconut source)
    day = await try_(dayP)  #179 (line in Coconut source)
    hours = await optional(try_((_coconut_op_U2a_U3e)(((_coconut_op_U3c_U7c_U3e)((_coconut_op_U3c_U7c_U3e)(char("T"), char("t")), char(" "))), hoursP)))  #180 (line in Coconut source)
    _coconut_case_match_to_0 = hours  #181 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #182 (line in Coconut source)
    if TYPE_CHECKING:  #182 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #182 (line in Coconut source)
        _coconut_match_set_name_time = _coconut_sentinel  #182 (line in Coconut source)
        time = _coconut_sentinel  #182 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Just):  #182 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #182 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #182 (line in Coconut source)
            _coconut_match_set_name_time = _coconut_match_temp_0[0]  #182 (line in Coconut source)
            _coconut_case_match_check_0 = True  #182 (line in Coconut source)
    if _coconut_case_match_check_0:  #182 (line in Coconut source)
        time = _coconut_match_set_name_time  #182 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #182 (line in Coconut source)
        offset = await optional(try_(timeOffsetP))  #183 (line in Coconut source)
        return pure(maybe(  #184 (line in Coconut source)
            Local(LocalTime(day, time)),  #185 (line in Coconut source)
            lambda minutes: Zoned(  #186 (line in Coconut source)
                ZonedTime(LocalTime(day, time), minutesToTimeZone(minutes))),  #187 (line in Coconut source)
            offset))  #189 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #191 (line in Coconut source)
        if TYPE_CHECKING:  #191 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #191 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Nothing):  #191 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #191 (line in Coconut source)
            if _coconut_match_temp_1 is not None:  #191 (line in Coconut source)
                _coconut_case_match_check_0 = True  #191 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #191 (line in Coconut source)
            return pure(Day(day))  #192 (line in Coconut source)


    #: dateTimeP :: Parser UValue
    if _coconut_case_match_check_0 is False:  #181 (line in Coconut source)
        if TYPE_CHECKING:  #181 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #181 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #181 (line in Coconut source)
                _coconut.match_already_handled()  #181 (line in Coconut source)
            else:  #181 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #181 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #181 (line in Coconut source)
            try: assert not _coconut.isinstance(hours, (_coconut.unhandled_data_type(Just, 1)[0] or Just, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing))  #181 (line in Coconut source)
            finally: pass  #181 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_day_local_zoned)  #177 (line in Coconut source)


dateTimeP: Parsec[Value] = ((_coconut_op_U3c_U3f_U3e)(  #196 (line in Coconut source)
    lexeme((_coconut_op_U3c_U7c_U3e)(try_(hoursP).__fmap__(Hours), _day_local_zoned())), "datetime"))  #197 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #196 (line in Coconut source)


# Any value:


#: arrayP :: Parser [UValue]
#: -- whose values have the same type
arrayP: Parsec[Value] = (_coconut_op_U3c_U3f_U3e)(lexeme(between((_coconut_op_U2a_U3e)(  #206 (line in Coconut source)
    char("["), sc),  #207 (line in Coconut source)
    char("]"),  #208 (line in Coconut source)
    sepEndBy(lazy(lambda: anyValueP), text(",")).__bind__(  #209 (line in Coconut source)
        lambda vs: either(_coconut_base_compose(str, (fail, 0, False)), pure, array(vs))))),  #210 (line in Coconut source)
    "array")  #212 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #206 (line in Coconut source)

#: anyValueP :: Parser AnyValue
anyValueP: Parsec[AnyValue] = ((_coconut_op_U3c_U7c_U3e)((_coconut_op_U3c_U7c_U3e)((_coconut_op_U3c_U7c_U3e)((_coconut_op_U3c_U7c_U3e)((_coconut_op_U3c_U7c_U3e)(  #215 (line in Coconut source)
    textP.__fmap__(Text),  #216 (line in Coconut source)
    boolP.__fmap__(Bool)),  #217 (line in Coconut source)
    arrayP),  #218 (line in Coconut source)
    dateTimeP),  #219 (line in Coconut source)
    try_(doubleP).__fmap__(Double)),  #220 (line in Coconut source)
    integerP.__fmap__(Integer)))  #221 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #215 (line in Coconut source)


__all__ = [  #225 (line in Coconut source)
    "integerP",  #226 (line in Coconut source)
    "doubleP",  #227 (line in Coconut source)
    "boolP",  #228 (line in Coconut source)
    "hoursP",  #229 (line in Coconut source)
    "dayP",  #230 (line in Coconut source)
    "timeOffsetP",  #231 (line in Coconut source)
    "dateTimeP",  #232 (line in Coconut source)
    "arrayP",  #233 (line in Coconut source)
    "anyValueP"]  #234 (line in Coconut source)
