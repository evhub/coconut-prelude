#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x7024ab5a

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../prelude-source/tests/test_combinat_series.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Math.Combinat's power series, and its pictures: Numbers.Series and ASCII."""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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
from functools import reduce as fold  #4 (line in Coconut source)
from itertools import product  #5 (line in Coconut source)
from math import comb  #6 (line in Coconut source)
from math import factorial  #6 (line in Coconut source)

import pytest  #8 (line in Coconut source)

from prelude.base.types import Left  #10 (line in Coconut source)
from prelude.base.types import Right  #10 (line in Coconut source)
_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude.Math.Combinat.ASCII")  # NOQA (all of it is tested)  #11 (line in Coconut source)
from prelude.Math.Combinat.ASCII import *  # NOQA (all of it is tested)  #11 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA (all of it is tested)  #11 (line in Coconut source)
from prelude.Math.Combinat.ASCII import _coconut_op_U7c_U7c_U7c  #12 (line in Coconut source)
from prelude.Math.Combinat.ASCII import _coconut_op_U3d_U3d_U3d  #12 (line in Coconut source)
_coconut_star_import_1 = _coconut_star_import(_coconut.globals(), "prelude.Math.Combinat.Numbers.Series")  # NOQA (all of it is tested)  #13 (line in Coconut source)
from prelude.Math.Combinat.Numbers.Series import *  # NOQA (all of it is tested)  #13 (line in Coconut source)
_coconut_star_import_1.finish()  # NOQA (all of it is tested)  #13 (line in Coconut source)
from prelude.Math.Combinat.Sign import Minus  #14 (line in Coconut source)
from prelude.Math.Combinat.Sign import Plus  #14 (line in Coconut source)
from prelude.tests.helpers import raised  #15 (line in Coconut source)

SIZE = 12  #17 (line in Coconut source)


@_coconut_tco  #20 (line in Coconut source)
def start(series) -> list:  #20 (line in Coconut source)
    return _coconut_tail_call_of(list)(_coconut_iter_getitem(series, _coconut.slice(None, SIZE)))  #20 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(start)  #20 (line in Coconut source)


def times(xs, ys) -> list:  #23 (line in Coconut source)
    """The first terms of a product, from its definition."""  #24 (line in Coconut source)
    return [sum((xs[i] * ys[n - i] for i in range(n + 1))) for n in range(SIZE)]  #25 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(times)  #23 (line in Coconut source)


def polynomial(terms) -> list:  #28 (line in Coconut source)
    """The first terms of a sum of (coefficient, power)s."""  #29 (line in Coconut source)
    return [sum((a for a, k in terms if k == n)) for n in range(SIZE)]  #30 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(polynomial)  #28 (line in Coconut source)


ONE = polynomial([(1, 0),])  #33 (line in Coconut source)
SOME = [3, 1, 4, 1, 5, 9, 2, 6, 5, 3, 5, 8]  #34 (line in Coconut source)
OTHERS = [2, 7, 1, 8, 2, 8, 1, 8, 2, 8, 4, 5]  #35 (line in Coconut source)


def test_basics() -> None:  #38 (line in Coconut source)
    assert start(unitSeries()) == ONE and start(zeroSeries()) == [0,] * SIZE  #39 (line in Coconut source)
    assert start(constSeries(5)) == [5,] + [0,] * 11  #40 (line in Coconut source)
    assert start(idSeries()) == polynomial([(1, 1),])  #41 (line in Coconut source)
    assert start(powerTerm(4)) == polynomial([(1, 4),])  #42 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_basics)  #38 (line in Coconut source)


