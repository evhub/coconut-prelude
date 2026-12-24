#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x18602d5c

# Compiled with Coconut version 3.4.0-post_dev44
# This file was compiled from ../../prelude-source/tests/test_scientific.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev44', '39', True)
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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

import json  #1 (line in Coconut source)
if TYPE_CHECKING:  #2 (line in Coconut source)
    import typing as T  #2 (line in Coconut source)
else:  #2 (line in Coconut source)
    try:  #2 (line in Coconut source)
        T = _coconut.typing  #2 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #2 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #2 (line in Coconut source)
from fractions import Fraction  #3 (line in Coconut source)


from prelude import Just  #6 (line in Coconut source)
from prelude import nothing  #6 (line in Coconut source)
from prelude import Left  #6 (line in Coconut source)
from prelude import Right  #6 (line in Coconut source)
from prelude import ErrorCall  #6 (line in Coconut source)
from prelude import show  #6 (line in Coconut source)
from prelude import read  #6 (line in Coconut source)
from prelude import floor  #6 (line in Coconut source)
from prelude import ceiling  #6 (line in Coconut source)
from prelude import truncate  #6 (line in Coconut source)
from prelude import properFraction  #6 (line in Coconut source)
from prelude import toRational  #6 (line in Coconut source)
from prelude import signum  #6 (line in Coconut source)
from prelude import recip  #6 (line in Coconut source)
from prelude import Nothing  #6 (line in Coconut source)
from prelude import unIO  #6 (line in Coconut source)
from prelude import round as round_  #22 (line in Coconut source)
import prelude.Data.Aeson as A  #23 (line in Coconut source)
from prelude.Data import Binary  #24 (line in Coconut source)
import prelude.Data.ByteString.Builder.Scientific as BB  #25 (line in Coconut source)
from prelude.Data import Csv  #26 (line in Coconut source)
import prelude.Data.Text.Lazy.Builder.Scientific as TB  #27 (line in Coconut source)
from prelude.Data.ByteString.Builder import toLazyByteString  #28 (line in Coconut source)
from prelude.Data.Fixed import Pico  #29 (line in Coconut source)
from prelude.Data.Text.Lazy.Builder import toLazyText  #30 (line in Coconut source)
from prelude.Data.Int import Int8  #31 (line in Coconut source)
from prelude.Data.Int import Int64  #31 (line in Coconut source)
from prelude.Data.Maybe import fromJust  #32 (line in Coconut source)
from prelude.Data.Scientific import Scientific  #33 (line in Coconut source)
from prelude.Data.Scientific import scientific  #33 (line in Coconut source)
from prelude.Data.Scientific import normalize  #33 (line in Coconut source)
from prelude.Data.Scientific import fromFloatDigits  #33 (line in Coconut source)
from prelude.Data.Scientific import toRealFloat  #33 (line in Coconut source)
from prelude.Data.Scientific import toBoundedRealFloat  #33 (line in Coconut source)
from prelude.Data.Scientific import toBoundedInteger  #33 (line in Coconut source)
from prelude.Data.Scientific import floatingOrInteger  #33 (line in Coconut source)
from prelude.Data.Scientific import isFloating  #33 (line in Coconut source)
from prelude.Data.Scientific import isInteger  #33 (line in Coconut source)
from prelude.Data.Scientific import unsafeFromRational  #33 (line in Coconut source)
from prelude.Data.Scientific import fromRationalRepetend  #33 (line in Coconut source)
from prelude.Data.Scientific import fromRationalRepetendLimited  #33 (line in Coconut source)
from prelude.Data.Scientific import fromRationalRepetendUnlimited  #33 (line in Coconut source)
from prelude.Data.Scientific import toRationalRepetend  #33 (line in Coconut source)
from prelude.Data.Scientific import toDecimalDigits  #33 (line in Coconut source)
from prelude.Data.Scientific import formatScientific  #33 (line in Coconut source)
from prelude.Data.Scientific import scientificP  #33 (line in Coconut source)
from prelude.Data.Scientific import Exponent  #33 (line in Coconut source)
from prelude.Data.Scientific import Fixed  #33 (line in Coconut source)
from prelude.Data.Scientific import Generic  #33 (line in Coconut source)
from prelude.Data.Word import Word8  #54 (line in Coconut source)
from prelude.Numeric import floatToDigits  #55 (line in Coconut source)
from prelude.Numeric.Natural import Natural  #56 (line in Coconut source)
from prelude.Test.QuickCheck import isSuccess  #57 (line in Coconut source)
from prelude.Test.QuickCheck import quickCheckResult  #57 (line in Coconut source)
from prelude.Text.ParserCombinators.ReadP import readP_to_S  #58 (line in Coconut source)
from prelude.tests.helpers import raised  #59 (line in Coconut source)

