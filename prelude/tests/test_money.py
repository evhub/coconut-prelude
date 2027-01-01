#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xab0924b4

# Compiled with Coconut version 3.4.0-post_dev140
# This file was compiled from ../../prelude-source/tests/test_money.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for Money (the safe-money package), from its own tests where it says so."""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev140', '39', True)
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



import pickle  #3 (line in Coconut source)
if TYPE_CHECKING:  #4 (line in Coconut source)
    import typing as T  #4 (line in Coconut source)
else:  #4 (line in Coconut source)
    try:  #4 (line in Coconut source)
        T = _coconut.typing  #4 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #4 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #4 (line in Coconut source)
from decimal import Decimal  #5 (line in Coconut source)
from fractions import Fraction  #6 (line in Coconut source)

import pytest  #8 (line in Coconut source)

import prelude.Money as Money  #10 (line in Coconut source)
from prelude.base.io import unIO  #11 (line in Coconut source)
from prelude.base.types import Just  #12 (line in Coconut source)
from prelude.base.types import nothing  #12 (line in Coconut source)
from prelude.Control.Category import andThen  #13 (line in Coconut source)
from prelude.Money import Approximation  #14 (line in Coconut source)
from prelude.Money import Ceiling  #14 (line in Coconut source)
from prelude.Money import DecimalConf  #14 (line in Coconut source)
from prelude.Money import Dense  #14 (line in Coconut source)
from prelude.Money import Discrete  #14 (line in Coconut source)
from prelude.Money import ExchangeRate  #14 (line in Coconut source)
from prelude.Money import Floor  #14 (line in Coconut source)
from prelude.Money import HalfAwayFromZero  #14 (line in Coconut source)
from prelude.Money import HalfEven  #14 (line in Coconut source)
from prelude.Money import Round  #14 (line in Coconut source)
from prelude.Money import Truncate  #14 (line in Coconut source)
from prelude.Test.QuickCheck import isSuccess  #27 (line in Coconut source)
from prelude.Test.QuickCheck import quickCheckWithResult  #27 (line in Coconut source)
from prelude.Test.QuickCheck import stdArgs  #27 (line in Coconut source)
from prelude.Text.Read import readMaybe  #28 (line in Coconut source)
from prelude.Text.Show import show  #29 (line in Coconut source)
from prelude.tests.helpers import raised  #30 (line in Coconut source)


@_coconut_tco  #33 (line in Coconut source)
def usd(cents: int) -> Discrete[str]:  #33 (line in Coconut source)
    return _coconut_tail_call_of(Money.discrete)("USD", "cent", cents)  #33 (line in Coconut source)


# (safe-money's testRationalToDecimal: with 2 digits, and with none)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(usd)  #33 (line in Coconut source)


_R1 = Fraction(1023004567895, 1000)  #37 (line in Coconut source)
_RENDERED = [  #38 (line in Coconut source)
    (Round(), Fraction(123, 100), "1.23", "1"),  #39 (line in Coconut source)
    (Round(), Fraction(-123, 100), "-1.23", "-1"),  #40 (line in Coconut source)
    (Round(), Fraction(345, 1000), "0.34", "0"),  #41 (line in Coconut source)
    (Round(), Fraction(-345, 1000), "-0.34", "0"),  #42 (line in Coconut source)
    (Round(), Fraction(7, 1000), "0.01", "0"),  #43 (line in Coconut source)
    (Round(), Fraction(-7, 1000), "-0.01", "0"),  #44 (line in Coconut source)
    (Round(), Fraction(1, 2), "0.50", "0"),  #45 (line in Coconut source)
    (Round(), Fraction(-1, 2), "-0.50", "0"),  #46 (line in Coconut source)
    (Round(), Fraction(2, 100), "0.02", "0"),  #47 (line in Coconut source)
    (Floor(), Fraction(-123, 100), "-1.23", "-2"),  #48 (line in Coconut source)
    (Floor(), Fraction(345, 1000), "0.34", "0"),  #49 (line in Coconut source)
    (Floor(), Fraction(-345, 1000), "-0.35", "-1"),  #50 (line in Coconut source)
    (Floor(), Fraction(7, 1000), "0.00", "0"),  #51 (line in Coconut source)
    (Floor(), Fraction(-7, 1000), "-0.01", "-1"),  #52 (line in Coconut source)
    (Floor(), Fraction(-1, 2), "-0.50", "-1"),  #53 (line in Coconut source)
    (Ceiling(), Fraction(123, 100), "1.23", "2"),  #54 (line in Coconut source)
    (Ceiling(), Fraction(345, 1000), "0.35", "1"),  #55 (line in Coconut source)
    (Ceiling(), Fraction(-345, 1000), "-0.34", "0"),  #56 (line in Coconut source)
    (Ceiling(), Fraction(7, 1000), "0.01", "1"),  #57 (line in Coconut source)
    (Ceiling(), Fraction(-7, 1000), "0.00", "0"),  #58 (line in Coconut source)
    (Ceiling(), Fraction(1, 2), "0.50", "1"),  #59 (line in Coconut source)
    (Truncate(), Fraction(-345, 1000), "-0.34", "0"),  #60 (line in Coconut source)
    (Truncate(), Fraction(345, 1000), "0.34", "0"),  #61 (line in Coconut source)
    (HalfEven(), Fraction(1, 2), "0.50", "0"),  #62 (line in Coconut source)
    (HalfEven(), Fraction(-1, 2), "-0.50", "0"),  #63 (line in Coconut source)
    (HalfAwayFromZero(), Fraction(1, 2), "0.50", "1"),  #64 (line in Coconut source)
    (HalfAwayFromZero(), Fraction(-1, 2), "-0.50", "-1"),  #65 (line in Coconut source)
    (HalfAwayFromZero(), Fraction(-345, 1000), "-0.35", "0")]  #66 (line in Coconut source)


