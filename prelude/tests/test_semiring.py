#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x913bde09

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../prelude-source/tests/test_semiring.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for Data.Semiring, Data.Star, Data.Euclidean, Data.Field, and Data.Ring.Ordered."""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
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



if TYPE_CHECKING:  #3 (line in Coconut source)
    import typing as T  #3 (line in Coconut source)
else:  #3 (line in Coconut source)
    try:  #3 (line in Coconut source)
        T = _coconut.typing  #3 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #3 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #3 (line in Coconut source)
from decimal import Decimal  #4 (line in Coconut source)
from fractions import Fraction  #5 (line in Coconut source)

import pytest  #7 (line in Coconut source)

from prelude import IO  #9 (line in Coconut source)
from prelude import Just  #9 (line in Coconut source)
from prelude import nothing  #9 (line in Coconut source)
from prelude import unIO  #9 (line in Coconut source)
from prelude import asTypeOf  #9 (line in Coconut source)
from prelude import mappend  #9 (line in Coconut source)
from prelude import mconcat  #9 (line in Coconut source)
from prelude import EQ  #9 (line in Coconut source)
from prelude import GT  #9 (line in Coconut source)
from prelude import LT  #9 (line in Coconut source)
import prelude.Data.Euclidean as E  #10 (line in Coconut source)
import prelude.Data.Field as F  #11 (line in Coconut source)
import prelude.Data.Ring.Ordered as O  #12 (line in Coconut source)
import prelude.Data.Semiring as S  #13 (line in Coconut source)
from prelude.Data.Functor.Identity import Identity  #14 (line in Coconut source)
from prelude.Data.Monoid import Sum  #15 (line in Coconut source)
from prelude.Data.Monoid import Dual  #15 (line in Coconut source)
from prelude.Data.Monoid import Ap  #15 (line in Coconut source)
from prelude.Data.Semiring import plus  #16 (line in Coconut source)
from prelude.Data.Semiring import times  #16 (line in Coconut source)
from prelude.Data.Semiring import zero  #16 (line in Coconut source)
from prelude.Data.Semiring import one  #16 (line in Coconut source)
from prelude.Data.Semiring import Mod2  #16 (line in Coconut source)
from prelude.Data.Semiring import Add  #16 (line in Coconut source)
from prelude.Data.Semiring import Mul  #16 (line in Coconut source)
from prelude.Data.Semiring import power  #16 (line in Coconut source)
from prelude.Data.Semiring import negate  #16 (line in Coconut source)
from prelude.Data.Semiring import minus  #16 (line in Coconut source)
from prelude.Data.Semiring import fromInteger  #16 (line in Coconut source)
from prelude.Data.Semiring import fromNatural  #16 (line in Coconut source)
from prelude.Data.Semiring.Directed import Directed  #30 (line in Coconut source)
from prelude.Data.Semiring.Tropical import Tropical  #31 (line in Coconut source)
from prelude.Data.Semiring.Tropical import Infinity  #31 (line in Coconut source)
from prelude.Data.Semiring.Tropical import Maxima  #31 (line in Coconut source)
from prelude.Data.Star import star  #32 (line in Coconut source)
from prelude.Data.Star import aplus  #32 (line in Coconut source)
from prelude.Data.Word import Word8  #33 (line in Coconut source)


# x + x^2 as a polynomial, from exponents to coefficients
poly: T.Any = _coconut_frozendict({Sum(1): 1, Sum(2): 1})  #37 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #37 (line in Coconut source)

samples: T.Any = [  #39 (line in Coconut source)
    (2, 3, 4),  #40 (line in Coconut source)
    (0.5, 2.0, 4.0),  #41 (line in Coconut source)
    (Fraction(1, 2), Fraction(2, 3), Fraction(5)),  #42 (line in Coconut source)
    (Decimal("1.5"), Decimal(2), Decimal(3)),  #43 (line in Coconut source)
    (1 + 2j, 2 - 1j, 3j),  #44 (line in Coconut source)
    (True, False, True),  #45 (line in Coconut source)
    (Mod2(True), Mod2(True), Mod2(False)),  #46 (line in Coconut source)
    (Just(2), nothing, Just(3)),  #47 (line in Coconut source)
    ((1, True), (2, False), (3, True)), ((), (), ()),  #48 (line in Coconut source)
    ({"a", "b"}, {"", "c"}, {"d"}),  #50 (line in Coconut source)
    (poly, _coconut_frozendict({Sum(0): 3}), _coconut_frozendict({Sum(1): 2, Sum(3): 5})),  #51 (line in Coconut source)
    (Tropical(Sum(2)), Infinity(), Tropical(Sum(3))),  #52 (line in Coconut source)
    (Tropical(Sum(2), Maxima()), Infinity(Maxima()), Tropical(Sum(3), Maxima())),  #53 (line in Coconut source)
    (Directed(LT()), Directed(EQ()), Directed(GT())),  #54 (line in Coconut source)
    (Dual({"a"}), Dual({"b"}), Dual({"c"})),  #55 (line in Coconut source)
    (Identity(1), Identity(2), Identity(3)),  #56 (line in Coconut source)
    (Ap(Just(1)), Ap(Just(2)), Ap(Just(3))),  #57 (line in Coconut source)
    (O.Modular(Word8(200)), O.Modular(Word8(100)), O.Modular(Word8(3)))]  #58 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #39 (line in Coconut source)


@pytest.mark.parametrize("a, b, c", samples)  #62 (line in Coconut source)
def test_laws(a: T.Any, b: T.Any, c: T.Any) -> None:  #63 (line in Coconut source)
    assert (plus)(a, ((plus)(b, c))) == (plus)(((plus)(a, b)), c)  #64 (line in Coconut source)
    assert (plus)(a, b) == (plus)(b, a)  #65 (line in Coconut source)
    assert (times)(a, ((times)(b, c))) == (times)(((times)(a, b)), c)  #66 (line in Coconut source)
    assert (times)(a, ((plus)(b, c))) == (plus)(((times)(a, b)), ((times)(a, c)))  #67 (line in Coconut source)
    assert (times)(((plus)(a, b)), c) == (plus)(((times)(a, c)), ((times)(b, c)))  #68 (line in Coconut source)
    assert (plus)(a, zero) == (plus)(zero, a) == a  #69 (line in Coconut source)
    assert (times)(a, one) == (times)(one, a) == a  #70 (line in Coconut source)
    assert (plus)(b, ((times)(a, zero))) == b == (plus)(((times)(zero, a)), b)  #71 (line in Coconut source)
    assert (times)(a, fromNatural(3)) == (plus)((plus)(a, a), a) == S.sum([a, a, a])  #72 (line in Coconut source)
    assert power(a, 5) == S.product([a,] * 5)  #73 (line in Coconut source)
    assert (times)(b, power(a, 0)) == b  #74 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_laws)  #62 (line in Coconut source)


def test_values() -> None:  #77 (line in Coconut source)
    zeros: T.Any = [  #78 (line in Coconut source)
        0,  #79 (line in Coconut source)
        0.0,  #80 (line in Coconut source)
        False,  #81 (line in Coconut source)
        nothing,  #82 (line in Coconut source)
        (0, False), _coconut.set(), _coconut_frozendict(),  #83 (line in Coconut source)
        Infinity(),  #86 (line in Coconut source)
        Dual(0),  #87 (line in Coconut source)
        Mod2(False),  #88 (line in Coconut source)
        Directed(LT())]  #89 (line in Coconut source)
    assert [S.isZero(x) for x in zeros] == [True,] * len(zeros)  #91 (line in Coconut source)
    ones: T.Any = [  #92 (line in Coconut source)
        1,  #93 (line in Coconut source)
        1.0,  #94 (line in Coconut source)
        True,  #95 (line in Coconut source)
        Just(1),  #96 (line in Coconut source)
        (1, True),  #97 (line in Coconut source)
        {""},  #98 (line in Coconut source)
        _coconut_frozendict({Sum(0): 1}),  #99 (line in Coconut source)
        Tropical(Sum(0)),  #100 (line in Coconut source)
        Dual(1),  #101 (line in Coconut source)
        Mod2(True)]  #102 (line in Coconut source)
    assert [S.isOne(x) for x in ones] == [True,] * len(ones)  #104 (line in Coconut source)
    assert S.sum([2, 3]) == 5 and S.product([2, 3, 4]) == 24  #105 (line in Coconut source)
    assert (plus)(S.sum([]), 3) == 3  #106 (line in Coconut source)
    assert (times)({"a", "b"}, {"", "c"}) == {"a", "ac", "b", "bc"}  #107 (line in Coconut source)
    assert (times)(poly, poly) == _coconut_frozendict({Sum(2): 1, Sum(3): 2, Sum(4): 1})  #108 (line in Coconut source)
    assert power((plus)(poly, one), 2) == _coconut_frozendict({Sum(0): 1, Sum(1): 2, Sum(2): 3, Sum(3): 2, Sum(4): 1})  #109 (line in Coconut source)
    assert ((times)(Just(2), nothing), (plus)(nothing, Just(1))) == (nothing, Just(1))  #112 (line in Coconut source)
    assert ((plus)((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), (_coconut_complex_partial(_coconut.operator.mul, {1: 2}, 2, ()))))(5) == 16  #113 (line in Coconut source)
    assert ((times)((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), one))(5) == 6  #114 (line in Coconut source)
    assert unIO((plus)((times)(IO.__pure__(2), IO.__pure__(3)), one)) == 7  #115 (line in Coconut source)
    assert (minus)(5, 7) == -2  #116 (line in Coconut source)
    assert negate((1, 2.5)) == (-1, -2.5)  #117 (line in Coconut source)
    assert (plus)(negate(_coconut_frozendict({Sum(1): 1})), _coconut_frozendict({Sum(1): 1})) == _coconut_frozendict({Sum(1): 0})  #118 (line in Coconut source)
    assert (plus)(1.5, fromInteger(-2)) == -0.5  #119 (line in Coconut source)
    assert (plus)(O.Modular(Word8(200)), O.Modular(Word8(100))) == O.Modular(Word8(44))  #120 (line in Coconut source)
    assert (mappend)(Add(2), Add(3)) == Add(5) and mconcat([Mul(2), Mul(3)]) == Mul(6)  #121 (line in Coconut source)
    assert S.foldMapP((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), [1, 2]) == 5 and S.foldMapT((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), [1, 2]) == 6  #122 (line in Coconut source)
    assert power(Fraction(1, 2), 100) == Fraction(1, 2**100)  #123 (line in Coconut source)
    with pytest.raises(TypeError, match="no Semiring instance"):  #124 (line in Coconut source)
        plus("a", "b")  #125 (line in Coconut source)
    with pytest.raises(TypeError, match="no Ring instance"):  #126 (line in Coconut source)
        negate(True)  #127 (line in Coconut source)
    with pytest.raises(ValueError):  #128 (line in Coconut source)
        fromNatural(-1)  #129 (line in Coconut source)
    with pytest.raises(ValueError):  #130 (line in Coconut source)
        power(2, -1)  #131 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_values)  #77 (line in Coconut source)


@_coconut_tco  #134 (line in Coconut source)
def dot(xs: T.Any, ys: T.Any) -> T.Any:  #134 (line in Coconut source)
    return _coconut_tail_call_of(S.sum)(map(times, xs, ys))  #134 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dot)  #134 (line in Coconut source)


def closure(m: T.Any) -> T.Any:  #137 (line in Coconut source)
    """The star of a square matrix (the Floyd-Warshall-Kleene algorithm)."""  #138 (line in Coconut source)
    n = len(m)  #139 (line in Coconut source)

    def step(a, k):  #141 (line in Coconut source)
        return [[(plus)(a[i][j], ((times)((times)(a[i][k], star(a[k][k])), a[k][j])))  #143 (line in Coconut source)
                for j in range(n)]  #144 (line in Coconut source)
            for i in range(n)]  #146 (line in Coconut source)


    done = reduce(step, range(n), m)  #149 (line in Coconut source)
    return [  #150 (line in Coconut source)
        [(plus)(done[i][j], (one if i == j else zero)) for j in range(n)] for i in range(n)]  #151 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(closure)  #137 (line in Coconut source)


def test_paths() -> None:  #155 (line in Coconut source)
    """One algorithm, in different semirings."""  #156 (line in Coconut source)
    assert dot([2, 3], [4, 5]) == 23  #157 (line in Coconut source)
    assert dot([True, False], [False, True]) is False  #158 (line in Coconut source)
    costs = [Tropical(Sum(2)), Tropical(Sum(3))]  #159 (line in Coconut source)
    assert dot(costs, [Tropical(Sum(4)), Tropical(Sum(5))]) == Tropical(Sum(6))  #160 (line in Coconut source)
    edges = {(0, 1): 5, (1, 2): 1, (0, 2): 9, (2, 3): 2}  #161 (line in Coconut source)
    graph = [  #162 (line in Coconut source)
        [Tropical(Sum(edges[i, j])) if (i, j) in edges else Infinity() for j in range(4)]  #163 (line in Coconut source)
        for i in range(4)]  #164 (line in Coconut source)
    assert [(asTypeOf)(cost.x, Sum(0)) for cost in closure(graph)[0]] == [  #166 (line in Coconut source)
        Sum(0), Sum(5), Sum(6), Sum(8)]  #167 (line in Coconut source)
    assert closure([[(i, j) in edges for j in range(4)] for i in range(4)])[1] == [  #169 (line in Coconut source)
        False, True, True, True]  #170 (line in Coconut source)
    assert Tropical(Sum(9)) < Infinity() and Infinity(Maxima()) < Tropical(  #172 (line in Coconut source)
        Sum(-9), Maxima())  #173 (line in Coconut source)
    assert star(False) is True and aplus(False) is False  #175 (line in Coconut source)
    assert star((True, Mod2(False))) == (True, Mod2(True))  #176 (line in Coconut source)
    with pytest.raises(TypeError, match="no Star instance"):  #177 (line in Coconut source)
        star(2)  #178 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_paths)  #155 (line in Coconut source)


class Gaussian(_coconut.NamedTuple("Gaussian", [("re", 'int'), ("im", 'int')])):  #181 (line in Coconut source)
    """A Gaussian integer, re + im*i."""  #182 (line in Coconut source)

    __slots__ = ()  #181 (line in Coconut source)
    _coconut_is_data = True  #181 (line in Coconut source)
    __match_args__ = ('re', 'im')  #181 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #181 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #181 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #181 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #181 (line in Coconut source)
    def __eq__(self, other):  #181 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #181 (line in Coconut source)
    def __hash__(self):  #181 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #181 (line in Coconut source)
    if not TYPE_CHECKING:  #181 (line in Coconut source)
        re: int  #181 (line in Coconut source)
        im: int  #181 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #181 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #181 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #181 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #181 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #181 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (re, im,) = _coconut.data_field_getters(2)  #181 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #181 (line in Coconut source)

    def __plus__(self, other: Gaussian) -> Gaussian:  #184 (line in Coconut source)
        return Gaussian(  #184 (line in Coconut source)
            self.re + other.re, self.im + other.im)  #185 (line in Coconut source)


    def __times__(self, other: Gaussian) -> Gaussian:  #188 (line in Coconut source)
        return Gaussian(  #189 (line in Coconut source)
            self.re * other.re - self.im * other.im,  #190 (line in Coconut source)
            self.re * other.im + self.im * other.re)  #191 (line in Coconut source)


    @staticmethod  #194 (line in Coconut source)
    def __fromNatural__(n: int) -> Gaussian:  #195 (line in Coconut source)
        return Gaussian(n, 0)  #195 (line in Coconut source)


    def __negate__(self) -> Gaussian:  #197 (line in Coconut source)
        return Gaussian(-self.re, -self.im)  #197 (line in Coconut source)


    def __degree__(self) -> int:  #199 (line in Coconut source)
        return self.re**2 + self.im**2  #199 (line in Coconut source)


    def __quotRem__(self, other: Gaussian) -> (_coconut.typing.Tuple[Gaussian, Gaussian]):  #201 (line in Coconut source)
        n = other.__degree__()  #202 (line in Coconut source)
        top = (times)(self, Gaussian(other.re, -other.im))  #203 (line in Coconut source)
        q = Gaussian(round(Fraction(top.re, n)), round(Fraction(top.im, n)))  #204 (line in Coconut source)
        return q, (minus)(self, ((times)(q, other)))  #205 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('re', 'im'))  #205 (line in Coconut source)

def test_euclidean() -> None:  #208 (line in Coconut source)
    assert (E.gcd(12, 18), E.lcm(4, 6), E.quotRem(-7, 2), E.degree(-7)) == (  #209 (line in Coconut source)
        6, 12, (-3, -1), 7)  #210 (line in Coconut source)
    assert (E.divide(6, 3), E.divide(7, 3), E.coprime(4, 9), E.coprime(4, 6)) == (  #212 (line in Coconut source)
        Just(2), nothing, True, False)  #213 (line in Coconut source)
    g, s = E.gcdExt(240, 46)  #215 (line in Coconut source)
    assert abs(g) == 2 and (g - s * 240) % 46 == 0  #216 (line in Coconut source)
    assert (E.gcd(1.5, 2.5), E.quotRem(3.0, 2.0), E.divide(Fraction(1), Fraction(2))) == (  #217 (line in Coconut source)
        1.0, (1.5, 0.0), Just(Fraction(1, 2)))  #218 (line in Coconut source)
    a = Gaussian(5, 3)  #220 (line in Coconut source)
    b = Gaussian(2, -8)  #221 (line in Coconut source)
    common = E.gcd(a, b)  #222 (line in Coconut source)
    assert E.degree(common) == 2 and E.divide(a, common) and E.divide(b, common)  #223 (line in Coconut source)
    assert (times)(E.lcm(a, b), common) in [(times)((times)(  #224 (line in Coconut source)
        a, b), unit)  #225 (line in Coconut source)
        for unit in [Gaussian(1, 0), Gaussian(-1, 0), Gaussian(0, 1), Gaussian(0, -1)]]  #226 (line in Coconut source)
    assert E.coprime(Gaussian(2, 1), Gaussian(2, -1)) and not E.coprime(a, b)  #228 (line in Coconut source)
    with pytest.raises(ZeroDivisionError):  #229 (line in Coconut source)
        E.quotRem(1, 0)  #230 (line in Coconut source)
    with pytest.raises(ZeroDivisionError):  #231 (line in Coconut source)
        E.quotRem(1.0, 0.0)  #232 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_euclidean)  #208 (line in Coconut source)


def test_field_and_ordered() -> None:  #235 (line in Coconut source)
    assert F.divide(3.0, 2.0) == 1.5  #236 (line in Coconut source)
    assert F.recip(4.0) == 0.25  #237 (line in Coconut source)
    assert (plus)(1.0, F.fromRational(Fraction(1, 4))) == 1.25  #238 (line in Coconut source)
    assert F.divide(1 + 2j, 1j) == 2 - 1j  #239 (line in Coconut source)
    assert [O.abs(x) for x in [-2, 0, 3]] == [2, 0, 3]  #240 (line in Coconut source)
    assert [O.signum(x) for x in [-2.5, 0.0, 3.0]] == [-1.0, 0.0, 1.0]  #241 (line in Coconut source)
    assert O.abs(O.Modular(Word8(200))) == O.Modular(Word8(200))  #242 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_field_and_ordered)  #235 (line in Coconut source)