sci = _coconut_complex_partial(read, {1: Scientific}, 2, ())  #61 (line in Coconut source)

samples = [  #63 (line in Coconut source)
    Scientific(c, e)  #64 (line in Coconut source)
    for c in (0, 1, -1, 5, -5, 10, 25, -25, 1500, -999, 123456789)  #65 (line in Coconut source)
    for e in (-10, -3, -2, -1, 0, 1, 4)]  #66 (line in Coconut source)


def test_syntax() -> None:  #70 (line in Coconut source)
    assert sci("19.99") == scientific(1999, -2)  #71 (line in Coconut source)
    assert sci(" ( ((  -1.0e+3 ) ))") == -1000  #72 (line in Coconut source)
    assert sci("3") == 3 and sci("+2") == 2  #73 (line in Coconut source)
# a float would lose most of these digits
    assert (  #75 (line in Coconut source)
        sci("3.14159265358979323846264338327950288").coefficient  #76 (line in Coconut source)
        == 314159265358979323846264338327950288)  #77 (line in Coconut source)
    assert ([  #79 (line in Coconut source)
            (isinstance)(raised(_coconut_implicit_lambda(lambda _=None: sci(s))), ValueError)  #81 (line in Coconut source)
            for s in ("", "1.", ".5", "1.2e", "e3")]  #82 (line in Coconut source)
        == [True,] * 5)  #84 (line in Coconut source)
    assert readP_to_S(scientificP, "3") == [(3, ""),]  #86 (line in Coconut source)
    assert readP_to_S(scientificP, "3.0e2") == [(3, "e2"), (300, "")]  #87 (line in Coconut source)
    assert readP_to_S(scientificP, "-3.0e-2") == [(-3, "e-2"), (Scientific(-3, -2), "")]  #88 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_syntax)  #70 (line in Coconut source)


def test_show() -> None:  #91 (line in Coconut source)
    cases = [  #92 (line in Coconut source)
        ("0", "0.0"), ("1", "1.0"), ("-1", "-1.0"), ("0.1", "0.1"), ("0.01", "1.0e-2"), ("1234567", "1234567.0"),  #93 (line in Coconut source)
        ("12345678", "1.2345678e7"), ("6.022e23", "6.022e23"), ("1500e-2", "15.0"), ("-0.00015", "-1.5e-4")]  #94 (line in Coconut source)
    assert [show(sci(s)) for s, _ in cases] == [shown for _, shown in cases]  #96 (line in Coconut source)
    assert (  #97 (line in Coconut source)
        show(Just(Scientific(-1))) == "Just (-1.0)"  #98 (line in Coconut source)
        and show(Just(Scientific(0))) == "Just 0.0")  #99 (line in Coconut source)
    assert all((sci(show(x)) == x for x in samples))  #101 (line in Coconut source)
# as show writes a float
    floats = [  #103 (line in Coconut source)
        0.0, 1.0, 0.1, 123.456, 1e7, 9999999.0, 1.5e-9, 5e-324, 1.7976931348623157e308]  #104 (line in Coconut source)
    assert [show(fromFloatDigits(x)) for x in floats] == [show(x) for x in floats]  #106 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_show)  #91 (line in Coconut source)