@pytest.mark.parametrize("how, r, two, none", _RENDERED)  #70 (line in Coconut source)
def test_rationalToDecimal(how, r, two, none):  #71 (line in Coconut source)
    plain = [DecimalConf(decimalConf_digits=n) for n in (2, 0)]  #72 (line in Coconut source)
    plus = [  #73 (line in Coconut source)
        DecimalConf(decimalConf_digits=n, decimalConf_leadingPlus=True) for n in (2, 0)]  #74 (line in Coconut source)
    def signed(s: str) -> str:  #76 (line in Coconut source)
        return s if s[0] == "-" or float(s) == 0 else "+" + s  #76 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(signed, None, lambda: {"str": lambda: str})  #76 (line in Coconut source)


    assert [Money.rationalToDecimal(conf, how, r) for conf in plain] == [two, none]  #77 (line in Coconut source)
    assert [Money.rationalToDecimal(conf, how, r) for conf in plus] == [  #78 (line in Coconut source)
        signed(two), signed(none)]  #79 (line in Coconut source)



def test_separators():  #83 (line in Coconut source)
    commas = Money.separatorsDotComma  #84 (line in Coconut source)
    assert [  #85 (line in Coconut source)
        Money.rationalToDecimal(DecimalConf(separators, plus, digits), how, r)  #86 (line in Coconut source)
        for how, r in [(Round(), _R1), (Floor(), -_R1)]  #87 (line in Coconut source)
        for digits in (2, 0)  #88 (line in Coconut source)
        for plus in (False, True)  #89 (line in Coconut source)
        for separators in (Money.separatorsDot, commas)  #90 (line in Coconut source)
        ] == [  #91 (line in Coconut source)
        "1023004567.90",  #92 (line in Coconut source)
        "1,023,004,567.90",  #93 (line in Coconut source)
        "+1023004567.90",  #94 (line in Coconut source)
        "+1,023,004,567.90",  #95 (line in Coconut source)
        "1023004568",  #96 (line in Coconut source)
        "1,023,004,568",  #97 (line in Coconut source)
        "+1023004568",  #98 (line in Coconut source)
        "+1,023,004,568",  #99 (line in Coconut source)
        "-1023004567.90",  #100 (line in Coconut source)
        "-1,023,004,567.90",  #101 (line in Coconut source)
        "-1023004567.90",  #102 (line in Coconut source)
        "-1,023,004,567.90",  #103 (line in Coconut source)
        "-1023004568",  #104 (line in Coconut source)
        "-1,023,004,568",  #105 (line in Coconut source)
        "-1023004568",  #106 (line in Coconut source)
        "-1,023,004,568"]  #107 (line in Coconut source)
    assert Money.rationalToDecimal(  #109 (line in Coconut source)
        DecimalConf(Money.separatorsCommaNarrownbsp), Round(), _R1  #110 (line in Coconut source)
        ) == "1\u202f023\u202f004\u202f567,90"  #111 (line in Coconut source)
    assert [  #112 (line in Coconut source)
        Money.mkSeparators("1", nothing),  #113 (line in Coconut source)
        Money.mkSeparators("\n", nothing),  #114 (line in Coconut source)
        Money.mkSeparators(",", Just("1")),  #115 (line in Coconut source)
        Money.mkSeparators(",", Just("\n")),  #116 (line in Coconut source)
        Money.mkSeparators(",", Just(",")),  #117 (line in Coconut source)
        Money.mkSeparators("\x85", nothing)  #118 (line in Coconut source)
        ] == [nothing,] * 6  #119 (line in Coconut source)
    assert Money.mkSeparators(".", Just(",")) == Just(commas)  #120 (line in Coconut source)
    assert Money.mkSeparators("٫", Just("٬")) != nothing  #121 (line in Coconut source)



