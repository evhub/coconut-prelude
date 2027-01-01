#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x4feca72c

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../prelude-source/tests/test_scientific.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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

import json  #1 (line in Coconut source)
if TYPE_CHECKING:  #2 (line in Coconut source)
    import typing as T  #2 (line in Coconut source)
else:  #2 (line in Coconut source)
    try:  #2 (line in Coconut source)
        T = _coconut.typing  #2 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #2 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #2 (line in Coconut source)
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
import prelude.Data.Binary as Binary  #24 (line in Coconut source)
import prelude.Data.ByteString.Builder.Scientific as BB  #25 (line in Coconut source)
import prelude.Data.Csv as Csv  #26 (line in Coconut source)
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
    assert (  #79 (line in Coconut source)
        [(_coconut.isinstance)(  #80 (line in Coconut source)
            raised(_coconut_implicit_lambda(lambda _=None: sci(s))), ValueError)  #81 (line in Coconut source)
            for s in ("", "1.", ".5", "1.2e", "e3")]  #82 (line in Coconut source)
        == [True,] * 5)  #84 (line in Coconut source)
    assert readP_to_S(scientificP, "3") == [(3, ""),]  #86 (line in Coconut source)
    assert readP_to_S(scientificP, "3.0e2") == [(3, "e2"), (300, "")]  #87 (line in Coconut source)
    assert readP_to_S(scientificP, "-3.0e-2") == [(-3, "e-2"), (Scientific(-3, -2), "")]  #88 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_syntax)  #70 (line in Coconut source)


def test_show() -> None:  #91 (line in Coconut source)
    cases = [  #92 (line in Coconut source)
        ("0", "0.0"),  #93 (line in Coconut source)
        ("1", "1.0"),  #94 (line in Coconut source)
        ("-1", "-1.0"),  #95 (line in Coconut source)
        ("0.1", "0.1"),  #96 (line in Coconut source)
        ("0.01", "1.0e-2"),  #97 (line in Coconut source)
        ("1234567", "1234567.0"),  #98 (line in Coconut source)
        ("12345678", "1.2345678e7"),  #99 (line in Coconut source)
        ("6.022e23", "6.022e23"),  #100 (line in Coconut source)
        ("1500e-2", "15.0"),  #101 (line in Coconut source)
        ("-0.00015", "-1.5e-4")]  #102 (line in Coconut source)
    assert [show(sci(s)) for s, _ in cases] == [shown for _, shown in cases]  #104 (line in Coconut source)
    assert (  #105 (line in Coconut source)
        show(Just(Scientific(-1))) == "Just (-1.0)"  #106 (line in Coconut source)
        and show(Just(Scientific(0))) == "Just 0.0")  #107 (line in Coconut source)
    assert all((sci(show(x)) == x for x in samples))  #109 (line in Coconut source)
    # as show writes a float
    floats = [  #111 (line in Coconut source)
        0.0, 1.0, 0.1, 123.456, 1e7, 9999999.0, 1.5e-9, 5e-324, 1.7976931348623157e308]  #112 (line in Coconut source)
    assert [show(fromFloatDigits(x)) for x in floats] == [show(x) for x in floats]  #114 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_show)  #91 (line in Coconut source)


def test_format() -> None:  #117 (line in Coconut source)
    x = sci("1234.5678")  #118 (line in Coconut source)
    assert formatScientific(Exponent(), nothing, x) == "1.2345678e3"  #119 (line in Coconut source)
    assert [formatScientific(Exponent(), Just(n), x) for n in (0, 1, 3)] == [  #120 (line in Coconut source)
        "1.2e3", "1.2e3", "1.235e3"]  #121 (line in Coconut source)
    assert [formatScientific(Fixed(), Just(n), x) for n in (0, 1, 3)] == [  #123 (line in Coconut source)
        "1235", "1234.6", "1234.568"]  #124 (line in Coconut source)
    assert formatScientific(Fixed(), nothing, sci("1.5e-9")) == "0.0000000015"  #126 (line in Coconut source)
    assert formatScientific(Fixed(), nothing, sci("-1e12")) == "-1000000000000.0"  #127 (line in Coconut source)
    assert formatScientific(Generic(), Just(2), sci("99.999")) == "100.00"  #128 (line in Coconut source)
    assert toDecimalDigits(sci("12.50")) == ([1, 2, 5], 2)  #129 (line in Coconut source)
    assert toDecimalDigits(Scientific(0, 5)) == ([0,], 0)  #130 (line in Coconut source)
    assert ([  #131 (line in Coconut source)
            toDecimalDigits(fromFloatDigits(x)) == floatToDigits(10, x)  #133 (line in Coconut source)
            for x in (1.5, 1e100, 2e-7)]  #134 (line in Coconut source)
        == [True,] * 3)  #136 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_format)  #117 (line in Coconut source)