def test_format() -> None:  #109 (line in Coconut source)
    x = sci("1234.5678")  #110 (line in Coconut source)
    assert formatScientific(Exponent(), nothing, x) == "1.2345678e3"  #111 (line in Coconut source)
    assert [formatScientific(Exponent(), Just(n), x) for n in (0, 1, 3)] == [  #112 (line in Coconut source)
        "1.2e3", "1.2e3", "1.235e3"]  #113 (line in Coconut source)
    assert [formatScientific(Fixed(), Just(n), x) for n in (0, 1, 3)] == [  #115 (line in Coconut source)
        "1235", "1234.6", "1234.568"]  #116 (line in Coconut source)
    assert formatScientific(Fixed(), nothing, sci("1.5e-9")) == "0.0000000015"  #118 (line in Coconut source)
    assert formatScientific(Fixed(), nothing, sci("-1e12")) == "-1000000000000.0"  #119 (line in Coconut source)
    assert formatScientific(Generic(), Just(2), sci("99.999")) == "100.00"  #120 (line in Coconut source)
    assert toDecimalDigits(sci("12.50")) == ([1, 2, 5], 2)  #121 (line in Coconut source)
    assert toDecimalDigits(Scientific(0, 5)) == ([0,], 0)  #122 (line in Coconut source)
    assert ([  #123 (line in Coconut source)
            toDecimalDigits(fromFloatDigits(x)) == floatToDigits(10, x)  #125 (line in Coconut source)
            for x in (1.5, 1e100, 2e-7)]  #126 (line in Coconut source)
        == [True,] * 3)  #128 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_format)  #109 (line in Coconut source)


def test_comparing() -> None:  #132 (line in Coconut source)
    pairs = [(x, y) for x in samples for y in samples]  #133 (line in Coconut source)
    exactly = [(Fraction(x), Fraction(y)) for x, y in pairs]  #134 (line in Coconut source)
    assert [x == y for x, y in pairs] == [x == y for x, y in exactly]  #135 (line in Coconut source)
    assert [x < y for x, y in pairs] == [x < y for x, y in exactly]  #136 (line in Coconut source)
    assert [x >= y for x, y in pairs] == [x >= y for x, y in exactly]  #137 (line in Coconut source)
    assert [hash(x) for x in samples] == [hash(Fraction(x)) for x in samples]  #138 (line in Coconut source)
# with Python's other numbers
    assert (  #140 (line in Coconut source)
        Scientific(15, -1) == 1.5  #141 (line in Coconut source)
        and Scientific(1, -1) == Fraction(1, 10)  #142 (line in Coconut source)
        and Scientific(1, 2) == 100)  #143 (line in Coconut source)
    assert (  #145 (line in Coconut source)
        Scientific(1, -1) != 0.1  #146 (line in Coconut source)
        and Scientific(1) < float("inf")  #147 (line in Coconut source)
        and Scientific(1) != "1")  #148 (line in Coconut source)
    assert {Scientific(100): "x"}[Scientific(1, 2)] == "x"  #150 (line in Coconut source)
    assert (lambda x: (x.coefficient, x.base10Exponent) == (  #151 (line in Coconut source)
        15, 0))(  #152 (line in Coconut source)
        normalize(Scientific(1500, -2)))  #151 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_comparing)  #132 (line in Coconut source)


def test_arithmetic() -> None:  #156 (line in Coconut source)
    pairs = [(x, y) for x in samples for y in samples]  #157 (line in Coconut source)
    assert all((Fraction(x + y) == Fraction(x) + Fraction(y) for x, y in pairs))  #158 (line in Coconut source)
    assert all((Fraction(x - y) == Fraction(x) - Fraction(y) for x, y in pairs))  #159 (line in Coconut source)
    assert all((Fraction(x * y) == Fraction(x) * Fraction(y) for x, y in pairs))  #160 (line in Coconut source)
    assert all(  #161 (line in Coconut source)
        (x // y == Fraction(x) // Fraction(y) and x % y == Fraction(x) % Fraction(y)  #162 (line in Coconut source)
        for x, y in pairs  #163 (line in Coconut source)
        if y))  #164 (line in Coconut source)
    assert sci("19.99") * 3 == sci("59.97")  #166 (line in Coconut source)
    assert (  #167 (line in Coconut source)
        sci("1") / 8 == sci("0.125")  #168 (line in Coconut source)
        and 1 / sci("0.25") == 4  #169 (line in Coconut source)
        and recip(sci("2")) == sci("0.5"))  #170 (line in Coconut source)
    assert (  #172 (line in Coconut source)
        sci("0.1") + 0.2 == sci("0.3")  #173 (line in Coconut source)
        and 1 - sci("0.1") == sci("0.9")  #174 (line in Coconut source)
        and sum([sci("0.1"),] * 10) == 1)  #175 (line in Coconut source)
    assert (  #177 (line in Coconut source)
        sci("0.5") + Fraction(1, 3) == Fraction(5, 6)  #178 (line in Coconut source)
        and Fraction(1, 3) * sci("0.5") == Fraction(1, 6))  #179 (line in Coconut source)
    assert sci("1.5")**2 == sci("2.25") and sci("2")**-2 == sci("0.25")  #181 (line in Coconut source)
    assert abs(sci("-1.5")) == sci("1.5") and signum(sci("-1.5")) == -1  #182 (line in Coconut source)
    assert (isinstance)(raised(_coconut_implicit_lambda(lambda _=None: sci("1") / 3)), ErrorCall)  #183 (line in Coconut source)
    assert (isinstance)(raised(_coconut_implicit_lambda(lambda _=None: sci("1") / 0)), ZeroDivisionError)  #184 (line in Coconut source)
    assert (isinstance)(raised(_coconut_implicit_lambda(lambda _=None: sci("1") + "x")), TypeError)  #185 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_arithmetic)  #156 (line in Coconut source)