def test_scale_of_decimals():  #124 (line in Coconut source)
    # 1.23 dollars is 123.00 cents
    cents = DecimalConf(decimalConf_scale=Money.scale("USD", "cent"))  #126 (line in Coconut source)
    assert (  #127 (line in Coconut source)
        Money.denseToDecimal(cents, Round(), Money.dense_("USD", Decimal("1.23")))  #128 (line in Coconut source)
        == "123.00")  #129 (line in Coconut source)
    assert Money.denseFromDecimal(cents, "USD", "123.00") == Just(  #131 (line in Coconut source)
        Money.dense_("USD", Decimal("1.23")))  #132 (line in Coconut source)



_CONFS = {  #136 (line in Coconut source)
    (plus, commas): DecimalConf(  #137 (line in Coconut source)
        Money.separatorsDotComma if commas else Money.separatorsDot, plus)  #138 (line in Coconut source)
    for plus in (False, True)  #140 (line in Coconut source)
    for commas in (False, True)}  #141 (line in Coconut source)


def test_discreteFromDecimal():  #145 (line in Coconut source)
    # (safe-money's testDiscreteFromDecimal)
    @_coconut_tco  #147 (line in Coconut source)
    def read(conf: DecimalConf, s: str):  #147 (line in Coconut source)
        return _coconut_tail_call_of(Money.discreteFromDecimal)(  #147 (line in Coconut source)
            conf, "USD", "cent", s)  #148 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(read, None, lambda: {"DecimalConf": lambda: DecimalConf, "str": lambda: str})  #147 (line in Coconut source)


    assert [read(conf, s) for conf in _CONFS.values() for s in ("0.053", "0.253")] == (  #151 (line in Coconut source)
        [nothing,] * 8)  #152 (line in Coconut source)
    small = {"0": 0, "+0": 0, "-0": 0, "0.25": 25, "+0.25": 25, "-0.25": -25}  #154 (line in Coconut source)
    assert [read(conf, s) for conf in _CONFS.values() for s in small] == [  #155 (line in Coconut source)
        Just(usd(n)) for _ in _CONFS for n in small.values()]  #156 (line in Coconut source)
    for_big = ["1023004567.89", "1,023,004,567.89"]  #158 (line in Coconut source)
    assert [  #159 (line in Coconut source)
        read(conf, sign + s) == Just(usd(int(sign + "102300456789")))  #160 (line in Coconut source)
        for (_, commas), conf in _CONFS.items()  #161 (line in Coconut source)
        for s in for_big  #162 (line in Coconut source)
        for sign in ("", "+", "-")  #163 (line in Coconut source)
        ] == [  #164 (line in Coconut source)
        commas == ("," in s) for _, commas in _CONFS for s in for_big for _ in range(3)]  #165 (line in Coconut source)



def test_malformed():  #169 (line in Coconut source)
    bad = [  #170 (line in Coconut source)
        "",  #171 (line in Coconut source)
        "-",  #172 (line in Coconut source)
        "+",  #173 (line in Coconut source)
        ".",  #174 (line in Coconut source)
        "1.",  #175 (line in Coconut source)
        ".5",  #176 (line in Coconut source)
        "1.2.3",  #177 (line in Coconut source)
        "1,23",  #178 (line in Coconut source)
        "12,3456",  #179 (line in Coconut source)
        "+-1",  #180 (line in Coconut source)
        " 1",  #181 (line in Coconut source)
        "1 ",  #182 (line in Coconut source)
        "1e3",  #183 (line in Coconut source)
        "1_0",  #184 (line in Coconut source)
        "²",  #185 (line in Coconut source)
        "١"]  #186 (line in Coconut source)
    assert [  #188 (line in Coconut source)
        Money.rationalFromDecimal(conf, s) for conf in _CONFS.values() for s in bad  #189 (line in Coconut source)
        ] == [nothing,] * (4 * len(bad))  #190 (line in Coconut source)