def test_arithmetic() -> None:  #45 (line in Coconut source)
    assert start(addSeries(SOME, [1, 1])) == [4, 2] + SOME[2:]  #46 (line in Coconut source)
    assert start(subSeries([1,], SOME)) == [1 - SOME[0],] + [-x for x in SOME[1:]]  #47 (line in Coconut source)
    assert start(sumSeries([SOME, OTHERS, [1,]])) == [  #48 (line in Coconut source)
        x + y + z for x, y, z in zip(SOME, OTHERS, ONE)]  #49 (line in Coconut source)
    assert start(negateSeries(SOME)) == [-x for x in SOME]  #51 (line in Coconut source)
    assert start(scaleSeries(3, SOME)) == [3 * x for x in SOME]  #52 (line in Coconut source)
    assert start(mulSeries(SOME, OTHERS)) == times(SOME, OTHERS)  #53 (line in Coconut source)
    assert start(productOfSeries([SOME, OTHERS, SOME])) == times(  #54 (line in Coconut source)
        times(SOME, OTHERS), SOME)  #55 (line in Coconut source)
    assert start(productOfSeries([])) == ONE  #57 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_arithmetic)  #45 (line in Coconut source)


def test_division() -> None:  #60 (line in Coconut source)
    assert times(start(divSeries(SOME, OTHERS)), OTHERS) == SOME  #61 (line in Coconut source)
    assert start(divSeries([0, 0, 6, 2], [0, 0, 2])) == [3, 1] + [0,] * 10  #62 (line in Coconut source)
    assert times(start(reciprocalSeries(SOME)), SOME) == ONE  #63 (line in Coconut source)
    whole = start(integralReciprocalSeries([1,] + SOME))  #64 (line in Coconut source)
    assert times(whole, ([1,] + SOME)[:SIZE]) == ONE and all(  #65 (line in Coconut source)
        ((isinstance)(x, int) for x in whole))  #66 (line in Coconut source)
    assert raised(lambda: start(reciprocalSeries([0, 1]))) is not None  #68 (line in Coconut source)
    assert raised(lambda: start(integralReciprocalSeries([2, 1]))) is not None  #69 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_division)  #60 (line in Coconut source)


def test_composition() -> None:  #72 (line in Coconut source)
    inner = [0, 2, 1, 3]  #73 (line in Coconut source)
    powers = [  #74 (line in Coconut source)
        fold(times, [polynomial(list(zip(inner, count()))),] * n, ONE)  #75 (line in Coconut source)
        for n in range(SIZE)]  #76 (line in Coconut source)
    expected = [sum((a * power[n] for a, power in zip(SOME, powers))) for n in range(SIZE)]  #78 (line in Coconut source)
    assert start(composeSeries(SOME, inner)) == expected  #79 (line in Coconut source)
    assert start(substitute(inner, SOME)) == expected  #80 (line in Coconut source)
    assert start(composeSeries(inner, lagrangeInversion(inner))) == start(idSeries())  #81 (line in Coconut source)
    assert start(composeSeries(lagrangeInversion(inner), inner)) == start(idSeries())  #82 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_composition)  #72 (line in Coconut source)


def test_calculus() -> None:  #85 (line in Coconut source)
    assert start(differentiateSeries(SOME))[:11] == [n * x for n, x in enumerate(SOME)][  #86 (line in Coconut source)
        1:]  #87 (line in Coconut source)
    assert start(differentiateSeries(integrateSeries(SOME))) == SOME  #89 (line in Coconut source)
    assert start(differentiateSeries(expSeries())) == start(expSeries())  #90 (line in Coconut source)
    assert start(differentiateSeries(sinSeries())) == start(cosSeries())  #91 (line in Coconut source)
    assert start(differentiateSeries(coshSeries())) == start(sinhSeries())  #92 (line in Coconut source)
    assert start(composeSeries(log1Series(), subSeries(expSeries(), [1,]))) == start(  #93 (line in Coconut source)
        idSeries())  #94 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_calculus)  #85 (line in Coconut source)