def test_rounding() -> None:  #188 (line in Coconut source)
    assert [floor(x) for x in samples] == [floor(Fraction(x)) for x in samples]  #189 (line in Coconut source)
    assert [ceiling(x) for x in samples] == [ceiling(Fraction(x)) for x in samples]  #190 (line in Coconut source)
    assert [truncate(x) for x in samples] == [truncate(Fraction(x)) for x in samples]  #191 (line in Coconut source)
    assert [round_(x) for x in samples] == [round_(Fraction(x)) for x in samples]  #192 (line in Coconut source)
    assert properFraction(sci("-3.25")) == (-3, sci("-0.25"))  #193 (line in Coconut source)
    assert (  #194 (line in Coconut source)
        round(sci("2.675"), 2) == sci("2.68")  #195 (line in Coconut source)
        and round(sci("1234"), -2) == 1200  #196 (line in Coconut source)
        and round(sci("1.5"), 5) == sci("1.5"))  #197 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_rounding)  #188 (line in Coconut source)


def test_enormous_exponents() -> None:  #201 (line in Coconut source)
    huge, tiny = sci("1e1000000000"), sci("1e-1000000000")  #202 (line in Coconut source)
    assert huge > 1 > tiny > 0 > -tiny > -huge  #203 (line in Coconut source)
    assert (  #204 (line in Coconut source)
        huge != tiny  #205 (line in Coconut source)
        and huge == sci("10e999999999")  #206 (line in Coconut source)
        and hash(huge) == hash(sci("10e999999999")))  #207 (line in Coconut source)
    assert [(floor(x), ceiling(x), round_(x), truncate(x)) for x in (tiny, -tiny)] == [  #209 (line in Coconut source)
        (0, 1, 0, 0), (-1, 0, 0, 0)]  #210 (line in Coconut source)
    assert huge * tiny == 1 and huge / huge == 1 and show(huge) == "1.0e1000000000"  #212 (line in Coconut source)
    assert toRealFloat(huge) == float("inf") and toRealFloat(-tiny) == 0  #213 (line in Coconut source)
    assert toBoundedInteger(Int64, huge) == nothing  #214 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_enormous_exponents)  #201 (line in Coconut source)


def test_floats() -> None:  #217 (line in Coconut source)
    floats = [  #218 (line in Coconut source)
        0.0,  #219 (line in Coconut source)
        0.1,  #220 (line in Coconut source)
        1.5,  #221 (line in Coconut source)
        -2.5,  #222 (line in Coconut source)
        1e22,  #223 (line in Coconut source)
        1.7976931348623157e308,  #224 (line in Coconut source)
        5e-324,  #225 (line in Coconut source)
        2.2250738585072014e-308,  #226 (line in Coconut source)
        1 / 3]  #227 (line in Coconut source)
    assert [toRealFloat(fromFloatDigits(x)) for x in floats] == floats  #229 (line in Coconut source)
    assert fromFloatDigits(0.1) == Scientific(1, -1)  #230 (line in Coconut source)
    assert (isinstance)(raised(_coconut_implicit_lambda(lambda _=None: fromFloatDigits(float("nan")))), ErrorCall)  #231 (line in Coconut source)
    assert toBoundedRealFloat(sci("1e400")) == Left(float("inf")) and toBoundedRealFloat(sci("-1e400")) == Left(  #232 (line in Coconut source)
        float("-inf"))  #233 (line in Coconut source)
    assert toBoundedRealFloat(sci("1.9e308")) == Right(float("inf"))  #235 (line in Coconut source)
    assert (  #236 (line in Coconut source)
        toBoundedRealFloat(sci("1e-400")) == Left(0.0)  #237 (line in Coconut source)
        and toBoundedRealFloat(Scientific(0, 1000)) == Right(0.0))  #238 (line in Coconut source)
    assert float(sci("0.1")) == 0.1 and toRational(sci("0.1")) == Fraction(1, 10)  #240 (line in Coconut source)
    def _coconut_lambda_0(x: float):  #242 (line in Coconut source)
        return toRealFloat(fromFloatDigits(x)) == x  #242 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_0, None,  #241 (line in Coconut source)
        lambda: {"float": lambda: float})  #242 (line in Coconut source)



    assert isSuccess(  #241 (line in Coconut source)
        unIO(quickCheckResult(_coconut_lambda_0)))  #242 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_floats)  #217 (line in Coconut source)


