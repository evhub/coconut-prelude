#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x1ae081b4

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../prelude-source/tests/test_poly.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for Data.Poly and the modules in it."""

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



import random  #3 (line in Coconut source)
if TYPE_CHECKING:  #4 (line in Coconut source)
    import typing as T  #4 (line in Coconut source)
else:  #4 (line in Coconut source)
    try:  #4 (line in Coconut source)
        T = _coconut.typing  #4 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #4 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #4 (line in Coconut source)
from fractions import Fraction  #5 (line in Coconut source)

import pytest  #7 (line in Coconut source)

import prelude.Data.Poly as P  #9 (line in Coconut source)
import prelude.Data.Poly.Laurent as L  #10 (line in Coconut source)
import prelude.Data.Poly.Multi as M  #11 (line in Coconut source)
import prelude.Data.Poly.Multi.Laurent as ML  #12 (line in Coconut source)
import prelude.Data.Poly.Orthogonal as Orthogonal  #13 (line in Coconut source)
import prelude.Data.Poly.Sparse as Sparse  #14 (line in Coconut source)
import prelude.Data.Poly.Sparse.Laurent as SL  #15 (line in Coconut source)
from prelude import Just  #16 (line in Coconut source)
from prelude import nothing  #16 (line in Coconut source)
from prelude import show  #16 (line in Coconut source)
from prelude.Data.Euclidean import coprime  #17 (line in Coconut source)
from prelude.Data.Euclidean import degree  #17 (line in Coconut source)
from prelude.Data.Euclidean import divide  #17 (line in Coconut source)
from prelude.Data.Euclidean import gcd  #17 (line in Coconut source)
from prelude.Data.Euclidean import lcm  #17 (line in Coconut source)
from prelude.Data.Euclidean import quotRem  #17 (line in Coconut source)
from prelude.Data.Mod import Mod  #18 (line in Coconut source)
from prelude.Data.Poly.Laurent import _coconut_op_U5e_U2d  #19 (line in Coconut source)
from prelude.Data.Poly.Semiring import dft  #20 (line in Coconut source)
from prelude.Data.Poly.Semiring import dftMult  #20 (line in Coconut source)
from prelude.Data.Poly.Semiring import inverseDft  #20 (line in Coconut source)
from prelude.Data.Semiring import isOne  #21 (line in Coconut source)
from prelude.Data.Semiring import isZero  #21 (line in Coconut source)
from prelude.Data.Semiring import one  #21 (line in Coconut source)
from prelude.Data.Semiring import times  #21 (line in Coconut source)
from prelude.Data.Semiring import zero  #21 (line in Coconut source)
from prelude.tests.helpers import raised  #22 (line in Coconut source)

X, Y, Z = M.X, M.Y, M.Z  #24 (line in Coconut source)
half = Fraction(1, 2)  #25 (line in Coconut source)


def test_dense():  #28 (line in Coconut source)
    x = P.X  #29 (line in Coconut source)
    p = x**2 - 1  #30 (line in Coconut source)
    assert show(p * (x + 2)) == "1 * X^3 + 2 * X^2 + (-1) * X + (-2)"  #31 (line in Coconut source)
    assert show(Just(p)) == "Just (1 * X^2 + 0 * X + (-1))"  #32 (line in Coconut source)
    assert show([x * 0, x * 0 + 3]) == "[0,3]"  #33 (line in Coconut source)
    assert P.eval(p, 3) == 8  #34 (line in Coconut source)
    assert P.subst(p, x + 1) == x * (x + 2)  #35 (line in Coconut source)
    assert P.deriv(p) == 2 * x  #36 (line in Coconut source)
    assert P.integral(p) == Fraction(1, 3) * x**3 - x  #37 (line in Coconut source)
    assert P.unPoly(P.toPoly([1, 2, 0])) == (1, 2)  #38 (line in Coconut source)
    assert (P.leading(p), P.leading(x - x)) == (Just((2, 1)), nothing)  #39 (line in Coconut source)
    assert P.scale(2, 3, p) == 3 * x**4 - 3 * x**2  #40 (line in Coconut source)
    assert P.monomial(3, 5) == 5 * x**3  #41 (line in Coconut source)
    assert P.X**0 == 1 and len({x, x + 0}) == 1  #42 (line in Coconut source)
    assert hash(P.toPoly([3,])) == hash(3)  #43 (line in Coconut source)



def test_dividing():  #46 (line in Coconut source)
    x = P.X  #47 (line in Coconut source)
    p = x**2 - 1  #48 (line in Coconut source)
    assert quotRem(p, x + half) == (x - half, Fraction(-3, 4))  #49 (line in Coconut source)
    assert (p // (x + 1), p % (x + 5)) == (x - 1, 24)  #50 (line in Coconut source)
    assert (divide(p, x - 1), divide(p, x + 5)) == (Just(x + 1), nothing)  #51 (line in Coconut source)
    assert (degree(p), degree(x * 0)) == (2, 0)  #52 (line in Coconut source)
    assert gcd(p, x**2 + 2 * x + 1) == x + 1  #53 (line in Coconut source)
    assert gcd(6 * x, 4 * x**2) == 2 * x  #54 (line in Coconut source)
    # (a gcd of ints' polynomials doesn't start with a negative one)
    assert gcd(1 - x, 1 - x**2) == x - 1  #56 (line in Coconut source)
    # (and one of Fractions' starts with 1)
    assert gcd((x + half) * (x - 1), (3 * x - 3) * half) == x - 1  #58 (line in Coconut source)
    assert lcm(x + 1, p) == p  #59 (line in Coconut source)
    assert coprime(x, x + 1) and not coprime(x, 2 * x)  #60 (line in Coconut source)
    assert "Field" in str(raised(_coconut_implicit_lambda(lambda _=None: quotRem(p, 2 * x + 1))))  #61 (line in Coconut source)
    assert (isinstance)(raised(_coconut_implicit_lambda(lambda _=None: quotRem(p, x * 0))), ZeroDivisionError)  #62 (line in Coconut source)



def test_other_coefficients():  #65 (line in Coconut source)
    m = P.X * Mod(3, 7) + 5  #66 (line in Coconut source)
    assert P.unPoly(m) == (Mod(5, 7), Mod(3, 7))  #67 (line in Coconut source)
    assert m**7 == Mod(3, 7) * P.X**7 + 5  #68 (line in Coconut source)
    assert P.eval(m, 2) == Mod(4, 7)  #69 (line in Coconut source)
    assert quotRem(m * m + 1, m) == (m, Mod(1, 7) + 0 * P.X)  #70 (line in Coconut source)
    either = P.X * True + True  #71 (line in Coconut source)
    assert either * either == P.X**2 + P.X + either  #72 (line in Coconut source)
    assert P.eval(either, False) is True  #73 (line in Coconut source)
    assert P.toPoly([one, 2.5]) == P.toPoly([1.0, 2.5])  #74 (line in Coconut source)
    assert isZero(m - m) and isOne(m**0)  #75 (line in Coconut source)
    assert (times)((P.X + 1), one) == P.X + 1 and (P.X + zero) == P.X  #76 (line in Coconut source)



def test_sparse():  #79 (line in Coconut source)
    x = Sparse.X  #80 (line in Coconut source)
    far = x**1000 + 1  #81 (line in Coconut source)
    assert show(far * far) == "1 * X^2000 + 2 * X^1000 + 1"  #82 (line in Coconut source)
    assert Sparse.toPoly([(0, 1), (3, 2)]) == 2 * x**3 + 1  #83 (line in Coconut source)
    assert Sparse.unPoly(far) == [(0, 1), (1000, 1)]  #84 (line in Coconut source)
    assert Sparse.leading(far) == Just((1000, 1))  #85 (line in Coconut source)
    assert Sparse.eval(far, -1) == 2  #86 (line in Coconut source)
    assert Sparse.deriv(far) == 1000 * x**999  #87 (line in Coconut source)
    assert Sparse.integral(2 * x) == x**2  #88 (line in Coconut source)
    assert Sparse.subst(x**2, P.X + 1) == (P.X + 1)**2  #89 (line in Coconut source)
    assert Sparse.scale(2, 3, x) == 3 * x**3  #90 (line in Coconut source)
    assert P.denseToSparse(P.X**2 - 1) == x**2 - 1  #91 (line in Coconut source)
    assert P.sparseToDense(x**3 + half) == P.X**3 + half  #92 (line in Coconut source)
    assert quotRem(x**3 + 1, x + 1) == (x**2 - x + 1, 0)  #93 (line in Coconut source)
    assert gcd(x**60 - 1, x**24 - 1) == x**12 - 1  #94 (line in Coconut source)



def test_multivariate():  #97 (line in Coconut source)
    p = (X + Y)**2  #98 (line in Coconut source)
    assert show(p) == "1 * X^2 + 2 * X * Y + 1 * Y^2"  #99 (line in Coconut source)
    assert show((X + Y + Z)**2) == (  #100 (line in Coconut source)
        "1 * X^2 + 2 * X * Y + 2 * X * Z + 1 * Y^2 + 2 * Y * Z + 1 * Z^2")  #101 (line in Coconut source)
    assert show(M.variable(3) * X) == "1 * X * X3"  #103 (line in Coconut source)
    assert M.eval(p, [2, 3]) == 25  #104 (line in Coconut source)
    assert M.subst(p, [X, X * Z]) == X**2 * (1 + Z)**2  #105 (line in Coconut source)
    assert (M.deriv(0, X * Y**2), M.deriv(1, X * Y**2)) == (Y**2, 2 * X * Y)  #106 (line in Coconut source)
    assert M.integral(1, 2 * X * Y) == X * Y**2  #107 (line in Coconut source)
    assert M.unMultiPoly(X * Y + 2) == [((0, 0), 2), ((1, 1), 1)]  #108 (line in Coconut source)
    assert M.toMultiPoly([((1, 0), 3), ([1,], 4)]) == 7 * X  #109 (line in Coconut source)
    assert M.scale([0, 1], 3, X) == M.monomial([1, 1], 3)  #110 (line in Coconut source)
    assert (isinstance)(raised(_coconut_implicit_lambda(lambda _=None: M.eval(p, [2,]))), ValueError)  #111 (line in Coconut source)



def test_multivariate_dividing():  #114 (line in Coconut source)
    p = (X + Y)**2  #115 (line in Coconut source)
    assert (divide(p, X + Y), divide(p, X - Y)) == (Just(X + Y), nothing)  #116 (line in Coconut source)
    assert gcd(p, X**2 - Y**2) == X + Y  #117 (line in Coconut source)
    assert lcm(X * Y, Y * Z) == X * Y * Z  #118 (line in Coconut source)
    assert coprime(X, Y)  #119 (line in Coconut source)
    assert M.segregate(p) == {0: X**2, 1: 2 * X, 2: M.toMultiPoly([([], 1),])}  #120 (line in Coconut source)
    assert M.unsegregate(M.segregate(p)) == p  #121 (line in Coconut source)
    assert (isinstance)(raised(_coconut_implicit_lambda(lambda _=None: quotRem(p, X))), TypeError)  #122 (line in Coconut source)



def test_laurent():  #125 (line in Coconut source)
    x = L.X  #126 (line in Coconut source)
    assert show(x + x**-1) == "1 * X + 0 + 1 * X^-1"  #127 (line in Coconut source)
    assert (((_coconut_op_U5e_U2d)(x, 2)) + 1) * (x - ((_coconut_op_U5e_U2d)(x, 1))) == x - ((_coconut_op_U5e_U2d)(x, 3))  #128 (line in Coconut source)
    assert L.eval(x**-1 + 1, 2) == Fraction(3, 2)  #129 (line in Coconut source)
    assert L.deriv(x**-1) == -x**-2  #130 (line in Coconut source)
    assert L.unLaurent(x**-1 + x) == (-1, P.X**2 + 1)  #131 (line in Coconut source)
    assert L.toLaurent(-1, P.X**2) == x == P.X + x - P.X  #132 (line in Coconut source)
    assert L.leading(x**-3) == Just((-3, 1))  #133 (line in Coconut source)
    assert L.subst(P.X**2 + 1, x**-1) == x**-2 + 1  #134 (line in Coconut source)
    assert divide(x - x**-1, x + 1) == Just(1 - x**-1)  #135 (line in Coconut source)
    assert "unit coefficient" in str(raised(_coconut_implicit_lambda(lambda _=None: (x + 1)**-1)))  #136 (line in Coconut source)



def test_sparse_laurent():  #139 (line in Coconut source)
    x = SL.X  #140 (line in Coconut source)
    assert show((x**-2 + 1) * (x - x**-1)) == "1 * X + (-1) * X^-3"  #141 (line in Coconut source)
    assert SL.eval(x**-1 + 1, 2) == Fraction(3, 2)  #142 (line in Coconut source)
    assert SL.unLaurent(x**-1 + x) == (-1, Sparse.X**2 + 1)  #143 (line in Coconut source)
    assert SL.toLaurent(-1, Sparse.X**2) == x  #144 (line in Coconut source)
    assert SL.leading(x**-3 + x**-4) == Just((-3, 1))  #145 (line in Coconut source)
    assert SL.deriv(x**-2) == SL.monomial(-3, -2)  #146 (line in Coconut source)



def test_multivariate_laurent():  #149 (line in Coconut source)
    x, y = ML.X, ML.Y  #150 (line in Coconut source)
    assert show((x**-1 + y) * (x + y**-1)) == "1 * X * Y + 2 + 1 * X^-1 * Y^-1"  #151 (line in Coconut source)
    assert ML.unMultiLaurent(x**-1 * y + x) == ((-1, 0), X**2 + Y)  #152 (line in Coconut source)
    assert ML.toMultiLaurent([-1, 0], X**2 + Y) == x**-1 * y + x  #153 (line in Coconut source)
    assert ML.unsegregate(ML.segregate(x**-1 + y)) == x**-1 + y  #154 (line in Coconut source)
    assert X + y**-1 == x + y**-1  #155 (line in Coconut source)
    assert ML.eval(x * y**-1, [half, 3]) == Fraction(1, 6)  #156 (line in Coconut source)
    assert ML.deriv(1, x * y**-1) == -x * y**-2  #157 (line in Coconut source)



def _random(variables: _coconut.typing.Sequence[T.Any], lowest: int, choose: random.Random) -> T.Any:  #160 (line in Coconut source)
    """A polynomial with up to three terms."""  #161 (line in Coconut source)
    return sum([  #162 (line in Coconut source)
            choose.randint(-4, 4) * reduce(  #164 (line in Coconut source)
                (_coconut.operator.mul), [x**choose.randint(lowest, 3) for x in variables])  #165 (line in Coconut source)
            for _ in range(3)],  #167 (line in Coconut source)
        variables[0] * 0)  #169 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_random)  #160 (line in Coconut source)


@pytest.mark.parametrize(  #173 (line in Coconut source)
    "variables, lowest", [  #174 (line in Coconut source)
        ([P.X,], 0),  #176 (line in Coconut source)
        ([Sparse.X,], 0),  #177 (line in Coconut source)
        ([X, Y], 0),  #178 (line in Coconut source)
        ([X, Y, Z], 0),  #179 (line in Coconut source)
        ([L.X,], -2),  #180 (line in Coconut source)
        ([ML.X, ML.Y], -2)])  #181 (line in Coconut source)
def test_ring_and_gcd_laws(variables, lowest):  #184 (line in Coconut source)
    choose = random.Random(5)  #185 (line in Coconut source)

    def lawful(_: int) -> bool:  #187 (line in Coconut source)
        a, b, c = (_random(variables, lowest, choose) for _ in range(3))  #188 (line in Coconut source)
        common = gcd(a * c, b * c)  #189 (line in Coconut source)
        return (  #190 (line in Coconut source)
            a * (b + c) == a * b + a * c  #191 (line in Coconut source)
            and a - b + b == a  #192 (line in Coconut source)
            and a * b == b * a  #193 (line in Coconut source)
            and a * b * c == a * (b * c)  #194 (line in Coconut source)
            and (not c or divide(a * c, c) == Just(a) and divide(common, c) != nothing)  #195 (line in Coconut source)
            and (  #196 (line in Coconut source)
                not common  #197 (line in Coconut source)
                or nothing not in (divide(a * c, common), divide(b * c, common))))  #198 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(lawful, None, lambda: {"int": lambda: int, "bool": lambda: bool})  #187 (line in Coconut source)


    assert all(map(lawful, range(40)))  #202 (line in Coconut source)



def test_fourier():  #205 (line in Coconut source)
    root = lambda n: Mod(3, 257)**(256 // n)  #206 (line in Coconut source)
    numbers = [Mod(i, 257) for i in range(8)]  #207 (line in Coconut source)
    assert inverseDft(root(8), dft(root(8), numbers)) == numbers  #208 (line in Coconut source)
    assert dft(-1, [1, 2]) == [3, -1]  #209 (line in Coconut source)
    choose = random.Random(6)  #210 (line in Coconut source)
    p, q = (  #211 (line in Coconut source)
        P.toPoly((Mod(choose.randrange(257), 257) for _ in range(k))) for k in (20, 33))  #212 (line in Coconut source)
    assert dftMult(root, p, q) == p * q  #214 (line in Coconut source)
    assert "2^n" in str(raised(_coconut_implicit_lambda(lambda _=None: dft(1, [1, 2, 3]))))  #215 (line in Coconut source)


# As in the package's tests: each family solves its differential equation, and is right at 1.



def _solves(polys: T.Any, equation: T.Any) -> bool:  #221 (line in Coconut source)
    return all((equation(n, y) == 0 for n, y in enumerate(_coconut_iter_getitem(polys, _coconut.slice(None, 8)))))  #222 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_solves)  #221 (line in Coconut source)


def test_orthogonal_equations():  #225 (line in Coconut source)
    x, d = P.X, P.deriv  #226 (line in Coconut source)
    a, b = Fraction(1, 3), Fraction(5, 2)  #227 (line in Coconut source)
    assert _solves(Orthogonal.legendre, lambda n, y: d((1 - x**2) * d(y)) + n * (n + 1) * y)  #228 (line in Coconut source)
    assert _solves(  #229 (line in Coconut source)
        Orthogonal.chebyshev1, lambda n, y: (1 - x**2) * d(d(y)) - x * d(y) + n * n * y)  #230 (line in Coconut source)
    assert _solves(  #232 (line in Coconut source)
        Orthogonal.chebyshev2,  #233 (line in Coconut source)
        lambda n, y: (1 - x**2) * d(d(y)) - 3 * x * d(y) + n * (n + 2) * y)  #234 (line in Coconut source)
    assert _solves(Orthogonal.hermitePhys, lambda n, y: d(d(y)) - 2 * x * d(y) + 2 * n * y)  #236 (line in Coconut source)
    assert _solves(Orthogonal.hermiteProb, lambda n, y: d(d(y)) - x * d(y) + n * y)  #237 (line in Coconut source)
    assert _solves(  #238 (line in Coconut source)
        Orthogonal.laguerreGen(a), lambda n, y: x * d(d(y)) + (1 + a - x) * d(y) + n * y)  #239 (line in Coconut source)
    assert _solves(  #241 (line in Coconut source)
        Orthogonal.jacobi(a, b),  #242 (line in Coconut source)
        lambda n, y: (1 - x**2) * d(d(y)) + (b - a - (a + b + 2) * x) * d(y) + n * (  #243 (line in Coconut source)
            n + a + b + 1  #244 (line in Coconut source)
        ) * y)  #245 (line in Coconut source)
    assert _solves(  #247 (line in Coconut source)
        Orthogonal.gegenbauer(a),  #248 (line in Coconut source)
        lambda n, y: (1 - x**2) * d(d(y)) - (2 * a + 1) * x * d(y) + n * (n + 2 * a) * y)  #249 (line in Coconut source)



def test_orthogonal_values():  #253 (line in Coconut source)
    assert [P.eval(y, 1) for y in _coconut_iter_getitem(Orthogonal.legendre, _coconut.slice(None, 6))] == [1,] * 6  #254 (line in Coconut source)
    assert [P.eval(y, 1) for y in _coconut_iter_getitem(Orthogonal.legendreShifted, _coconut.slice(None, 6))] == [1,] * 6  #255 (line in Coconut source)
    assert [P.eval(y, 1) for y in _coconut_iter_getitem(Orthogonal.chebyshev2, _coconut.slice(None, 6))] == [1, 2, 3, 4, 5, 6]  #256 (line in Coconut source)
    assert show(_coconut_iter_getitem(Orthogonal.chebyshev1, 3)) == "4 * X^3 + 0 * X^2 + (-3) * X + 0"  #257 (line in Coconut source)
    first, second = _coconut_iter_getitem(Orthogonal.legendre, 2), _coconut_iter_getitem(Orthogonal.legendre, 3)  #258 (line in Coconut source)
    area = P.integral(first * second)  #259 (line in Coconut source)
    assert P.eval(area, 1) == P.eval(area, -1)  #260 (line in Coconut source)