def test_dense():  #193 (line in Coconut source)
    price = Money.dense_("USD", Decimal("3.41"))  #194 (line in Coconut source)
    half = price * Fraction(1, 2)  #195 (line in Coconut source)
    assert half == Fraction(1, 2) * price == Money.dense_("USD", Fraction(341, 200))  #196 (line in Coconut source)
    assert half * 4 - price == price  #197 (line in Coconut source)
    assert (price + 1, 1 + price, -price, abs(-price)) == (  #198 (line in Coconut source)
        Money.dense_("USD", Decimal("4.41")),  #199 (line in Coconut source)
        Money.dense_("USD", Decimal("4.41")),  #200 (line in Coconut source)
        Money.dense_("USD", Decimal("-3.41")),  #201 (line in Coconut source)
        price)  #202 (line in Coconut source)
    assert sum([price, price]) == price * 2  #204 (line in Coconut source)
    assert price > half >= half and not price < half  #205 (line in Coconut source)
    assert sorted([price, half]) == [half, price]  #206 (line in Coconut source)
    assert Money.dense("USD", 1) == Just(Money.dense_("USD", 1))  #207 (line in Coconut source)
    assert bool(price) and not (price - price)  #208 (line in Coconut source)
    assert [  #209 (line in Coconut source)
        type(raised(f))  #210 (line in Coconut source)
        for f in [  #211 (line in Coconut source)
            lambda: price + Money.dense_("EUR", 1),  #212 (line in Coconut source)
            lambda: price < Money.dense_("EUR", 1),  #213 (line in Coconut source)
            lambda: T_any(price) + usd(1),  #214 (line in Coconut source)
            lambda: T_any(price) * 0.5,  #215 (line in Coconut source)
            lambda: T_any(price) * price,  #216 (line in Coconut source)
            lambda: Money.dense_("USD", T_any(0.1))]  #217 (line in Coconut source)
        ] == [TypeError,] * 6  #219 (line in Coconut source)
    assert price != Money.dense_("EUR", Decimal("3.41"))  #220 (line in Coconut source)



def T_any(x: T.Any) -> T.Any:  #223 (line in Coconut source)
    return x  #223 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(T_any)  #223 (line in Coconut source)