def test_integers() -> None:  #246 (line in Coconut source)
    assert [isInteger(sci(s)) for s in ("1", "1.0", "1.5", "1e3", "100e-2", "1e-1")] == [  #247 (line in Coconut source)
        True, True, False, True, True, False]  #248 (line in Coconut source)
    assert isFloating(sci("0.5"))  #250 (line in Coconut source)
    assert (  #251 (line in Coconut source)
        floatingOrInteger(sci("12e1")) == Right(120)  #252 (line in Coconut source)
        and floatingOrInteger(sci("1.5")) == Left(1.5))  #253 (line in Coconut source)
    assert (  #255 (line in Coconut source)
        toBoundedInteger(Word8, sci("255")) == Just(255)  #256 (line in Coconut source)
        and toBoundedInteger(Word8, sci("256")) == nothing)  #257 (line in Coconut source)
    assert (  #259 (line in Coconut source)
        toBoundedInteger(Int8, sci("-128")) == Just(-128)  #260 (line in Coconut source)
        and toBoundedInteger(Int8, sci("1.5")) == nothing)  #261 (line in Coconut source)
    assert (  #263 (line in Coconut source)
        toBoundedInteger(Int64, Scientific(2**63)) == nothing  #264 (line in Coconut source)
        and toBoundedInteger(Int64, Scientific(0, 1000)) == Just(0))  #265 (line in Coconut source)
    assert (  #267 (line in Coconut source)
        toBoundedInteger(Natural, sci("-1")) == nothing  #268 (line in Coconut source)
        and toBoundedInteger(int, sci("1e30")) == Just(10**30))  #269 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_integers)  #246 (line in Coconut source)