def test_comparing() -> None:  #140 (line in Coconut source)
    pairs = [(x, y) for x in samples for y in samples]  #141 (line in Coconut source)
    exactly = [(Fraction(x), Fraction(y)) for x, y in pairs]  #142 (line in Coconut source)
    assert [x == y for x, y in pairs] == [x == y for x, y in exactly]  #143 (line in Coconut source)
    assert [x < y for x, y in pairs] == [x < y for x, y in exactly]  #144 (line in Coconut source)
    assert [x >= y for x, y in pairs] == [x >= y for x, y in exactly]  #145 (line in Coconut source)
    assert [hash(x) for x in samples] == [hash(Fraction(x)) for x in samples]  #146 (line in Coconut source)
    # with Python's other numbers
    assert (  #148 (line in Coconut source)
        Scientific(15, -1) == 1.5  #149 (line in Coconut source)
        and Scientific(1, -1) == Fraction(1, 10)  #150 (line in Coconut source)
        and Scientific(1, 2) == 100)  #151 (line in Coconut source)
    assert (  #153 (line in Coconut source)
        Scientific(1, -1) != 0.1  #154 (line in Coconut source)
        and Scientific(1) < float("inf")  #155 (line in Coconut source)
        and Scientific(1) != "1")  #156 (line in Coconut source)
    assert {Scientific(100): "x"}[Scientific(1, 2)] == "x"  #158 (line in Coconut source)
    assert (lambda x: (x.coefficient, x.base10Exponent) == (  #159 (line in Coconut source)
        15, 0))(  #160 (line in Coconut source)
        normalize(Scientific(1500, -2)))  #159 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_comparing)  #140 (line in Coconut source)


def test_arithmetic() -> None:  #164 (line in Coconut source)
    pairs = [(x, y) for x in samples for y in samples]  #165 (line in Coconut source)
    assert all((Fraction(x + y) == Fraction(x) + Fraction(y) for x, y in pairs))  #166 (line in Coconut source)
    assert all((Fraction(x - y) == Fraction(x) - Fraction(y) for x, y in pairs))  #167 (line in Coconut source)
    assert all((Fraction(x * y) == Fraction(x) * Fraction(y) for x, y in pairs))  #168 (line in Coconut source)
    assert all(  #169 (line in Coconut source)
        (x // y == Fraction(x) // Fraction(y) and x % y == Fraction(x) % Fraction(y)  #170 (line in Coconut source)
        for x, y in pairs  #171 (line in Coconut source)
        if y))  #172 (line in Coconut source)
    assert sci("19.99") * 3 == sci("59.97")  #174 (line in Coconut source)
    assert (  #175 (line in Coconut source)
        sci("1") / 8 == sci("0.125")  #176 (line in Coconut source)
        and 1 / sci("0.25") == 4  #177 (line in Coconut source)
        and recip(sci("2")) == sci("0.5"))  #178 (line in Coconut source)
    assert (  #180 (line in Coconut source)
        sci("0.1") + 0.2 == sci("0.3")  #181 (line in Coconut source)
        and 1 - sci("0.1") == sci("0.9")  #182 (line in Coconut source)
        and sum([sci("0.1"),] * 10) == 1)  #183 (line in Coconut source)
    assert (  #185 (line in Coconut source)
        sci("0.5") + Fraction(1, 3) == Fraction(5, 6)  #186 (line in Coconut source)
        and Fraction(1, 3) * sci("0.5") == Fraction(1, 6))  #187 (line in Coconut source)
    assert sci("1.5")**2 == sci("2.25") and sci("2")**-2 == sci("0.25")  #189 (line in Coconut source)
    assert abs(sci("-1.5")) == sci("1.5") and signum(sci("-1.5")) == -1  #190 (line in Coconut source)
    assert (isinstance)(raised(_coconut_implicit_lambda(lambda _=None: sci("1") / 3)), ErrorCall)  #191 (line in Coconut source)
    assert (_coconut.isinstance)(raised(_coconut_implicit_lambda(lambda _=None: sci("1") / 0)), ZeroDivisionError)  #192 (line in Coconut source)
    assert (_coconut.isinstance)(raised(_coconut_implicit_lambda(lambda _=None: sci("1") + "x")), TypeError)  #193 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_arithmetic)  #164 (line in Coconut source)