def test_known() -> None:  #98 (line in Coconut source)
    assert start(expSeries()) == [Fraction(1, factorial(n)) for n in range(SIZE)]  #99 (line in Coconut source)
    squares = addSeries(  #100 (line in Coconut source)
        mulSeries(sinSeries(), sinSeries()), mulSeries(cosSeries(), cosSeries()))  #101 (line in Coconut source)
    assert start(squares) == ONE  #103 (line in Coconut source)
    assert start(dyckSeries()) == [comb(2 * n, n) // (n + 1) for n in range(SIZE)]  #104 (line in Coconut source)
    assert _coconut_iter_getitem(coinSeries([1, 5, 10, 25]), 100) == 242  #105 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_known)  #98 (line in Coconut source)


def test_getting_one() -> None:  #108 (line in Coconut source)
    assert _coconut_iter_getitem(expSeries(), 5) == Fraction(1, 120) and _coconut_iter_getitem(pseries([1, 2]), 30) == 1346269  #109 (line in Coconut source)
    assert _coconut_iter_getitem(mulSeries(expSeries(), expSeries()), 7) == Fraction(2**7, factorial(7))  #110 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_getting_one)  #108 (line in Coconut source)


def test_coins() -> None:  #113 (line in Coconut source)
    coins = [1, 2, 5]  #114 (line in Coconut source)
    ways = [  #115 (line in Coconut source)
        sum((1 for ns in product(range(n + 1), repeat=3) if sum(map((_coconut.operator.mul), ns, coins)) == n))  #116 (line in Coconut source)
        for n in range(SIZE)]  #117 (line in Coconut source)
    assert start(coinSeries(coins)) == ways  #119 (line in Coconut source)
    assert start(convolveWithCoinSeries(coins, SOME)) == times(ways, SOME)  #120 (line in Coconut source)
    # each of these is 1 over something, so that the product with it is 1
    weighted = [(2, 1), (-3, 2)]  #122 (line in Coconut source)
    below = times(polynomial([(1, 0), (-2, 1)]), polynomial([(1, 0), (3, 2)]))  #123 (line in Coconut source)
    assert times(start(coinSeries_(weighted)), below) == ONE  #124 (line in Coconut source)
    assert times(start(convolveWithCoinSeries_(weighted, SOME)), below) == SOME  #125 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_coins)  #113 (line in Coconut source)


def test_sequences_of_coins() -> None:  #128 (line in Coconut source)
    fibonacci = [1, 1, 2, 3, 5, 8, 13, 21, 34, 55, 89, 144]  #129 (line in Coconut source)
    assert start(pseries([1, 2])) == fibonacci  #130 (line in Coconut source)
    assert start(convolveWithPSeries([1, 2], SOME)) == times(fibonacci, SOME)  #131 (line in Coconut source)
    below = polynomial([(1, 0), (-2, 1), (3, 2)])  #132 (line in Coconut source)
    assert times(start(pseries_([(2, 1), (-3, 2)])), below) == ONE  #133 (line in Coconut source)
    assert times(start(convolveWithPSeries_([(2, 1), (-3, 2)], SOME)), below) == SOME  #134 (line in Coconut source)
    signs = [(Plus(), 1), (Minus(), 3)]  #135 (line in Coconut source)
    signed = polynomial([(1, 0), (1, 1), (-1, 3)])  #136 (line in Coconut source)
    assert times(start(signedPSeries(signs)), signed) == ONE  #137 (line in Coconut source)
    assert times(start(convolveWithSignedPSeries(signs, SOME)), signed) == SOME  #138 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_sequences_of_coins)  #128 (line in Coconut source)


def test_products() -> None:  #141 (line in Coconut source)
    expected = times(start(pseries([1, 2])), start(pseries([3,])))  #142 (line in Coconut source)
    assert start(productPSeries([[1, 2], [3,]])) == expected  #143 (line in Coconut source)
    assert start(convolveWithProductPSeries([[1, 2], [3,]], SOME)) == times(  #144 (line in Coconut source)
        expected, SOME)  #145 (line in Coconut source)
    weighted = [[(2, 1),], [(5, 2), (1, 3)]]  #147 (line in Coconut source)
    expected_ = times(start(pseries_(weighted[0])), start(pseries_(weighted[1])))  #148 (line in Coconut source)
    assert start(productPSeries_(weighted)) == expected_  #149 (line in Coconut source)
    assert start(convolveWithProductPSeries_(weighted, SOME)) == times(expected_, SOME)  #150 (line in Coconut source)


# Pictures:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_products)  #141 (line in Coconut source)


def lines(picture: ASCII) -> _coconut.typing.Sequence[str]:  #156 (line in Coconut source)
    return picture.asciiLines  #156 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lines)  #156 (line in Coconut source)


digits = [asciiFromString(str(n)) for n in range(1, 6)]  #159 (line in Coconut source)
abc = asciiFromLines(["a", "bcd"])  #160 (line in Coconut source)


def test_making() -> None:  #163 (line in Coconut source)
    assert (asciiXSize(abc), asciiYSize(abc)) == (3, 2) and lines(abc) == ["a  ", "bcd"]  #164 (line in Coconut source)
    assert asciiString(asciiFromString("x\nyz")) == "x \nyz\n"  #165 (line in Coconut source)
    assert asciiString(emptyRect) == ""  #166 (line in Coconut source)
    assert (hSepSize(HSepSpaces(3)), vSepSize(VSepString("--"))) == (3, 2)  #167 (line in Coconut source)
    assert (hSepSize(HSepEmpty()), vSepSize(VSepEmpty())) == (0, 0)  #168 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_making)  #163 (line in Coconut source)


def test_joining() -> None:  #171 (line in Coconut source)
    big = filledBox("#", (2, 3))  #172 (line in Coconut source)
    assert lines(hCatTop([abc, big])) == ["a  ##", "bcd##", "   ##"]  #173 (line in Coconut source)
    assert lines(hCatBot([abc, big])) == ["   ##", "a  ##", "bcd##"]  #174 (line in Coconut source)
    assert lines(vCatLeft([digits[0], abc])) == ["1  ", "a  ", "bcd"]  #175 (line in Coconut source)
    assert lines(vCatRight([digits[0], abc])) == ["  1", "a  ", "bcd"]  #176 (line in Coconut source)
    assert lines(hCatWith(VTop(), HSepString("|."), digits[:3])) == ["1|.2|.3",]  #177 (line in Coconut source)
    assert lines(vCatWith(HLeft(), VSepString("-"), digits[:2])) == ["1", "-", "2"]  #178 (line in Coconut source)
    assert lines((_coconut_op_U7c_U7c_U7c)(digits[0], digits[1])) == ["12",]  #179 (line in Coconut source)
    assert lines((_coconut_op_U3d_U3d_U3d)(digits[0], digits[1])) == ["1", "2"]  #180 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_joining)  #171 (line in Coconut source)


def test_sizes() -> None:  #183 (line in Coconut source)
    assert lines(hExtendWith(HRight(), 2, abc)) == ["  a  ", "  bcd"]  #184 (line in Coconut source)
    assert lines(vExtendTo(VTop(), 3, abc)) == ["a  ", "bcd", "   "]  #185 (line in Coconut source)
    assert lines(hExtendTo(HCenter(), 3, digits[0])) == [" 1 ",]  #186 (line in Coconut source)
    assert lines(vExtendWith(VBottom(), 1, abc)) == ["   ", "a  ", "bcd"]  #187 (line in Coconut source)
    assert lines(hExtendTo(HLeft(), 1, abc)) == lines(abc)  #188 (line in Coconut source)
    assert lines(hIndent(1, abc)) == [" a  ", " bcd"]  #189 (line in Coconut source)
    assert lines(vIndent(1, digits[0])) == [" ", "1"]  #190 (line in Coconut source)
    assert lines(hPad(1, digits[0])) == [" 1 ",] and lines(vPad(1, digits[0])) == [  #191 (line in Coconut source)
        " ",  #192 (line in Coconut source)
        "1",  #193 (line in Coconut source)
        " "]  #194 (line in Coconut source)
    assert lines(pad(digits[0])) == ["     ", "  1  ", "     "]  #196 (line in Coconut source)
    assert lines(hCut(HLeft(), 1, abc)) == ["a ", "bc"]  #197 (line in Coconut source)
    assert lines(hCut(HRight(), 1, abc)) == ["  ", "cd"]  #198 (line in Coconut source)
    assert lines(vCut(VTop(), 1, abc)) == ["a  ",] and lines(vCut(VBottom(), 1, abc)) == [  #199 (line in Coconut source)
        "bcd",]  #200 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_sizes)  #183 (line in Coconut source)


def test_pasting() -> None:  #204 (line in Coconut source)
    under = filledBox(".", (4, 3))  #205 (line in Coconut source)
    assert lines(pasteOnto((1, 1), abc, under)) == ["....", ".a..", ".bcd"]  #206 (line in Coconut source)
    assert lines(pasteOnto((-1, -1), abc, under)) == ["cd..", "....", "...."]  #207 (line in Coconut source)
    assert lines(pasteOnto((2, 2), abc, under)) == ["....", "....", "..a."]  #208 (line in Coconut source)
    assert lines(pasteOnto_((_coconut_complex_partial(_coconut.operator.eq, {1: "b"}, 2, ())), (0, 0), abc, under)) == ["a  .", ".cd.", "...."]  #209 (line in Coconut source)
    corner = (HRight(), VBottom())  #210 (line in Coconut source)
    assert lines(pasteOntoRel(corner, (-1, -1), digits[0], under)) == [  #211 (line in Coconut source)
        "....",  #212 (line in Coconut source)
        "....",  #213 (line in Coconut source)
        "...1"]  #214 (line in Coconut source)
    assert lines(pasteOntoRel_(const(False), (HCenter(), VCenter()), (0, 0), digits[0], under)) == [  #216 (line in Coconut source)
        "   .", "  1.", "...."]  #217 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_pasting)  #204 (line in Coconut source)


@pytest.mark.parametrize("order, size, expected", [  #221 (line in Coconut source)
    (RowMajor(), Right(2), ["1  2", "", "3  4", "", "5"]),  #222 (line in Coconut source)
    (RowMajor(), Left(2), ["1  2  3", "", "4  5"]),  #223 (line in Coconut source)
    (ColMajor(), Left(2), ["1  3  5", "", "2  4"]),  #224 (line in Coconut source)
    (ColMajor(), Right(2), ["1  4", "", "2  5", "", "3"])])  #225 (line in Coconut source)
@_coconut_lazy_annotated  #227 (line in Coconut source)
def test_tables(order, size, expected) -> None:  #227 (line in Coconut source)
    assert (  #228 (line in Coconut source)
        [line.rstrip() for line in lines(autoTabulate(order, size, digits))] == expected)  #229 (line in Coconut source)



def test_tabulate() -> None:  #233 (line in Coconut source)
    table = tabulate(  #234 (line in Coconut source)
        (HRight(), VTop()),  #235 (line in Coconut source)
        (HSepString("|"), VSepEmpty()),  #236 (line in Coconut source)
        [[abc, digits[0]], [digits[1],]])  #237 (line in Coconut source)
    assert lines(table) == ["a  |1", "bcd| ", "  2| "]  #239 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_tabulate)  #233 (line in Coconut source)


def test_boxes() -> None:  #242 (line in Coconut source)
    assert lines(asciiBox((4, 3))) == ["+--+", "|  |", "+--+"]  #243 (line in Coconut source)
    assert lines(roundedAsciiBox((3, 2))) == ["/-\\", "\\-/"]  #244 (line in Coconut source)
    assert lines(transparentBox((2, 1))) == ["  ",]  #245 (line in Coconut source)
    assert lines(caption("xyz!", digits[0])) == ["1   ", "xyz!"]  #246 (line in Coconut source)
    assert lines(caption_(True, HRight(), "xyz", digits[0])) == ["  1", "   ", "xyz"]  #247 (line in Coconut source)
    assert lines(asciiShow([1, 2])) == ["[1,2]",]  #248 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_boxes)  #242 (line in Coconut source)