def test_repeating_decimals() -> None:  #273 (line in Coconut source)
    assert fromRationalRepetend(nothing, Fraction(1, 28)) == Right(  #274 (line in Coconut source)
        (sci("0.03571428"), Just(2)))  #275 (line in Coconut source)
    assert fromRationalRepetend(Just(4), Fraction(1, 28)) == Left(  #277 (line in Coconut source)
        (sci("0.035"), Fraction(1, 1400)))  #278 (line in Coconut source)
    assert fromRationalRepetendLimited(3, Fraction(-1, 8)) == Left(  #280 (line in Coconut source)
        (sci("-0.12"), Fraction(-1, 200)))  #281 (line in Coconut source)
    assert fromRationalRepetendLimited(4, Fraction(-1, 8)) == Right(  #283 (line in Coconut source)
        (sci("-0.125"), nothing))  #284 (line in Coconut source)
    assert fromRationalRepetendUnlimited(Fraction(4, 3)) == (sci("1.3"), Just(0))  #286 (line in Coconut source)
    assert fromRationalRepetendUnlimited(5) == (5, nothing)  #287 (line in Coconut source)
    assert unsafeFromRational(Fraction(3, 8)) == sci("0.375")  #288 (line in Coconut source)
    assert (isinstance)(raised(_coconut_implicit_lambda(lambda _=None: unsafeFromRational(Fraction(1, 3)))), ErrorCall)  #289 (line in Coconut source)
    assert ([  #290 (line in Coconut source)
            (isinstance)(raised(_coconut_implicit_lambda(lambda _=None: toRationalRepetend(sci("0.12"), n))), ErrorCall)  #292 (line in Coconut source)
            for n in (-1, 2)]  #293 (line in Coconut source)
        == [True, True])  #295 (line in Coconut source)

    @_coconut_tco  #298 (line in Coconut source)
    def restored(limit: int, x: Fraction) -> Fraction:  #298 (line in Coconut source)
        _coconut_case_match_to_0 = fromRationalRepetend(Just(limit), x)  #299 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #300 (line in Coconut source)
        if TYPE_CHECKING:  #300 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #300 (line in Coconut source)
            _coconut_match_set_name_s = _coconut_sentinel  #300 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_sentinel  #300 (line in Coconut source)
            s = _coconut_sentinel  #300 (line in Coconut source)
            rest = _coconut_sentinel  #300 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Left):  #300 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Left, 'Left', 1)  # type: _coconut_matched_fields  #300 (line in Coconut source)
            if _coconut_match_temp_0 is not None:  #300 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_temp_0[0]  #300 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_1) == 2):  #300 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_1[0]  #300 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_match_temp_1[1]  #300 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #300 (line in Coconut source)
        if _coconut_case_match_check_0:  #300 (line in Coconut source)
            s = _coconut_match_set_name_s  #300 (line in Coconut source)
            rest = _coconut_match_set_name_rest  #300 (line in Coconut source)
        if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #300 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case Left((s, rest)) = Fraction(s) + rest\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #300 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #300 (line in Coconut source)
            return Fraction(s) + rest  #300 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #301 (line in Coconut source)
            if TYPE_CHECKING:  #301 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #301 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_sentinel  #301 (line in Coconut source)
                _coconut_match_set_name_start = _coconut_sentinel  #301 (line in Coconut source)
                s = _coconut_sentinel  #301 (line in Coconut source)
                start = _coconut_sentinel  #301 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, Right):  #301 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_fields(_coconut_case_match_to_0, Right, 'Right', 1)  # type: _coconut_matched_fields  #301 (line in Coconut source)
                if _coconut_match_temp_2 is not None:  #301 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_temp_2[0]  #301 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list) or _coconut.isinstance(_coconut_match_temp_3, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_3) == 2):  #301 (line in Coconut source)
                        _coconut_match_set_name_s = _coconut_match_temp_3[0]  #301 (line in Coconut source)
                        _coconut_match_temp_4 = _coconut_match_temp_3[1]  #301 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_4, Just):  #301 (line in Coconut source)
                            _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, Just, 'Just', 1)  # type: _coconut_matched_fields  #301 (line in Coconut source)
                            if _coconut_match_temp_5 is not None:  #301 (line in Coconut source)
                                _coconut_match_set_name_start = _coconut_match_temp_5[0]  #301 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #301 (line in Coconut source)
            if _coconut_case_match_check_0:  #301 (line in Coconut source)
                s = _coconut_match_set_name_s  #301 (line in Coconut source)
                start = _coconut_match_set_name_start  #301 (line in Coconut source)
            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_3, _coconut.str_like_types)):  #301 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case Right((s, Just(start))) = toRationalRepetend(s, start)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #301 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #301 (line in Coconut source)
                return _coconut_tail_call_of(toRationalRepetend)(s, start)  #301 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #302 (line in Coconut source)
            if TYPE_CHECKING:  #302 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #302 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_sentinel  #302 (line in Coconut source)
                s = _coconut_sentinel  #302 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, Right):  #302 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_fields(_coconut_case_match_to_0, Right, 'Right', 1)  # type: _coconut_matched_fields  #302 (line in Coconut source)
                if _coconut_match_temp_6 is not None:  #302 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_temp_6[0]  #302 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list) or _coconut.isinstance(_coconut_match_temp_7, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_7) == 2):  #302 (line in Coconut source)
                        _coconut_match_set_name_s = _coconut_match_temp_7[0]  #302 (line in Coconut source)
                        _coconut_match_temp_8 = _coconut_match_temp_7[1]  #302 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_8, Nothing):  #302 (line in Coconut source)
                            _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_8, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #302 (line in Coconut source)
                            if _coconut_match_temp_9 is not None:  #302 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #302 (line in Coconut source)
            if _coconut_case_match_check_0:  #302 (line in Coconut source)
                s = _coconut_match_set_name_s  #302 (line in Coconut source)
            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_7, _coconut.str_like_types)):  #302 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case Right((s, Nothing())) = Fraction(s)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #302 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #302 (line in Coconut source)
                return _coconut_tail_call_of(Fraction)(s)  #302 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #299 (line in Coconut source)
            if TYPE_CHECKING:  #299 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #299 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Left, 1)[0] or Left) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #299 (line in Coconut source)
                    _coconut.match_already_handled()  #299 (line in Coconut source)
                elif _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #299 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_0)  #299 (line in Coconut source)
                    _coconut_exhaustiveness_field_0 = _coconut.fields_of(Left)(_coconut_case_match_to_0)[0]  #299 (line in Coconut source)
                    if _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.tuple) and _coconut.len(_coconut_exhaustiveness_field_0) == 2:  #299 (line in Coconut source)
                        _coconut.match_already_handled()  #299 (line in Coconut source)
                    else:  #299 (line in Coconut source)
                        _coconut.match_must_be_total(_coconut.tuple_leftover(_coconut_exhaustiveness_field_0, _coconut_exhaustiveness_field_0 if not _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #299 (line in Coconut source)
                        _coconut.match_unhandled(_coconut_exhaustiveness_field_0)  #299 (line in Coconut source)
                elif _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #299 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_0)  #299 (line in Coconut source)
                    _coconut_exhaustiveness_field_1 = _coconut.fields_of(Right)(_coconut_case_match_to_0)[0]  #299 (line in Coconut source)
                    if _coconut.isinstance(_coconut_exhaustiveness_field_1, _coconut.tuple) and _coconut.len(_coconut_exhaustiveness_field_1) == 2:  #299 (line in Coconut source)
                        _coconut_exhaustiveness_field_2 = _coconut_exhaustiveness_field_1[1]  #299 (line in Coconut source)
                        if _coconut.isinstance(_coconut_exhaustiveness_field_2, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_exhaustiveness_field_2, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #299 (line in Coconut source)
                            _coconut.match_already_handled()  #299 (line in Coconut source)
                        else:  #299 (line in Coconut source)
                            _coconut.match_must_be_total(_coconut_exhaustiveness_field_2)  #299 (line in Coconut source)
                            _coconut.match_unhandled(_coconut_exhaustiveness_field_2)  #299 (line in Coconut source)
                    else:  #299 (line in Coconut source)
                        _coconut.match_must_be_total(_coconut.tuple_leftover(_coconut_exhaustiveness_field_1, _coconut_exhaustiveness_field_1 if not _coconut.isinstance(_coconut_exhaustiveness_field_1, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #299 (line in Coconut source)
                        _coconut.match_unhandled(_coconut_exhaustiveness_field_1)  #299 (line in Coconut source)
                else:  #299 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_0)  #299 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_0)  #299 (line in Coconut source)

        raise _coconut_MatchError('match fromRationalRepetend(Just(limit), x):', _coconut_case_match_to_0)  #299 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(restored, None, lambda: {"int": lambda: int, "Fraction": lambda: Fraction})  #298 (line in Coconut source)


    fractions = [Fraction(n, d) for n in (-7, 0, 1, 22, 100) for d in range(1, 60)]  #304 (line in Coconut source)
    assert all(  #305 (line in Coconut source)
        (restored(limit, x) == x for x in fractions for limit in (0, 1, 2, 5, 20, 100)))  #306 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_repeating_decimals)  #273 (line in Coconut source)


def test_builders() -> None:  #310 (line in Coconut source)
    x = sci("6.022e23")  #311 (line in Coconut source)
    assert toLazyText(TB.scientificBuilder(x)) == "6.022e23"  #312 (line in Coconut source)
    assert (  #313 (line in Coconut source)
        toLazyByteString(BB.formatScientificBuilder(Fixed(), Just(1), sci("2.25")))  #314 (line in Coconut source)
        == b"2.2")  #315 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_builders)  #310 (line in Coconut source)


def test_binary() -> None:  #319 (line in Coconut source)
    assert [Binary.decode(Scientific, Binary.encode(x)) for x in samples] == samples  #320 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_binary)  #319 (line in Coconut source)


long_pi = "3.14159265358979323846264338327950288"  #323 (line in Coconut source)


def test_json() -> None:  #326 (line in Coconut source)
# numbers keep their digits
    assert A.decode(Scientific, long_pi) == Just(sci(long_pi))  #328 (line in Coconut source)
    assert (  #329 (line in Coconut source)
        A.decode(Scientific, "0.1") == Just(sci("0.1"))  #330 (line in Coconut source)
        and A.decode(Scientific, "12") == Just(Scientific(12)))  #331 (line in Coconut source)
    assert A.decode(A.Value, f"[1, 1.5, {long_pi}, 1e400, 0.0, 1e-400]") == Just(  #333 (line in Coconut source)
        A.Array((  #334 (line in Coconut source)
                A.Number(1),  #336 (line in Coconut source)
                A.Number(1.5),  #337 (line in Coconut source)
                A.Number(sci(long_pi)),  #338 (line in Coconut source)
                A.Number(sci("1e400")),  #339 (line in Coconut source)
                A.Number(0.0),  #340 (line in Coconut source)
                A.Number(sci("1e-400")))))  #341 (line in Coconut source)
    unchanged = [  #345 (line in Coconut source)
        long_pi, "1.0e-400", "1.5", "120", "1.0e2000",  #346 (line in Coconut source)
        f'{{"a":[{long_pi},"é",null,[],{{}}],"b":true}}', "0.1", "1e+22"]  #347 (line in Coconut source)
    assert (  #349 (line in Coconut source)
        [A.encode(fromJust(A.decode(A.Value, s))).decode() for s in unchanged]  #350 (line in Coconut source)
        == unchanged)  #351 (line in Coconut source)
    assert (  #353 (line in Coconut source)
        A.encode([Scientific(12, 1), sci("0.25"), Scientific(150, -1)])  #354 (line in Coconut source)
        == b"[120,0.25,15]")  #355 (line in Coconut source)
    assert A.encode({sci("0.25"): sci(long_pi)}) == f'{{"0.25":{long_pi}}}'.encode()  #357 (line in Coconut source)
    assert A.decode(T.Dict[Scientific, int], '{"0.25": 1}') == Just({sci("0.25"): 1})  #358 (line in Coconut source)
# indented in the same way as json.dumps does it
    pretty = '{"a": [1, {"b": [], "c": "x"}], "d": 0.5}'  #360 (line in Coconut source)
    exactly = A.encodePretty(  #361 (line in Coconut source)
        fromJust(A.decode(A.Value, pretty.replace("0.5", long_pi))), 2)  #362 (line in Coconut source)
    assert exactly.decode().replace(long_pi, "0.5") == json.dumps(  #364 (line in Coconut source)
        json.loads(pretty), indent=2)  #365 (line in Coconut source)
# as other types
    assert (  #368 (line in Coconut source)
        A.decode(float, long_pi) == Just(3.141592653589793)  #369 (line in Coconut source)
        and A.decode(T.Any, long_pi) == Just(3.141592653589793))  #370 (line in Coconut source)
    assert A.decode(int, "1.0e3") == Just(1000) and A.decode(int, "12345678901234567890.0") == Just(  #372 (line in Coconut source)
        12345678901234567890)  #373 (line in Coconut source)
    assert A.decode(Pico, "0.123456789012") == Just(Pico("0.123456789012"))  #375 (line in Coconut source)
    assert A.encode(Pico("123456789.123456789012")) == b"1.23456789123456789012e8"  #376 (line in Coconut source)
# numbers that would take up all of the memory
    assert [A.decode(tp, "1e1000000000") for tp in (int, Pico)] == [nothing, nothing]  #378 (line in Coconut source)
    assert (((lambda _: "exponent 1000000000" in _) if TYPE_CHECKING else _coconut_implicit_lambda(lambda _=None: "exponent 1000000000" in _)))(A.eitherDecode(int, "1e1000000000").x)  #379 (line in Coconut source)
    assert A.decode(int, "1e-1000000000") == nothing and A.decode(Scientific, "1e1000000000") == Just(  #380 (line in Coconut source)
        Scientific(1, 10**9))  #381 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_json)  #326 (line in Coconut source)


def test_csv() -> None:  #385 (line in Coconut source)
    assert Csv.parseField(Scientific, " 1.50 ") == Right(sci("1.5"))  #386 (line in Coconut source)
    assert Csv.parseField(Scientific, "x") == Left('expected Scientific, got "x"')  #387 (line in Coconut source)
    assert Csv.toField(sci("0.1")) == "0.1"  #388 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_csv)  #385 (line in Coconut source)