def test_rounding() -> None:  #196 (line in Coconut source)
    assert [floor(x) for x in samples] == [floor(Fraction(x)) for x in samples]  #197 (line in Coconut source)
    assert [ceiling(x) for x in samples] == [ceiling(Fraction(x)) for x in samples]  #198 (line in Coconut source)
    assert [truncate(x) for x in samples] == [truncate(Fraction(x)) for x in samples]  #199 (line in Coconut source)
    assert [round_(x) for x in samples] == [round_(Fraction(x)) for x in samples]  #200 (line in Coconut source)
    assert properFraction(sci("-3.25")) == (-3, sci("-0.25"))  #201 (line in Coconut source)
    assert (  #202 (line in Coconut source)
        round(sci("2.675"), 2) == sci("2.68")  #203 (line in Coconut source)
        and round(sci("1234"), -2) == 1200  #204 (line in Coconut source)
        and round(sci("1.5"), 5) == sci("1.5"))  #205 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_rounding)  #196 (line in Coconut source)


def test_enormous_exponents() -> None:  #209 (line in Coconut source)
    huge, tiny = sci("1e1000000000"), sci("1e-1000000000")  #210 (line in Coconut source)
    assert huge > 1 > tiny > 0 > -tiny > -huge  #211 (line in Coconut source)
    assert (  #212 (line in Coconut source)
        huge != tiny  #213 (line in Coconut source)
        and huge == sci("10e999999999")  #214 (line in Coconut source)
        and hash(huge) == hash(sci("10e999999999")))  #215 (line in Coconut source)
    assert [(floor(x), ceiling(x), round_(x), truncate(x)) for x in (tiny, -tiny)] == [  #217 (line in Coconut source)
        (0, 1, 0, 0), (-1, 0, 0, 0)]  #218 (line in Coconut source)
    assert huge * tiny == 1 and huge / huge == 1 and show(huge) == "1.0e1000000000"  #220 (line in Coconut source)
    assert toRealFloat(huge) == float("inf") and toRealFloat(-tiny) == 0  #221 (line in Coconut source)
    assert toBoundedInteger(Int64, huge) == nothing  #222 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_enormous_exponents)  #209 (line in Coconut source)


def test_floats() -> None:  #225 (line in Coconut source)
    floats = [  #226 (line in Coconut source)
        0.0,  #227 (line in Coconut source)
        0.1,  #228 (line in Coconut source)
        1.5,  #229 (line in Coconut source)
        -2.5,  #230 (line in Coconut source)
        1e22,  #231 (line in Coconut source)
        1.7976931348623157e308,  #232 (line in Coconut source)
        5e-324,  #233 (line in Coconut source)
        2.2250738585072014e-308,  #234 (line in Coconut source)
        1 / 3]  #235 (line in Coconut source)
    assert [toRealFloat(fromFloatDigits(x)) for x in floats] == floats  #237 (line in Coconut source)
    assert fromFloatDigits(0.1) == Scientific(1, -1)  #238 (line in Coconut source)
    assert (isinstance)(raised(_coconut_implicit_lambda(lambda _=None: fromFloatDigits(float("nan")))), ErrorCall)  #239 (line in Coconut source)
    assert toBoundedRealFloat(sci("1e400")) == Left(float("inf")) and toBoundedRealFloat(sci("-1e400")) == Left(  #240 (line in Coconut source)
        float("-inf"))  #241 (line in Coconut source)
    assert toBoundedRealFloat(sci("1.9e308")) == Right(float("inf"))  #243 (line in Coconut source)
    assert (  #244 (line in Coconut source)
        toBoundedRealFloat(sci("1e-400")) == Left(0.0)  #245 (line in Coconut source)
        and toBoundedRealFloat(Scientific(0, 1000)) == Right(0.0))  #246 (line in Coconut source)
    assert float(sci("0.1")) == 0.1 and toRational(sci("0.1")) == Fraction(1, 10)  #248 (line in Coconut source)
    def _coconut_lambda_0(x: float):  #250 (line in Coconut source)
        return toRealFloat(fromFloatDigits(x)) == x  #250 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_0, None,  #249 (line in Coconut source)
        lambda: {"float": lambda: float})  #250 (line in Coconut source)



    assert isSuccess(  #249 (line in Coconut source)
        unIO(quickCheckResult(_coconut_lambda_0)))  #250 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_floats)  #225 (line in Coconut source)