def test_discrete():  #226 (line in Coconut source)
    assert usd(2) * 4 == 4 * usd(2) == usd(8)  #227 (line in Coconut source)
    assert usd(5) + usd(6) - 1 == usd(10)  #228 (line in Coconut source)
    assert divmod(usd(17), 5) == (usd(3), usd(2))  #229 (line in Coconut source)
    assert (usd(-17) // 5, usd(-17) % 5) == (usd(-4), usd(3))  #230 (line in Coconut source)
    assert sum([usd(1), usd(2)]) == usd(3)  #231 (line in Coconut source)
    assert max([usd(1), usd(3), usd(2)]) == usd(3)  #232 (line in Coconut source)
    assert Money.denseFromDiscrete(usd(341)) == Money.dense_("USD", Decimal("3.41"))  #233 (line in Coconut source)
    assert Money.discrete("USD", None, 5) == usd(5) == Money.discrete("USD", 100, 5)  #234 (line in Coconut source)
    assert [  #235 (line in Coconut source)
        type(raised(f))  #236 (line in Coconut source)
        for f in [  #237 (line in Coconut source)
            lambda: usd(1) + Money.discrete("EUR", "cent", 1),  #238 (line in Coconut source)
            lambda: usd(1) + Money.discrete("USD", "dollar", 1),  #239 (line in Coconut source)
            lambda: usd(1) < Money.discrete("USD", "dollar", 1),  #240 (line in Coconut source)
            lambda: T_any(usd(1)) * Fraction(1, 2),  #241 (line in Coconut source)
            lambda: T_any(usd(1)) + Fraction(1, 2),  #242 (line in Coconut source)
            lambda: usd(T_any(1.5))]  #243 (line in Coconut source)
        ] == [TypeError,] * 6  #245 (line in Coconut source)



def test_discreteFromDense():  #248 (line in Coconut source)
    half = Money.dense_("USD", Fraction(341, 200))  #249 (line in Coconut source)
    assert Money.discreteFromDense(Round(), "cent", half) == (  #250 (line in Coconut source)
        usd(170), Money.dense_("USD", Fraction(1, 200)))  #251 (line in Coconut source)
    assert Money.discreteFromDense(Ceiling(), "cent", half) == (  #253 (line in Coconut source)
        usd(171), Money.dense_("USD", Fraction(-1, 200)))  #254 (line in Coconut source)
    # a milligram isn't a whole part of a troy ounce
    gold, left = Money.discreteFromDense(Floor(), "milligram", Money.dense_("XAU", 1))  #257 (line in Coconut source)
    assert gold.discreteAmount == 31103, TYPE_CHECKING or _coconut_assert_msg('gold.discreteAmount == 31103', 'gold.discreteAmount', gold.discreteAmount)  #258 (line in Coconut source)
    assert Money.denseFromDiscrete(gold) + left == Money.dense_("XAU", 1)  #259 (line in Coconut source)



def test_scales():  #262 (line in Coconut source)
    assert [  #263 (line in Coconut source)
        Money.scale(*args)  #264 (line in Coconut source)
        for args in [  #265 (line in Coconut source)
            ("USD", "cent"),  #266 (line in Coconut source)
            ("USD", "dollar"),  #267 (line in Coconut source)
            ("USD",),  #268 (line in Coconut source)
            ("KWD",),  #269 (line in Coconut source)
            ("CLF",),  #270 (line in Coconut source)
            ("XAU", "gram"),  #271 (line in Coconut source)
            ("BTC",),  #272 (line in Coconut source)
            ("XBT", "satoshi")]  #273 (line in Coconut source)
        ] == [100, 1, 100, 1000, 10000, Fraction(31103477, 1000000), 10**8, 10**8]  #275 (line in Coconut source)
    assert "XAU is not a currency with a canonical smallest unit" in str(  #276 (line in Coconut source)
        raised(lambda: Money.scale("XAU")))  #277 (line in Coconut source)
    assert "euro isn't a unit of USD" in str(raised(lambda: Money.scale("USD", "euro")))  #279 (line in Coconut source)
    assert "ABC isn't a currency" in str(raised(lambda: Money.scale("ABC", "euro")))  #280 (line in Coconut source)
    assert "more than zero" in str(raised(lambda: Money.discrete("USD", 0, 1)))  #281 (line in Coconut source)



def test_defineCurrency():  #284 (line in Coconut source)
    Money.defineCurrency("PRELUDE", {"point": 1, "half": 2}, "half")  #285 (line in Coconut source)
    assert Money.denseFromDiscrete(Money.discrete("PRELUDE", None, 3)) == Money.dense_(  #286 (line in Coconut source)
        "PRELUDE", Fraction(3, 2))  #287 (line in Coconut source)
    Money.defineCurrency("PRELUDE2", {"point": 1})  #289 (line in Coconut source)
    assert Money.scale("PRELUDE2", "point") == 1  #290 (line in Coconut source)
    assert "smallest" in str(raised(lambda: Money.scale("PRELUDE2")))  #291 (line in Coconut source)



def test_exchange():  #294 (line in Coconut source)
    rate = Money.exchangeRate_("USD", "GBP", Decimal("0.75"))  #295 (line in Coconut source)
    onward = Money.exchangeRate_("GBP", "JPY", 200)  #296 (line in Coconut source)
    ten = Money.dense_("USD", 10)  #297 (line in Coconut source)
    assert Money.exchange(rate, ten) == Money.dense_("GBP", Decimal("7.5"))  #298 (line in Coconut source)
    assert (  #299 (line in Coconut source)
        Money.exchange(Money.exchangeRateRecip(rate), Money.exchange(rate, ten)) == ten)  #300 (line in Coconut source)
    assert (andThen)(rate, onward) == Money.exchangeRate_("USD", "JPY", 150)  #302 (line in Coconut source)
    assert Money.exchangeRate("USD", "GBP", 0) == nothing  #303 (line in Coconut source)
    assert (  #304 (line in Coconut source)
        Money.exchangeRateFromDecimal(Money.defaultDecimalConf, "USD", "GBP", "0.75")  #305 (line in Coconut source)
        == Just(rate))  #306 (line in Coconut source)
    assert (  #308 (line in Coconut source)
        Money.exchangeRateFromDecimal(Money.defaultDecimalConf, "USD", "GBP", "-0.75")  #309 (line in Coconut source)
        == nothing)  #310 (line in Coconut source)
    assert Money.exchangeRateToDecimal(Money.defaultDecimalConf, Round(), rate) == "0.75"  #312 (line in Coconut source)
    assert [  #313 (line in Coconut source)
        type(raised(f))  #314 (line in Coconut source)
        for f in [  #315 (line in Coconut source)
            lambda: (andThen)(onward, rate),  #316 (line in Coconut source)
            lambda: Money.exchange(onward, T_any(ten)),  #317 (line in Coconut source)
            lambda: rate < T_any(onward)]  #318 (line in Coconut source)
        ] == [TypeError,] * 3  #320 (line in Coconut source)



def test_show_and_read():  #323 (line in Coconut source)
    third = Money.dense_("USD", Fraction(1, 3))  #324 (line in Coconut source)
    rate = Money.exchangeRate_("USD", "JPY", Fraction(5, 7))  #325 (line in Coconut source)
    assert [show(third), show(Just(usd(-123))), show(rate)] == [  #326 (line in Coconut source)
        'Dense "USD" 1%3',  #327 (line in Coconut source)
        'Just (Discrete "USD" 100%1 -123)',  #328 (line in Coconut source)
        'ExchangeRate "USD" "JPY" 5%7']  #329 (line in Coconut source)
    assert readMaybe(show(third), Dense[str]) == Just(third)  #331 (line in Coconut source)
    assert readMaybe(show(usd(-123)), Discrete[str]) == Just(usd(-123))  #332 (line in Coconut source)
    assert readMaybe(show(rate), ExchangeRate[str, str]) == Just(rate)  #333 (line in Coconut source)
    odd = Money.dense_('a"\\\n', -3)  #334 (line in Coconut source)
    assert readMaybe(f" ({show(odd)}) ", Dense[str]) == Just(odd)  #335 (line in Coconut source)
    assert readMaybe('Dense "USD" 1%0', Dense[str]) == nothing  #336 (line in Coconut source)
    assert readMaybe("HalfEven", Approximation) == Just(HalfEven())  #337 (line in Coconut source)
    assert pickle.loads(pickle.dumps(usd(3))) == usd(3)  #338 (line in Coconut source)
    assert len({usd(3), usd(3), usd(4)}) == 2  #339 (line in Coconut source)



def _nothing_lost(how: Approximation, x: Dense[str]) -> bool:  #342 (line in Coconut source)
    found, left = Money.discreteFromDense(how, 100, x)  #343 (line in Coconut source)
    return (  #344 (line in Coconut source)
        Money.denseFromDiscrete(found) + left == x  #345 (line in Coconut source)
        and abs(left) * 100 <= Money.dense_(x.denseCurrency, 1))  #346 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_nothing_lost)  #342 (line in Coconut source)


def _reads_back(x: Discrete[str]) -> bool:  #350 (line in Coconut source)
    conf = DecimalConf(Money.separatorsDotComma, decimalConf_scale=x.discreteScale)  #351 (line in Coconut source)
    return Money.discreteFromDecimal(  #352 (line in Coconut source)
        conf,  #353 (line in Coconut source)
        x.discreteCurrency,  #354 (line in Coconut source)
        x.discreteScale,  #355 (line in Coconut source)
        Money.discreteToDecimal(conf, Floor(), x)  #356 (line in Coconut source)
        ) == Just(x)  #357 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_reads_back)  #350 (line in Coconut source)


def _comes_back(rate: ExchangeRate[str, str], n: int) -> bool:  #360 (line in Coconut source)
    x = Money.dense_(rate.exchangeRateSrcCurrency, n)  #361 (line in Coconut source)
    return Money.exchange(Money.exchangeRateRecip(rate), Money.exchange(rate, x)) == x  #362 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_comes_back)  #360 (line in Coconut source)


@pytest.mark.parametrize("law", [_nothing_lost, _reads_back, _comes_back])  #365 (line in Coconut source)
def test_laws(law):  #366 (line in Coconut source)
    assert isSuccess(unIO(quickCheckWithResult(stdArgs._replace(chatty=False), law)))  #367 (line in Coconut source)
