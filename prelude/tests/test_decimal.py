#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x836db345

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../prelude-source/tests/test_decimal.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Data.Decimal: the package's own tests, and Python's side of the numbers."""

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



from fractions import Fraction  #3 (line in Coconut source)
from math import pi  #4 (line in Coconut source)
from math import trunc  #4 (line in Coconut source)

import pytest  #6 (line in Coconut source)

from prelude import read  #8 (line in Coconut source)
from prelude import show  #8 (line in Coconut source)
from prelude import properFraction  #8 (line in Coconut source)
from prelude import Left  #8 (line in Coconut source)
from prelude import Right  #8 (line in Coconut source)
from prelude import enumFromTo  #8 (line in Coconut source)
from prelude import enumFromThenTo  #8 (line in Coconut source)
_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude.Data.Decimal")  # NOQA (all of it is tested)  #9 (line in Coconut source)
from prelude.Data.Decimal import *  # NOQA (all of it is tested)  #9 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA (all of it is tested)  #9 (line in Coconut source)
from prelude.Data.Decimal import _coconut_op_U2a_U2e  #10 (line in Coconut source)
from prelude.Test.QuickCheck import arbitrary  #11 (line in Coconut source)
from prelude.Test.QuickCheck import choose  #11 (line in Coconut source)
from prelude.Test.QuickCheck import forAll  #11 (line in Coconut source)
from prelude.Test.QuickCheck import isSuccess  #11 (line in Coconut source)
from prelude.Test.QuickCheck import listOf  #11 (line in Coconut source)
from prelude.Test.QuickCheck import quickCheckWithResult  #11 (line in Coconut source)
from prelude.Test.QuickCheck import shrink  #11 (line in Coconut source)
from prelude.Test.QuickCheck import stdArgs  #11 (line in Coconut source)
from prelude.base.classes import liftA2  #14 (line in Coconut source)
from prelude.base.io import unIO  #15 (line in Coconut source)
from prelude.base.types import nothing  #16 (line in Coconut source)
from prelude.Text.Read import readMaybe  #17 (line in Coconut source)
from prelude.tests.helpers import raised  #18 (line in Coconut source)

decimals = liftA2(Decimal, choose((0, 255)), choose((-(10**12), 10**12)))  #20 (line in Coconut source)
small = liftA2(Decimal, choose((0, 20)), choose((-(10**9), 10**9)))  #21 (line in Coconut source)
shares = listOf(choose((-20, 50)))  #22 (line in Coconut source)


@_coconut_tco  #25 (line in Coconut source)
def _holds(prop) -> bool:  #25 (line in Coconut source)
    return _coconut_tail_call_of(isSuccess)(unIO(quickCheckWithResult(stdArgs._replace(chatty=False), prop)))  #26 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_holds)  #25 (line in Coconut source)


def _same(x: Decimal, y: Decimal) -> bool:  #29 (line in Coconut source)
    return tuple(x) == tuple(y)  #29 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_same)  #29 (line in Coconut source)


LAWS = {  #32 (line in Coconut source)
    "read": forAll(decimals, lambda d: _same(read(show(d), Decimal), d)),  #33 (line in Coconut source)
    "read after a space": forAll(decimals, lambda d: _same(read(" " + show(d), Decimal), d)),  #34 (line in Coconut source)
    "more places": forAll(small, lambda d: roundTo(d.decimalPlaces + 1, d) == d),  #35 (line in Coconut source)
    "rounding keeps the order": forAll(  #36 (line in Coconut source)
        small, lambda x: forAll(small, lambda y: (roundTo(0, x) <= roundTo(0, y)) or x > y)),  #37 (line in Coconut source)
    "roundTo is Python's round": forAll(  #39 (line in Coconut source)
        small, lambda d: forAll(choose((0, 30)), lambda e: roundTo(e, d) == round(Fraction(d), e))),  #40 (line in Coconut source)
    "subtracting": forAll(decimals, lambda x: forAll(decimals, lambda y: (x + y) - y == x)),  #42 (line in Coconut source)
    "adding again and again": forAll(  #43 (line in Coconut source)
        decimals, lambda d: forAll(choose((0, 50)), lambda n: sum([d,] * n, Decimal(0, 0)) == d * n)),  #44 (line in Coconut source)
    "the parts of divide": forAll(decimals, lambda d: forAll(  #46 (line in Coconut source)
        choose((1, 100)), lambda n: sum((k for k, _ in divide(d, n))) == n)),  #47 (line in Coconut source)
    "the sum of divide": forAll(decimals, lambda d: forAll(  #49 (line in Coconut source)
        choose((1, 100)), lambda n: sum((k * x for k, x in divide(d, n)), Decimal(0, 0)) == d)),  #50 (line in Coconut source)
    "allocate": forAll(decimals, lambda d: forAll(shares, lambda ps: (  #52 (line in Coconut source)
        sum(ps) == 0  #53 (line in Coconut source)
        or len(allocate(d, ps)) == len(ps) and sum(allocate(d, ps), Decimal(0, 0)) == d))),  #54 (line in Coconut source)
    "abs": forAll(decimals, lambda d: _same(  #56 (line in Coconut source)
        abs(d), Decimal(d.decimalPlaces, abs(d.decimalMantissa)))),  #57 (line in Coconut source)
    "sums": forAll(small, lambda x: forAll(small, lambda y: (  #59 (line in Coconut source)
        Fraction(x + y) == Fraction(x) + Fraction(y)))),  #60 (line in Coconut source)
    "products": forAll(small, lambda x: forAll(small, lambda y: (  #62 (line in Coconut source)
        Fraction(x * y) == Fraction(x) * Fraction(y)))),  #63 (line in Coconut source)
    "quotients": forAll(small, lambda x: forAll(small, lambda y: (  #65 (line in Coconut source)
        not x or not y or (x * y) / x == y and (x * y) / y == x))),  #66 (line in Coconut source)
    "eitherFromRational": forAll(  #68 (line in Coconut source)
        decimals, lambda d: eitherFromRational(Fraction(d)) == Right(d)),  #69 (line in Coconut source)
    "normalizeDecimal": forAll(decimals, lambda d: normalizeDecimal(d) == d),  #71 (line in Coconut source)
    "properFraction": forAll(decimals, lambda d: sum(properFraction(d)) == d),  #72 (line in Coconut source)
    "hash": forAll(  #73 (line in Coconut source)
        decimals, lambda d: hash(d) == hash(Fraction(d)) == hash(normalizeDecimal(d)))}  #74 (line in Coconut source)


@pytest.mark.parametrize("name", list(LAWS))  #79 (line in Coconut source)
@_coconut_lazy_annotated  #80 (line in Coconut source)
def test_laws(name) -> None:  #80 (line in Coconut source)
    assert _holds(LAWS[name])  #81 (line in Coconut source)



def test_points() -> None:  #84 (line in Coconut source)
    assert _same(realFracToDecimal(3, pi), Decimal(3, 3142))  #85 (line in Coconut source)
    assert _same(realFracToDecimal(2, pi), Decimal(2, 314))  #86 (line in Coconut source)
    assert _same(realFracToDecimal(2, 100 * pi), Decimal(2, 31416))  #87 (line in Coconut source)
    assert _same((_coconut_op_U2a_U2e)(Decimal(1, 10), pi), Decimal(1, 31))  #88 (line in Coconut source)
    assert _same((_coconut_op_U2a_U2e)(Decimal(2, 123), pi), Decimal(2, 386))  #89 (line in Coconut source)
    assert Fraction(Decimal(3, 1234)) == Fraction(1234, 1000)  #90 (line in Coconut source)
    assert _same(toDecimal(Fraction(1, 10)), Decimal(1, 1))  #91 (line in Coconut source)
    assert _same(roundTo(1, Decimal(2, 115)), Decimal(1, 12))  #92 (line in Coconut source)
    assert _same(roundTo(1, Decimal(2, 125)), Decimal(1, 12))  #93 (line in Coconut source)
    assert _same(roundTo_(trunc, 1, Decimal(2, -119)), Decimal(1, -11))  #94 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_points)  #84 (line in Coconut source)


def test_examples() -> None:  #97 (line in Coconut source)
    assert show(Decimal(2, 1999) * 3) == "59.97"  #98 (line in Coconut source)
    assert [show(Decimal(3, n)) for n in (-5, 0, 1234, -12345)] == [  #99 (line in Coconut source)
        "-0.005", "0.000", "1.234", "-12.345"]  #100 (line in Coconut source)
    assert divide(Decimal(2, 1000), 3) == [(2, Decimal(2, 333)), (1, Decimal(2, 334))]  #102 (line in Coconut source)
    assert divide(Decimal(2, 900), 3) == [(3, Decimal(2, 300)),]  #103 (line in Coconut source)
    assert allocate(Decimal(2, 1000), [1, 2, 4]) == [  #104 (line in Coconut source)
        Decimal(2, 143), Decimal(2, 286), Decimal(2, 571)]  #105 (line in Coconut source)
    assert raised(lambda: divide(Decimal(2, 1000), 0)) is not None  #107 (line in Coconut source)
    assert raised(lambda: allocate(Decimal(2, 1000), [1, -1])) is not None  #108 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_examples)  #97 (line in Coconut source)


def test_places() -> None:  #111 (line in Coconut source)
    third = 1 / Decimal(0, 3)  #112 (line in Coconut source)
    assert third.decimalPlaces == 255, TYPE_CHECKING or _coconut_assert_msg('third.decimalPlaces == 255', 'third.decimalPlaces', third.decimalPlaces)  #113 (line in Coconut source)
    assert str(third) == "0." + "3" * 255  #114 (line in Coconut source)
    assert _same(Decimal(2, 150) + Decimal(1, 5), Decimal(2, 200))  #115 (line in Coconut source)
    assert _same(Decimal(2, 150) * 2, Decimal(0, 3))  #116 (line in Coconut source)
    assert raised(lambda: roundTo(256, third)) is not None  #117 (line in Coconut source)
    _coconut_case_match_to_0 = eitherFromRational(Fraction(1, 3))  #118 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #119 (line in Coconut source)
    if TYPE_CHECKING:  #119 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #119 (line in Coconut source)
        _coconut_match_set_name_problem = _coconut.unmatched  #119 (line in Coconut source)
        problem = _coconut.unmatched  #119 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #119 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Left, 'Left', 1)  # type: _coconut_matched_fields  #119 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #119 (line in Coconut source)
            _coconut_match_set_name_problem = _coconut_match_temp_0[0]  #119 (line in Coconut source)
            _coconut_case_match_check_0 = True  #119 (line in Coconut source)
    if _coconut_case_match_check_0:  #119 (line in Coconut source)
        problem = _coconut_match_set_name_problem  #119 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #119 (line in Coconut source)
        assert problem == "1/3 has no decimal denominator", TYPE_CHECKING or _coconut_assert_msg('problem == "1/3 has no decimal denominator"', 'problem', problem)  #120 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #121 (line in Coconut source)
        if TYPE_CHECKING:  #121 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #121 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #121 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, Right, 'Right', 1)  # type: _coconut_matched_fields  #121 (line in Coconut source)
            if _coconut_match_temp_1 is not None:  #121 (line in Coconut source)
                _coconut_case_match_check_0 = True  #121 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #121 (line in Coconut source)
            assert False  #122 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #118 (line in Coconut source)
        if TYPE_CHECKING:  #118 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #118 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Left, 1)[0] or Left) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #118 (line in Coconut source)
                _coconut.match_already_handled()  #118 (line in Coconut source)
            else:  #118 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #118 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #118 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_places)  #111 (line in Coconut source)


def test_reading() -> None:  #125 (line in Coconut source)
    texts = ["12", "+1.50", "-1.5e-2", "2.5E3", "1.5e+1"]  #126 (line in Coconut source)
    expected = [(0, 12), (2, 150), (3, -15), (0, 2500), (0, 15)]  #127 (line in Coconut source)
    assert [tuple(read(s, Decimal)) for s in texts] == expected  #128 (line in Coconut source)
    assert [readMaybe(s, Decimal) for s in ("x", ".5", "1e-256")] == [nothing,] * 3  #129 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_reading)  #125 (line in Coconut source)


def test_numbers() -> None:  #132 (line in Coconut source)
    price = Decimal(2, 1999)  #133 (line in Coconut source)
    assert price + 0.01 == 20 and 0.01 + price == 20  #134 (line in Coconut source)
    assert 20 - price == Decimal(2, 1) and price - 20 == Decimal(2, -1)  #135 (line in Coconut source)
    assert price // 2 == 9 and price % 2 == Decimal(2, 199) and -price < 0 < price  #136 (line in Coconut source)
    assert Decimal(1, 5) == 0.5 == Fraction(Decimal(1, 5)) and Decimal(1, 1) != 0.1  #137 (line in Coconut source)
    assert Decimal(1, 5)**2 == Decimal(2, 25) and Decimal(1, 5)**-1 == 2  #138 (line in Coconut source)
    assert (int(-price), round(price), round(price, 1)) == (-19, 20, 20)  #139 (line in Coconut source)
    assert price != "19.99" and bool(price) and not Decimal(5, 0)  #140 (line in Coconut source)
    assert float(price) == 19.99  #141 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_numbers)  #132 (line in Coconut source)


def test_enumerations() -> None:  #144 (line in Coconut source)
    half = Decimal(1, 5)  #145 (line in Coconut source)
    assert list(enumFromTo(half, Decimal(0, 3))) == [0.5, 1.5, 2.5]  #146 (line in Coconut source)
    assert list(enumFromThenTo(half, Decimal(0, 1), Decimal(0, 2))) == [0.5, 1, 1.5, 2]  #147 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_enumerations)  #144 (line in Coconut source)


def test_arbitrary() -> None:  #150 (line in Coconut source)
    assert _holds(forAll(arbitrary(Decimal), lambda d: 0 <= d.decimalPlaces <= 12))  #151 (line in Coconut source)
    assert all((tuple(x) != (2, 150) for x in shrink(Decimal, Decimal(2, 150))))  #152 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_arbitrary)  #150 (line in Coconut source)