def test_integers() -> None:  #254 (line in Coconut source)
    assert [isInteger(sci(s)) for s in ("1", "1.0", "1.5", "1e3", "100e-2", "1e-1")] == [  #255 (line in Coconut source)
        True, True, False, True, True, False]  #256 (line in Coconut source)
    assert isFloating(sci("0.5"))  #258 (line in Coconut source)
    assert (  #259 (line in Coconut source)
        floatingOrInteger(sci("12e1")) == Right(120)  #260 (line in Coconut source)
        and floatingOrInteger(sci("1.5")) == Left(1.5))  #261 (line in Coconut source)
    assert (  #263 (line in Coconut source)
        toBoundedInteger(Word8, sci("255")) == Just(255)  #264 (line in Coconut source)
        and toBoundedInteger(Word8, sci("256")) == nothing)  #265 (line in Coconut source)
    assert (  #267 (line in Coconut source)
        toBoundedInteger(Int8, sci("-128")) == Just(-128)  #268 (line in Coconut source)
        and toBoundedInteger(Int8, sci("1.5")) == nothing)  #269 (line in Coconut source)
    assert (  #271 (line in Coconut source)
        toBoundedInteger(Int64, Scientific(2**63)) == nothing  #272 (line in Coconut source)
        and toBoundedInteger(Int64, Scientific(0, 1000)) == Just(0))  #273 (line in Coconut source)
    assert (  #275 (line in Coconut source)
        toBoundedInteger(Natural, sci("-1")) == nothing  #276 (line in Coconut source)
        and toBoundedInteger(int, sci("1e30")) == Just(10**30))  #277 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_integers)  #254 (line in Coconut source)


def test_repeating_decimals() -> None:  #281 (line in Coconut source)
    assert fromRationalRepetend(nothing, Fraction(1, 28)) == Right(  #282 (line in Coconut source)
        (sci("0.03571428"), Just(2)))  #283 (line in Coconut source)
    assert fromRationalRepetend(Just(4), Fraction(1, 28)) == Left(  #285 (line in Coconut source)
        (sci("0.035"), Fraction(1, 1400)))  #286 (line in Coconut source)
    assert fromRationalRepetendLimited(3, Fraction(-1, 8)) == Left(  #288 (line in Coconut source)
        (sci("-0.12"), Fraction(-1, 200)))  #289 (line in Coconut source)
    assert fromRationalRepetendLimited(4, Fraction(-1, 8)) == Right(  #291 (line in Coconut source)
        (sci("-0.125"), nothing))  #292 (line in Coconut source)
    assert fromRationalRepetendUnlimited(Fraction(4, 3)) == (sci("1.3"), Just(0))  #294 (line in Coconut source)
    assert fromRationalRepetendUnlimited(5) == (5, nothing)  #295 (line in Coconut source)
    assert unsafeFromRational(Fraction(3, 8)) == sci("0.375")  #296 (line in Coconut source)
    assert (isinstance)(raised(_coconut_implicit_lambda(lambda _=None: unsafeFromRational(Fraction(1, 3)))), ErrorCall)  #297 (line in Coconut source)
    assert ([  #298 (line in Coconut source)
            (isinstance)(raised(_coconut_implicit_lambda(lambda _=None: toRationalRepetend(sci("0.12"), n))), ErrorCall)  #300 (line in Coconut source)
            for n in (-1, 2)]  #301 (line in Coconut source)
        == [True, True])  #303 (line in Coconut source)

    @_coconut_tco  #306 (line in Coconut source)
    def restored(limit: int, x: Fraction) -> Fraction:  #306 (line in Coconut source)
        _coconut_case_match_to_0 = fromRationalRepetend(Just(limit), x)  #307 (line in Coconut source)
        if not TYPE_CHECKING:  #308 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_sentinel  #308 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #308 (line in Coconut source)
        if TYPE_CHECKING:  #308 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #308 (line in Coconut source)
            _coconut_match_set_name_s = _coconut.unmatched  #308 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut.unmatched  #308 (line in Coconut source)
            s = _coconut.unmatched  #308 (line in Coconut source)
            rest = _coconut.unmatched  #308 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #308 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, Left, 'Left', 1)  # type: _coconut_matched_fields  #308 (line in Coconut source)
            if _coconut_match_temp_1 is not None:  #308 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_temp_1[0]  #308 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list) or _coconut.isinstance(_coconut_match_temp_2, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_2, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_2) == 2):  #308 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_2[0]  #308 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_match_temp_2[1]  #308 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #308 (line in Coconut source)
        if _coconut_case_match_check_0:  #308 (line in Coconut source)
            s = _coconut_match_set_name_s  #308 (line in Coconut source)
            rest = _coconut_match_set_name_rest  #308 (line in Coconut source)
        if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_2, _coconut.str_like_types)):  #308 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case Left((s, rest))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #308 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #308 (line in Coconut source)
            return Fraction(s) + rest  #308 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #309 (line in Coconut source)
            if not TYPE_CHECKING:  #309 (line in Coconut source)
                _coconut_case_fact_0 = _coconut.isinstance(_coconut_case_match_to_0, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right))  #309 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #309 (line in Coconut source)
                if TYPE_CHECKING:  #309 (line in Coconut source)
                    _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #309 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut.unmatched  #309 (line in Coconut source)
                    _coconut_match_set_name_start = _coconut.unmatched  #309 (line in Coconut source)
                    s = _coconut.unmatched  #309 (line in Coconut source)
                    start = _coconut.unmatched  #309 (line in Coconut source)
                if (not TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_0, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right))):  #309 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Right, 'Right', 1)  # type: _coconut_matched_fields  #309 (line in Coconut source)
                    if _coconut_match_temp_0 is not None:  #309 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut_match_temp_0[0]  #309 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list) or _coconut.isinstance(_coconut_match_temp_3, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_3, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_3) == 2):  #309 (line in Coconut source)
                            _coconut_match_set_name_s = _coconut_match_temp_3[0]  #309 (line in Coconut source)
                            _coconut_match_temp_4 = _coconut_match_temp_3[1]  #309 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_4, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #309 (line in Coconut source)
                                _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, Just, 'Just', 1)  # type: _coconut_matched_fields  #309 (line in Coconut source)
                                if _coconut_match_temp_5 is not None:  #309 (line in Coconut source)
                                    _coconut_match_set_name_start = _coconut_match_temp_5[0]  #309 (line in Coconut source)
                                    _coconut_case_match_check_0 = True  #309 (line in Coconut source)
                if _coconut_case_match_check_0:  #309 (line in Coconut source)
                    s = _coconut_match_set_name_s  #309 (line in Coconut source)
                    start = _coconut_match_set_name_start  #309 (line in Coconut source)
                if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_3, _coconut.str_like_types)):  #309 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case Right((s, Just(start)))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #309 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #309 (line in Coconut source)
                return _coconut_tail_call_of(toRationalRepetend)(s, start)  #309 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #310 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #310 (line in Coconut source)
                if TYPE_CHECKING:  #310 (line in Coconut source)
                    _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #310 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut.unmatched  #310 (line in Coconut source)
                    s = _coconut.unmatched  #310 (line in Coconut source)
                if (not TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_0, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right))):  #310 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_fields(_coconut_case_match_to_0, Right, 'Right', 1) if TYPE_CHECKING or _coconut_match_temp_0 is not _coconut_case_match_to_0 else _coconut_case_match_to_0  # type: _coconut_matched_fields  #310 (line in Coconut source)
                    if _coconut_match_temp_6 is not None:  #310 (line in Coconut source)
                        _coconut_match_temp_7 = _coconut_match_temp_6[0]  #310 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list) or _coconut.isinstance(_coconut_match_temp_7, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_7, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_7) == 2):  #310 (line in Coconut source)
                            _coconut_match_set_name_s = _coconut_match_temp_7[0]  #310 (line in Coconut source)
                            _coconut_match_temp_8 = _coconut_match_temp_7[1]  #310 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_8, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #310 (line in Coconut source)
                                _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_8, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #310 (line in Coconut source)
                                if _coconut_match_temp_9 is not None:  #310 (line in Coconut source)
                                    _coconut_case_match_check_0 = True  #310 (line in Coconut source)
                if _coconut_case_match_check_0:  #310 (line in Coconut source)
                    s = _coconut_match_set_name_s  #310 (line in Coconut source)
                if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_7, _coconut.str_like_types)):  #310 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case Right((s, Nothing()))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #310 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #310 (line in Coconut source)
                return _coconut_tail_call_of(Fraction)(s)  #310 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #307 (line in Coconut source)
            if TYPE_CHECKING:  #307 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #307 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Left, 1)[0] or Left) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #307 (line in Coconut source)
                    _coconut.match_already_handled()  #307 (line in Coconut source)
                elif _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #307 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_0)  #307 (line in Coconut source)
                    _coconut_exhaustiveness_field_0 = _coconut.data_fields_tuple(_coconut.fields_of(Left)(_coconut_case_match_to_0))[0]  #307 (line in Coconut source)
                    if _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.tuple) and _coconut.len(_coconut_exhaustiveness_field_0) == 2:  #307 (line in Coconut source)
                        _coconut.match_already_handled()  #307 (line in Coconut source)
                    else:  #307 (line in Coconut source)
                        _coconut.match_must_be_total(_coconut.tuple_leftover(_coconut_exhaustiveness_field_0, _coconut_exhaustiveness_field_0 if not _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #307 (line in Coconut source)
                        _coconut.match_unhandled(_coconut_exhaustiveness_field_0)  #307 (line in Coconut source)
                elif _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #307 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_0)  #307 (line in Coconut source)
                    _coconut_exhaustiveness_field_1 = _coconut.data_fields_tuple(_coconut.fields_of(Right)(_coconut_case_match_to_0))[0]  #307 (line in Coconut source)
                    if _coconut.isinstance(_coconut_exhaustiveness_field_1, _coconut.tuple) and _coconut.len(_coconut_exhaustiveness_field_1) == 2:  #307 (line in Coconut source)
                        _coconut_exhaustiveness_field_2 = _coconut_exhaustiveness_field_1[1]  #307 (line in Coconut source)
                        if _coconut.isinstance(_coconut_exhaustiveness_field_2, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_exhaustiveness_field_2, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #307 (line in Coconut source)
                            _coconut.match_already_handled()  #307 (line in Coconut source)
                        else:  #307 (line in Coconut source)
                            _coconut.match_must_be_total(_coconut_exhaustiveness_field_2)  #307 (line in Coconut source)
                            _coconut.match_unhandled(_coconut_exhaustiveness_field_2)  #307 (line in Coconut source)
                    else:  #307 (line in Coconut source)
                        _coconut.match_must_be_total(_coconut.tuple_leftover(_coconut_exhaustiveness_field_1, _coconut_exhaustiveness_field_1 if not _coconut.isinstance(_coconut_exhaustiveness_field_1, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #307 (line in Coconut source)
                        _coconut.match_unhandled(_coconut_exhaustiveness_field_1)  #307 (line in Coconut source)
                else:  #307 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_0)  #307 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_0)  #307 (line in Coconut source)

        raise _coconut_MatchError('match fromRationalRepetend(Just(limit), x):', _coconut_case_match_to_0)  #307 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(restored, None, lambda: {"int": lambda: int, "Fraction": lambda: Fraction})  #306 (line in Coconut source)


    fractions = [Fraction(n, d) for n in (-7, 0, 1, 22, 100) for d in range(1, 60)]  #312 (line in Coconut source)
    assert all(  #313 (line in Coconut source)
        (restored(limit, x) == x for x in fractions for limit in (0, 1, 2, 5, 20, 100)))  #314 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_repeating_decimals)  #281 (line in Coconut source)


def test_builders() -> None:  #318 (line in Coconut source)
    x = sci("6.022e23")  #319 (line in Coconut source)
    assert toLazyText(TB.scientificBuilder(x)) == "6.022e23"  #320 (line in Coconut source)
    assert (  #321 (line in Coconut source)
        toLazyByteString(BB.formatScientificBuilder(Fixed(), Just(1), sci("2.25")))  #322 (line in Coconut source)
        == b"2.2")  #323 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_builders)  #318 (line in Coconut source)


def test_binary() -> None:  #327 (line in Coconut source)
    assert [Binary.decode(Scientific, Binary.encode(x)) for x in samples] == samples  #328 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_binary)  #327 (line in Coconut source)


long_pi = "3.14159265358979323846264338327950288"  #331 (line in Coconut source)


def test_json() -> None:  #334 (line in Coconut source)
    # numbers keep their digits
    assert A.decode(Scientific, long_pi) == Just(sci(long_pi))  #336 (line in Coconut source)
    assert (  #337 (line in Coconut source)
        A.decode(Scientific, "0.1") == Just(sci("0.1"))  #338 (line in Coconut source)
        and A.decode(Scientific, "12") == Just(Scientific(12)))  #339 (line in Coconut source)
    assert A.decode(A.Value, f"[1, 1.5, {long_pi}, 1e400, 0.0, 1e-400]") == Just(  #341 (line in Coconut source)
        A.Array((  #342 (line in Coconut source)
                A.Number(1),  #344 (line in Coconut source)
                A.Number(1.5),  #345 (line in Coconut source)
                A.Number(sci(long_pi)),  #346 (line in Coconut source)
                A.Number(sci("1e400")),  #347 (line in Coconut source)
                A.Number(0.0),  #348 (line in Coconut source)
                A.Number(sci("1e-400")))))  #349 (line in Coconut source)
    unchanged = [  #353 (line in Coconut source)
        long_pi, "1.0e-400", "1.5", "120", "1.0e2000",  #354 (line in Coconut source)
        f'{{"a":[{long_pi},"é",null,[],{{}}],"b":true}}', "0.1", "1e+22"]  #355 (line in Coconut source)
    assert (  #357 (line in Coconut source)
        [A.encode(fromJust(A.decode(A.Value, s))).decode() for s in unchanged]  #358 (line in Coconut source)
        == unchanged)  #359 (line in Coconut source)
    assert (  #361 (line in Coconut source)
        A.encode([Scientific(12, 1), sci("0.25"), Scientific(150, -1)])  #362 (line in Coconut source)
        == b"[120,0.25,15]")  #363 (line in Coconut source)
    assert A.encode({sci("0.25"): sci(long_pi)}) == f'{{"0.25":{long_pi}}}'.encode()  #365 (line in Coconut source)
    assert A.decode(T.Dict[Scientific, int], '{"0.25": 1}') == Just({sci("0.25"): 1})  #366 (line in Coconut source)
    # indented in the same way as json.dumps does it
    pretty = '{"a": [1, {"b": [], "c": "x"}], "d": 0.5}'  #368 (line in Coconut source)
    exactly = A.encodePretty(  #369 (line in Coconut source)
        fromJust(A.decode(A.Value, pretty.replace("0.5", long_pi))), 2)  #370 (line in Coconut source)
    assert exactly.decode().replace(long_pi, "0.5") == json.dumps(  #372 (line in Coconut source)
        json.loads(pretty), indent=2)  #373 (line in Coconut source)
    # as other types
    assert (  #376 (line in Coconut source)
        A.decode(float, long_pi) == Just(3.141592653589793)  #377 (line in Coconut source)
        and A.decode(T.Any, long_pi) == Just(3.141592653589793))  #378 (line in Coconut source)
    assert A.decode(int, "1.0e3") == Just(1000) and A.decode(int, "12345678901234567890.0") == Just(  #380 (line in Coconut source)
        12345678901234567890)  #381 (line in Coconut source)
    assert A.decode(Pico, "0.123456789012") == Just(Pico("0.123456789012"))  #383 (line in Coconut source)
    assert A.encode(Pico("123456789.123456789012")) == b"1.23456789123456789012e8"  #384 (line in Coconut source)
    # numbers that would take up all of the memory
    assert [A.decode(tp, "1e1000000000") for tp in (int, Pico)] == [nothing, nothing]  #386 (line in Coconut source)
    assert (((lambda _: "exponent 1000000000" in _) if TYPE_CHECKING else _coconut_implicit_lambda(lambda _=None: "exponent 1000000000" in _)))(A.eitherDecode(int, "1e1000000000").x)  #387 (line in Coconut source)
    assert A.decode(int, "1e-1000000000") == nothing and A.decode(Scientific, "1e1000000000") == Just(  #388 (line in Coconut source)
        Scientific(1, 10**9))  #389 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_json)  #334 (line in Coconut source)


def test_csv() -> None:  #393 (line in Coconut source)
    assert Csv.parseField(Scientific, " 1.50 ") == Right(sci("1.5"))  #394 (line in Coconut source)
    assert Csv.parseField(Scientific, "x") == Left('expected Scientific, got "x"')  #395 (line in Coconut source)
    assert Csv.toField(sci("0.1")) == "0.1"  #396 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_csv)  #393 (line in Coconut source)
