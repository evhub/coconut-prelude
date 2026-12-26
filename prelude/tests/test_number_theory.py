#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xcac8f7ee

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../prelude-source/tests/test_number_theory.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Tests of Math.NumberTheory, Data.Mod, and Math.NumberTheory.Roots: the examples in arithmoi's
documentation, the values and properties in its tests, and comparisons with slow definitions.
"""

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



from fractions import Fraction  #6 (line in Coconut source)
import math  #7 (line in Coconut source)
if TYPE_CHECKING:  #8 (line in Coconut source)
    import typing as T  #8 (line in Coconut source)
else:  #8 (line in Coconut source)
    try:  #8 (line in Coconut source)
        T = _coconut.typing  #8 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #8 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #8 (line in Coconut source)

import pytest  #10 (line in Coconut source)

from prelude import enumFromThenTo  #12 (line in Coconut source)
from prelude import enumFromTo  #12 (line in Coconut source)
from prelude import fromEnum  #12 (line in Coconut source)
from prelude import show  #12 (line in Coconut source)
from prelude import succ  #12 (line in Coconut source)
from prelude import pred  #12 (line in Coconut source)
from prelude import toEnum  #12 (line in Coconut source)
from prelude import Just  #13 (line in Coconut source)
from prelude import mappend  #13 (line in Coconut source)
from prelude import mempty  #13 (line in Coconut source)
from prelude import Nothing  #13 (line in Coconut source)
from prelude import read  #13 (line in Coconut source)
from prelude import signum  #13 (line in Coconut source)
from prelude.Data.ExactPi import Exact  #14 (line in Coconut source)
from prelude.Data.Maybe import fromJust  #15 (line in Coconut source)
from prelude.Data.Maybe import isJust  #15 (line in Coconut source)
from prelude.Data.Mod import _coconut_op_U5e_U25  #16 (line in Coconut source)
from prelude.Data.Mod import invertMod  #16 (line in Coconut source)
from prelude.Data.Mod import Mod  #16 (line in Coconut source)
from prelude.Data.Semigroup import stimes  #17 (line in Coconut source)
from prelude.Math.NumberTheory import DirichletCharacters as D  #18 (line in Coconut source)
from prelude.Math.NumberTheory.ArithmeticFunctions import bigOmega  #19 (line in Coconut source)
from prelude.Math.NumberTheory.ArithmeticFunctions import carmichael  #19 (line in Coconut source)
from prelude.Math.NumberTheory.ArithmeticFunctions import carmichaelA  #19 (line in Coconut source)
from prelude.Math.NumberTheory.ArithmeticFunctions import divisors  #19 (line in Coconut source)
from prelude.Math.NumberTheory.ArithmeticFunctions import divisorsList  #19 (line in Coconut source)
from prelude.Math.NumberTheory.ArithmeticFunctions import divisorsTo  #19 (line in Coconut source)
from prelude.Math.NumberTheory.ArithmeticFunctions import expMangoldt  #19 (line in Coconut source)
from prelude.Math.NumberTheory.ArithmeticFunctions import isNFree  #19 (line in Coconut source)
from prelude.Math.NumberTheory.ArithmeticFunctions import jordan  #19 (line in Coconut source)
from prelude.Math.NumberTheory.ArithmeticFunctions import liouville  #19 (line in Coconut source)
from prelude.Math.NumberTheory.ArithmeticFunctions import moebius  #19 (line in Coconut source)
from prelude.Math.NumberTheory.ArithmeticFunctions import ramanujan  #19 (line in Coconut source)
from prelude.Math.NumberTheory.ArithmeticFunctions import runMoebius  #19 (line in Coconut source)
from prelude.Math.NumberTheory.ArithmeticFunctions import sigma  #19 (line in Coconut source)
from prelude.Math.NumberTheory.ArithmeticFunctions import sigmaA  #19 (line in Coconut source)
from prelude.Math.NumberTheory.ArithmeticFunctions import smallOmega  #19 (line in Coconut source)
from prelude.Math.NumberTheory.ArithmeticFunctions import tau  #19 (line in Coconut source)
from prelude.Math.NumberTheory.ArithmeticFunctions import tauA  #19 (line in Coconut source)
from prelude.Math.NumberTheory.ArithmeticFunctions import totient  #19 (line in Coconut source)
from prelude.Math.NumberTheory.ArithmeticFunctions.Inverse import asSetOfPreimages  #40 (line in Coconut source)
from prelude.Math.NumberTheory.ArithmeticFunctions.Inverse import inverseJordan  #40 (line in Coconut source)
from prelude.Math.NumberTheory.ArithmeticFunctions.Inverse import inverseSigma  #40 (line in Coconut source)
from prelude.Math.NumberTheory.ArithmeticFunctions.Inverse import inverseSigmaK  #40 (line in Coconut source)
from prelude.Math.NumberTheory.ArithmeticFunctions.Inverse import inverseTotient  #40 (line in Coconut source)
from prelude.Math.NumberTheory.ArithmeticFunctions.Inverse import MaxNatural  #40 (line in Coconut source)
from prelude.Math.NumberTheory.ArithmeticFunctions.Inverse import MinNatural  #40 (line in Coconut source)
from prelude.Math.NumberTheory.ArithmeticFunctions.Inverse import Infinity as NoMinimum  #49 (line in Coconut source)
from prelude.Math.NumberTheory.ArithmeticFunctions.Mertens import mertens  #50 (line in Coconut source)
from prelude.Math.NumberTheory.ArithmeticFunctions.NFreedom import nFrees  #51 (line in Coconut source)
from prelude.Math.NumberTheory.ArithmeticFunctions.NFreedom import nFreesBlock  #51 (line in Coconut source)
from prelude.Math.NumberTheory.ArithmeticFunctions.SieveBlock import additiveSieveBlockConfig  #52 (line in Coconut source)
from prelude.Math.NumberTheory.ArithmeticFunctions.SieveBlock import runFunctionOverBlock  #52 (line in Coconut source)
from prelude.Math.NumberTheory.ArithmeticFunctions.SieveBlock import sieveBlock  #52 (line in Coconut source)
from prelude.Math.NumberTheory.ArithmeticFunctions.SieveBlock import sieveBlockMoebius  #52 (line in Coconut source)
from prelude.Math.NumberTheory.Curves import Montgomery  #58 (line in Coconut source)
from prelude.Math.NumberTheory.Diophantine import cornacchia  #59 (line in Coconut source)
from prelude.Math.NumberTheory.Euclidean import Coprimes  #60 (line in Coconut source)
from prelude.Math.NumberTheory.MoebiusInversion import totientSum  #61 (line in Coconut source)
from prelude.Math.NumberTheory.Moduli import chinese  #62 (line in Coconut source)
from prelude.Math.NumberTheory.Moduli import chineseSomeMod  #62 (line in Coconut source)
from prelude.Math.NumberTheory.Moduli import cyclicGroup  #62 (line in Coconut source)
from prelude.Math.NumberTheory.Moduli import CGDoubleOddPrimePower  #62 (line in Coconut source)
from prelude.Math.NumberTheory.Moduli import CGOddPrimePower  #62 (line in Coconut source)
from prelude.Math.NumberTheory.Moduli import discreteLogarithm  #62 (line in Coconut source)
from prelude.Math.NumberTheory.Moduli import isMultElement  #62 (line in Coconut source)
from prelude.Math.NumberTheory.Moduli import isPrimitiveRoot  #62 (line in Coconut source)
from prelude.Math.NumberTheory.Moduli import jacobi  #62 (line in Coconut source)
from prelude.Math.NumberTheory.Moduli import MinusOne  #62 (line in Coconut source)
from prelude.Math.NumberTheory.Moduli import MultMod  #62 (line in Coconut source)
from prelude.Math.NumberTheory.Moduli import sfactors  #62 (line in Coconut source)
from prelude.Math.NumberTheory.Moduli import sfactorsToCyclicGroup  #62 (line in Coconut source)
from prelude.Math.NumberTheory.Moduli import sqrtsMod  #62 (line in Coconut source)
from prelude.Math.NumberTheory.Moduli import sqrtsModFactorisation  #62 (line in Coconut source)
from prelude.Math.NumberTheory.Moduli import sqrtsModPrime  #62 (line in Coconut source)
from prelude.Math.NumberTheory.Moduli import sqrtsModPrimePower  #62 (line in Coconut source)
from prelude.Math.NumberTheory.Moduli import symbolToNum  #62 (line in Coconut source)
from prelude.Math.NumberTheory.Moduli import Zero  #62 (line in Coconut source)
from prelude.Math.NumberTheory.Moduli import Cbrt  #83 (line in Coconut source)
from prelude.Math.NumberTheory.Moduli.Equations import solveLinear  #84 (line in Coconut source)
from prelude.Math.NumberTheory.Moduli.Equations import solveQuadratic  #84 (line in Coconut source)
from prelude.Math.NumberTheory.Prefactored import fromValue  #85 (line in Coconut source)
from prelude.Math.NumberTheory.Primes import factorBack  #86 (line in Coconut source)
from prelude.Math.NumberTheory.Primes import factorise  #86 (line in Coconut source)
from prelude.Math.NumberTheory.Primes import isPrime  #86 (line in Coconut source)
from prelude.Math.NumberTheory.Primes import nextPrime  #86 (line in Coconut source)
from prelude.Math.NumberTheory.Primes import precPrime  #86 (line in Coconut source)
from prelude.Math.NumberTheory.Primes import Prime  #86 (line in Coconut source)
from prelude.Math.NumberTheory.Primes import primes  #86 (line in Coconut source)
from prelude.Math.NumberTheory.Primes.Counting import nthPrime  #95 (line in Coconut source)
from prelude.Math.NumberTheory.Primes.Counting import primeCount  #95 (line in Coconut source)
from prelude.Math.NumberTheory.Primes import Testing  #96 (line in Coconut source)
from prelude.Math.NumberTheory.Quadratic import EisensteinIntegers as E  #97 (line in Coconut source)
from prelude.Math.NumberTheory.Quadratic import GaussianIntegers as G  #97 (line in Coconut source)
from prelude.Math.NumberTheory.Recurrences import bernoulli  #101 (line in Coconut source)
from prelude.Math.NumberTheory.Recurrences import binomial  #101 (line in Coconut source)
from prelude.Math.NumberTheory.Recurrences import binomialFactors  #101 (line in Coconut source)
from prelude.Math.NumberTheory.Recurrences import binomialLine  #101 (line in Coconut source)
from prelude.Math.NumberTheory.Recurrences import binomialRotated  #101 (line in Coconut source)
from prelude.Math.NumberTheory.Recurrences import euler  #101 (line in Coconut source)
from prelude.Math.NumberTheory.Recurrences import eulerian1  #101 (line in Coconut source)
from prelude.Math.NumberTheory.Recurrences import eulerian2  #101 (line in Coconut source)
from prelude.Math.NumberTheory.Recurrences import eulerPolyAt1  #101 (line in Coconut source)
from prelude.Math.NumberTheory.Recurrences import factorial  #101 (line in Coconut source)
from prelude.Math.NumberTheory.Recurrences import factorialFactors  #101 (line in Coconut source)
from prelude.Math.NumberTheory.Recurrences import faulhaberPoly  #101 (line in Coconut source)
from prelude.Math.NumberTheory.Recurrences import fibonacci  #101 (line in Coconut source)
from prelude.Math.NumberTheory.Recurrences import generalLucas  #101 (line in Coconut source)
from prelude.Math.NumberTheory.Recurrences import lah  #101 (line in Coconut source)
from prelude.Math.NumberTheory.Recurrences import lucas  #101 (line in Coconut source)
from prelude.Math.NumberTheory.Recurrences import partition  #101 (line in Coconut source)
from prelude.Math.NumberTheory.Recurrences import stirling1  #101 (line in Coconut source)
from prelude.Math.NumberTheory.Recurrences import stirling2  #101 (line in Coconut source)
from prelude.Math.NumberTheory.Roots import exactRoot  #122 (line in Coconut source)
from prelude.Math.NumberTheory.Roots import highestPower  #122 (line in Coconut source)
from prelude.Math.NumberTheory.Roots import integerRoot  #122 (line in Coconut source)
from prelude.Math.NumberTheory.Roots import integerSquareRoot  #122 (line in Coconut source)
from prelude.Math.NumberTheory.SmoothNumbers import fromList  #128 (line in Coconut source)
from prelude.Math.NumberTheory.SmoothNumbers import isSmooth  #128 (line in Coconut source)
from prelude.Math.NumberTheory.SmoothNumbers import smoothOver  #128 (line in Coconut source)
from prelude.Math.NumberTheory.Zeta import betas  #129 (line in Coconut source)
from prelude.Math.NumberTheory.Zeta import betasOdd  #129 (line in Coconut source)
from prelude.Math.NumberTheory.Zeta import zetaHurwitz  #129 (line in Coconut source)
from prelude.Math.NumberTheory.Zeta import zetas  #129 (line in Coconut source)
from prelude.Math.NumberTheory.Zeta import zetasEven  #129 (line in Coconut source)
from prelude.tests.helpers import raised  #130 (line in Coconut source)

ι = G.ι  #132 (line in Coconut source)
ω = E.ω  #133 (line in Coconut source)


# Roots, and residues:


def test_roots():  #139 (line in Coconut source)
    numbers = [*range(200), 10**40, 10**40 - 1, 7**33]  #140 (line in Coconut source)
    assert all(  #141 (line in Coconut source)
        (integerRoot(k, n)**k <= n < (integerRoot(k, n) + 1)**k  #142 (line in Coconut source)
        for n in numbers for k in range(1, 6)))  #143 (line in Coconut source)
    assert integerSquareRoot(10**40 - 1) == 10**20 - 1  #145 (line in Coconut source)
    assert exactRoot(3, 343) == Just(7) and exactRoot(3, 344) == Nothing()  #146 (line in Coconut source)
    assert highestPower(7**33) == (7, 33)  #147 (line in Coconut source)



def test_mod():  #150 (line in Coconut source)
    x = Mod(3, 10)  #151 (line in Coconut source)
    assert show(x) == "(3 `modulo` 10)"  #152 (line in Coconut source)
    assert (x + 9, x * 4, 1 - x, x**-1, (_coconut_op_U5e_U25)(x, 4)) == tuple(  #153 (line in Coconut source)
        (Mod(n, 10) for n in (2, 2, 8, 7, 1)))  #154 (line in Coconut source)
    assert invertMod(x) == Just(Mod(7, 10)) and invertMod(Mod(4, 10)) == Nothing()  #156 (line in Coconut source)
    assert Mod(3, 10) + Mod(4, 15) == Mod(2, 5)  #157 (line in Coconut source)
    assert (isinstance)(raised(lambda: Mod(4, 10)**-1), ZeroDivisionError)  #158 (line in Coconut source)


# Primes:



def test_primes_as_an_enum():  #164 (line in Coconut source)
    p = nextPrime(101)  #165 (line in Coconut source)
    assert show([p, succ(p), pred(p)]) == "[Prime 101,Prime 103,Prime 97]"  #166 (line in Coconut source)
    assert [q.unPrime for q in enumFromTo(p, precPrime(130))] == [  #167 (line in Coconut source)
        101, 103, 107, 109, 113, 127]  #168 (line in Coconut source)
    assert [q.unPrime for q in enumFromThenTo(p, nextPrime(107), precPrime(150))] == [  #170 (line in Coconut source)
        101, 107, 113, 131, 137, 149]  #171 (line in Coconut source)
    assert [  #173 (line in Coconut source)
        q.unPrime for q in enumFromThenTo(Prime(29), Prime(23), Prime(5))  #174 (line in Coconut source)
        ] == [29, 23, 17, 11, 5]  #175 (line in Coconut source)
    assert (fromEnum(precPrime(100)), toEnum(25, Prime)) == (25, Prime(97))  #176 (line in Coconut source)
    assert _coconut_iter_getitem(primes, 10**4) == Prime(104743)  #177 (line in Coconut source)
    assert read("Prime 7", Prime[int]) == Prime(7)  #178 (line in Coconut source)
    assert raised(lambda: precPrime(1)) is not None  #179 (line in Coconut source)



def test_factorise():  #182 (line in Coconut source)
    assert all((factorBack(factorise(n)) == n for n in range(1, 500)))  #183 (line in Coconut source)
    assert show(factorise(2**64 + 1)) == "[(Prime 274177,1),(Prime 67280421310721,1)]"  #184 (line in Coconut source)
    assert factorise(-12) == [(Prime(2), 2), (Prime(3), 1)]  #185 (line in Coconut source)



def test_primality():  #188 (line in Coconut source)
    sieved = {p.unPrime for p in enumFromTo(Prime(2), Prime(1999))}  #189 (line in Coconut source)
    assert all(  #190 (line in Coconut source)
        (Testing.isPrime(n) == isJust(isPrime(n)) == Testing.isCertifiedPrime(n)  #191 (line in Coconut source)
        == Testing.bailliePSW(n) == Testing.millerRabinV(3, n)  #192 (line in Coconut source)
        == Testing.trialDivisionPrimeTo(50, n) == (n in sieved)  #193 (line in Coconut source)
        for n in range(1, 2000)))  #194 (line in Coconut source)
    assert not Testing.isPrime(3317044064679887385961981)  #196 (line in Coconut source)
    assert Testing.isCertifiedPrime(2**127 - 1)  #197 (line in Coconut source)
    # a strong pseudoprime
    assert Testing.isStrongFermatPP(2047, 2) and Testing.isFermatPP(561, 2)  #199 (line in Coconut source)



def test_counting():  #202 (line in Coconut source)
    assert [primeCount(10**k) for k in range(8)] == [  #203 (line in Coconut source)
        0, 4, 25, 168, 1229, 9592, 78498, 664579]  #204 (line in Coconut source)
    assert nthPrime(10**5) == Prime(1299709)  #206 (line in Coconut source)


# Factors without factoring:



def test_coprimes():  #212 (line in Coconut source)
    start = Coprimes.singleton(210, 1)  #213 (line in Coconut source)
    assert Coprimes.insert(360, 1, start).unCoprimes == [(7, 1), (5, 2), (3, 3), (2, 4)]  #214 (line in Coconut source)
    assert Coprimes.splitIntoCoprimes([(140, 1), (165, 1)]).unCoprimes == [  #215 (line in Coconut source)
        (28, 1), (33, 1), (5, 2)]  #216 (line in Coconut source)
    assert mappend(start, Coprimes.singleton(360, 1)).unCoprimes == [  #218 (line in Coconut source)
        (7, 1), (5, 2), (3, 3), (2, 4)]  #219 (line in Coconut source)



def test_prefactored():  #223 (line in Coconut source)
    x = fromValue(2**89 - 1) * fromValue(2**107 - 1)  #224 (line in Coconut source)
    assert {(p.unPrime.prefValue, k) for p, k in factorise(x**2)} == {  #225 (line in Coconut source)
        (2**89 - 1, 2), (2**107 - 1, 2)}  #226 (line in Coconut source)
    assert totient(x).prefValue == (2**89 - 2) * (2**107 - 2)  #228 (line in Coconut source)



def test_smooth_numbers():  #231 (line in Coconut source)
    basis = fromList([2, 5])  #232 (line in Coconut source)
    assert (list)(_coconut_iter_getitem(smoothOver(basis), _coconut.slice(None, 10))) == [1, 2, 4, 5, 8, 10, 16, 20, 25, 32]  #233 (line in Coconut source)
    assert _coconut_iter_getitem(smoothOver(fromList([2, 3, 5])), 1690) == 2125764000  #234 (line in Coconut source)
    assert (isSmooth(basis, 60), isSmooth(basis, 50)) == (False, True)  #235 (line in Coconut source)
    assert isSmooth(fromList([4, 3, 6, 10, 7]), 6)  #236 (line in Coconut source)


# Moduli:



def test_chinese():  #242 (line in Coconut source)
    assert chinese((1, 2), (2, 3)) == Just((-1, 6))  #243 (line in Coconut source)
    assert chinese((3, 4), (2, 6)) == Nothing()  #244 (line in Coconut source)
    assert chineseSomeMod(Mod(3, 4), Mod(5, 6)) == Just(Mod(11, 12))  #245 (line in Coconut source)
    assert (  #246 (line in Coconut source)
        chineseSomeMod(Mod(3, 4), 7) == Just(7)  #247 (line in Coconut source)
        and chineseSomeMod(Mod(3, 4), 6) == Nothing())  #248 (line in Coconut source)



def test_square_roots():  #252 (line in Coconut source)
    assert sqrtsModFactorisation(1, factorise(60)) == [1, 49, 41, 29, 31, 19, 11, 59]  #253 (line in Coconut source)
    assert list(sqrtsModPrimePower(9, Prime(3), 3)) == [3, 12, 21, 24, 6, 15]  #254 (line in Coconut source)
    assert [list(sqrtsModPrime(n, Prime(5))) for n in (1, 0, 2)] == [[1, 4], [0,], []]  #255 (line in Coconut source)
    assert all(  #256 (line in Coconut source)
        (sorted(sqrtsModFactorisation(n, factorise(m))) == [  #257 (line in Coconut source)
            r for r in range(m) if (r * r - n) % m == 0]  #258 (line in Coconut source)
        for m in range(1, 73) for n in range(m)))  #260 (line in Coconut source)
    p = nextPrime(10**40)  #262 (line in Coconut source)
    root = next(iter(sqrtsMod(sfactors(p.unPrime), Mod(4, p.unPrime))))  #263 (line in Coconut source)
    assert root in (Mod(2, p.unPrime), Mod(-2, p.unPrime))  #264 (line in Coconut source)



def test_jacobi_symbol():  #267 (line in Coconut source)
    assert (jacobi(1001, 9911), jacobi(1001, 9907)) == (Zero(), MinusOne())  #268 (line in Coconut source)
    assert all(  #269 (line in Coconut source)
        (symbolToNum(jacobi(a, p)) == (  #270 (line in Coconut source)
            0 if a % p == 0 else 1 if sqrtsModPrime(a, Prime(p)) else -1)  #271 (line in Coconut source)
        for p in (3, 5, 7, 11, 13) for a in range(p)))  #273 (line in Coconut source)



def test_equations():  #277 (line in Coconut source)
    def _coconut_lambda_0(m, xs):  #278 (line in Coconut source)
        return [Mod(x, m) for x in xs]  #278 (line in Coconut source)

    mods = _coconut_lambda_0  #278 (line in Coconut source)
    assert solveLinear(Mod(6, 10), Mod(4, 10)) == mods(10, [1, 6])  #279 (line in Coconut source)
    assert solveQuadratic(sfactors(32), Mod(1, 32), Mod(0, 32), Mod(-17, 32)) == mods(  #280 (line in Coconut source)
        32, [9, 25, 7, 23])  #281 (line in Coconut source)
    assert all(  #283 (line in Coconut source)
        (sorted(solveQuadratic(sfactors(m), Mod(a, m), Mod(b, m), Mod(c, m)))  #284 (line in Coconut source)
        == mods(m, [x for x in range(m) if (a * x * x + b * x + c) % m == 0])  #285 (line in Coconut source)
        for m in (6, 8, 9) for a in range(m) for b in range(m) for c in range(m)))  #286 (line in Coconut source)



def test_cyclic_groups():  #290 (line in Coconut source)
    assert cyclicGroup(169) == Just(CGOddPrimePower(Prime(13), 2))  #291 (line in Coconut source)
    assert sfactorsToCyclicGroup(sfactors(2 * 13**3)) == Just(  #292 (line in Coconut source)
        CGDoubleOddPrimePower(Prime(13), 3))  #293 (line in Coconut source)
    assert cyclicGroup(52) == Nothing()  #295 (line in Coconut source)
    group = fromJust(cyclicGroup(13))  #296 (line in Coconut source)
    root = fromJust(isPrimitiveRoot(group, Mod(2, 13)))  #297 (line in Coconut source)
    assert isPrimitiveRoot(group, Mod(1, 13)) == Nothing()  #298 (line in Coconut source)
    assert discreteLogarithm(group, root, fromJust(isMultElement(Mod(11, 13)))) == 7  #299 (line in Coconut source)



@pytest.mark.parametrize("m", [2, 4, 7, 27, 50, 162, 10007])  #302 (line in Coconut source)
def test_discrete_logarithms(m: int):  #303 (line in Coconut source)
    group = fromJust(cyclicGroup(m))  #304 (line in Coconut source)
    root = next(  #305 (line in Coconut source)
        (r  #306 (line in Coconut source)
        for b in range(1, m)  #307 (line in Coconut source)
        for r in isPrimitiveRoot(group, Mod(b, m))  #308 (line in Coconut source)
        if r is not None))  #309 (line in Coconut source)
    generator = root.unPrimitiveRoot.multElement  #311 (line in Coconut source)
    units = [x for x in range(1, min(m, 200)) if math.gcd(x, m) == 1]  #312 (line in Coconut source)
    assert all(  #313 (line in Coconut source)
        (generator**discreteLogarithm(group, root, MultMod(Mod(x, m))) == Mod(x, m)  #314 (line in Coconut source)
        for x in units))  #315 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_discrete_logarithms)  #302 (line in Coconut source)


def test_mult_mod():  #319 (line in Coconut source)
    x = MultMod(Mod(3, 10))  #320 (line in Coconut source)
    assert mappend(x, x) == MultMod(Mod(9, 10)) and mappend(x, mempty) == x  #321 (line in Coconut source)
    assert stimes(-1, x) == MultMod(Mod(7, 10)) and stimes(4, x) == MultMod(Mod(1, 10))  #322 (line in Coconut source)



def test_cubic_symbol():  #325 (line in Coconut source)
    assert show(Cbrt.cubicSymbol(45 + 23 * ω, 11 - 30 * ω)) == "0"  #326 (line in Coconut source)
    assert show(Cbrt.cubicSymbol(31 - ω, 1 + 10 * ω)) == "ω"  #327 (line in Coconut source)
    assert stimes(-1, Cbrt.Omega()) == Cbrt.OmegaSquare()  #328 (line in Coconut source)
    numbers = [x + y * ω for x in range(-2, 3) for y in range(-2, 3)]  #329 (line in Coconut source)
    # Euler's criterion
    assert all(  #331 (line in Coconut source)
        ((a**((q.norm() - 1) // 3) - Cbrt.symbolToNum(Cbrt.cubicSymbol(a, q))) % q == 0  #332 (line in Coconut source)
        for p in _coconut_iter_getitem(E.primes, _coconut.slice(1, 7)) for q in [p.unPrime,] for a in numbers))  #333 (line in Coconut source)


# Quadratic integers:



def test_quadratic_primes():  #340 (line in Coconut source)
    assert show((list)(_coconut_iter_getitem(G.primes, _coconut.slice(None, 10)))) == "[" + ",".join(  #341 (line in Coconut source)
        ("Prime " + x  #342 (line in Coconut source)
        for x in "1+ι 2+ι 1+2*ι 3 3+2*ι 2+3*ι 4+ι 1+4*ι 5+2*ι 2+5*ι".split())  #343 (line in Coconut source)
        ) + "]"  #344 (line in Coconut source)
    assert show((list)(_coconut_iter_getitem(E.primes, _coconut.slice(None, 10)))) == "[" + ",".join(  #345 (line in Coconut source)
        ("Prime " + x  #346 (line in Coconut source)
        for x in "2+ω 2 3+2*ω 3+ω 4+3*ω 4+ω 5+3*ω 5+2*ω 5 6+5*ω".split())  #347 (line in Coconut source)
        ) + "]"  #348 (line in Coconut source)



def test_quadratic_arithmetic():  #351 (line in Coconut source)
    assert (  #352 (line in Coconut source)
        (2 + 3 * ι) * (1 - ι) == 5 + ι and ι**2 == -1 and ω**3 == 1 and ω**2 + ω + 1 == 0)  #353 (line in Coconut source)
    assert (abs(-3 - 4 * ι), signum(-3 - 4 * ι)) == (3 + 4 * ι, -1)  #355 (line in Coconut source)
    assert hash(3 + 0 * ι) == hash(3)  #356 (line in Coconut source)
    assert G.associates(2 + ι) == [2 + ι, -1 + 2 * ι, -2 - ι, 1 - 2 * ι]  #357 (line in Coconut source)
    assert show(E.ids) == "[1,1+ω,ω,-1,-1-ω,-ω]"  #358 (line in Coconut source)



@pytest.mark.parametrize("unit", [ι, ω])  #361 (line in Coconut source)
def test_quadratic_factors(unit: T.Any):  #362 (line in Coconut source)
    numbers = [a + b * unit for a in range(-7, 8) for b in range(-7, 8) if a or b]  #363 (line in Coconut source)
    assert all((abs(factorBack(factorise(z)) * (1 + 0 * unit)) == abs(z) for z in numbers))  #364 (line in Coconut source)
    assert all((abs(z) * signum(z) == z for z in numbers))  #365 (line in Coconut source)
    assert all(  #366 (line in Coconut source)
        (isJust(isPrime(z)) == ([k for _, k in factorise(z)] == [1,]) for z in numbers))  #367 (line in Coconut source)
    assert all(  #369 (line in Coconut source)
        ((x // y) * y + x % y == x and (x % y).norm() < y.norm()  #370 (line in Coconut source)
        for x in numbers[::7] for y in numbers[::5]))  #371 (line in Coconut source)
    assert show(factorise(5 + 0 * ι)) == "[(Prime 2+ι,1),(Prime 1+2*ι,1)]"  #373 (line in Coconut source)


# Arithmetic functions:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_quadratic_factors)  #361 (line in Coconut source)


_DIVISORS = {n: {d for d in range(1, n + 1) if n % d == 0} for n in range(1, 200)}  #379 (line in Coconut source)


def test_divisors():  #382 (line in Coconut source)
    assert divisorsList(60) == [1, 2, 4, 3, 6, 12, 5, 10, 20, 15, 30, 60]  #383 (line in Coconut source)
    assert all(  #384 (line in Coconut source)
        (divisors(n) == found and tau(n) == len(found)  #385 (line in Coconut source)
        and divisorsTo(20, n) == {d for d in found if d <= 20}  #386 (line in Coconut source)
        and all((sigma(j, n) == sum((d**j for d in found)) for j in range(4)))  #387 (line in Coconut source)
        for n, found in _DIVISORS.items()))  #388 (line in Coconut source)



def test_totients():  #392 (line in Coconut source)
    assert totient(10**40) == 4 * 10**39  #393 (line in Coconut source)
    assert all(  #394 (line in Coconut source)
        (totient(n) == len([k for k in range(n) if math.gcd(k, n) == 1])  #395 (line in Coconut source)
        and sum((jordan(3, d) for d in found)) == n**3  #396 (line in Coconut source)
        for n, found in _DIVISORS.items()))  #397 (line in Coconut source)
    assert runFunctionOverBlock(carmichaelA, 1, 10) == (1, 1, 2, 2, 4, 2, 6, 2, 6, 4)  #399 (line in Coconut source)
    assert (carmichael(561), carmichael(2**10)) == (80, 256)  #400 (line in Coconut source)



def test_other_functions():  #403 (line in Coconut source)
    assert [ramanujan(n) for n in (1, 2, 3, 4, 5, 6, 7, 1000)] == [  #404 (line in Coconut source)
        1, -24, 252, -1472, 4830, -6048, -16744, -30328412970240000]  #405 (line in Coconut source)
    numbers = range(1, 13)  #407 (line in Coconut source)
    assert [runMoebius(moebius(n)) for n in numbers] == [  #408 (line in Coconut source)
        1, -1, -1, 0, -1, 1, -1, 0, 0, 1, -1, 0]  #409 (line in Coconut source)
    assert [liouville(n) for n in numbers] == [1, -1, -1, 1, -1, 1, -1, -1, 1, 1, -1, -1]  #411 (line in Coconut source)
    assert [expMangoldt(n) for n in numbers] == [1, 2, 3, 2, 5, 1, 7, 2, 3, 1, 11, 1]  #412 (line in Coconut source)
    assert (smallOmega(60), bigOmega(60), isNFree(2, 12), isNFree(3, 12)) == (  #413 (line in Coconut source)
        3, 4, False, True)  #414 (line in Coconut source)



def test_combined_functions():  #418 (line in Coconut source)
    both = tauA + 2 * sigmaA(1)  #419 (line in Coconut source)
    assert both(60) == tau(60) + 2 * sigma(1, 60) == 348  #420 (line in Coconut source)
    assert (abs(-tauA) / 2 - 1)(60) == 5  #421 (line in Coconut source)



@pytest.mark.parametrize("low", [1, 123, 2**20 - 50, 10**9])  #424 (line in Coconut source)
def test_sieves(low: int):  #425 (line in Coconut source)
    numbers = range(low, low + 100)  #426 (line in Coconut source)
    assert sieveBlockMoebius(low, 100) == tuple(map(moebius, numbers))  #427 (line in Coconut source)
    assert runFunctionOverBlock(sigmaA(2), low, 100) == tuple(  #428 (line in Coconut source)
        (sigma(2, n) for n in numbers))  #429 (line in Coconut source)
    assert sieveBlock(additiveSieveBlockConfig(lambda _, k: k), low, 100) == tuple(  #431 (line in Coconut source)
        map(bigOmega, numbers))  #432 (line in Coconut source)
    assert list(nFreesBlock(3, low, 100)) == [n for n in numbers if isNFree(3, n)]  #434 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_sieves)  #424 (line in Coconut source)


def test_sums():  #437 (line in Coconut source)
    assert [mertens(10**k) for k in range(8)] == [1, -1, 1, 2, -23, -48, 212, 1037]  #438 (line in Coconut source)
    assert totientSum(121) == 4496 == sum(map(totient, range(1, 122)))  #439 (line in Coconut source)
    assert (list)(_coconut_iter_getitem(nFrees(2), _coconut.slice(None, 10))) == [1, 2, 3, 5, 6, 7, 10, 11, 13, 14]  #440 (line in Coconut source)
    assert list(nFrees(1)) == [1,]  #441 (line in Coconut source)



def test_inverses():  #444 (line in Coconut source)
    assert sorted(asSetOfPreimages(inverseTotient, 120)) == [  #445 (line in Coconut source)
        143,  #446 (line in Coconut source)
        155,  #447 (line in Coconut source)
        175,  #448 (line in Coconut source)
        183,  #449 (line in Coconut source)
        225,  #450 (line in Coconut source)
        231,  #451 (line in Coconut source)
        244,  #452 (line in Coconut source)
        248,  #453 (line in Coconut source)
        286,  #454 (line in Coconut source)
        308,  #455 (line in Coconut source)
        310,  #456 (line in Coconut source)
        350,  #457 (line in Coconut source)
        366,  #458 (line in Coconut source)
        372,  #459 (line in Coconut source)
        396,  #460 (line in Coconut source)
        450,  #461 (line in Coconut source)
        462]  #462 (line in Coconut source)
    assert [inverseTotient(f, 120) for f in (const(1), ident, MinNatural, MaxNatural)] == [  #464 (line in Coconut source)
        17, 4904, MinNatural(143), MaxNatural(462)]  #465 (line in Coconut source)
    assert inverseTotient(MinNatural, 7) == NoMinimum() and inverseTotient(ident, 7) == 0  #467 (line in Coconut source)
    assert asSetOfPreimages(inverseSigma, 120) == {54, 56, 87, 95}  #468 (line in Coconut source)
    assert asSetOfPreimages(_coconut_partial(inverseJordan, 2), 192) == {15, 16}  #469 (line in Coconut source)
    assert asSetOfPreimages(_coconut_partial(inverseSigmaK, 2), 850) == {24, 26}  #470 (line in Coconut source)
    assert asSetOfPreimages(_coconut_partial(inverseJordan, 15), jordan(15, 19)) == {19}  #471 (line in Coconut source)
    factorials = (list)(_coconut_iter_getitem(factorial, _coconut.slice(1, 11)))  #472 (line in Coconut source)
    assert [inverseTotient(const(1), n) for n in factorials] == [  #473 (line in Coconut source)
        2, 3, 4, 10, 17, 49, 93, 359, 1138, 3802]  #474 (line in Coconut source)
    assert [inverseSigma(const(1), n) for n in factorials] == [  #476 (line in Coconut source)
        1, 0, 1, 3, 4, 15, 33, 111, 382, 1195]  #477 (line in Coconut source)


# Recurrences:



def test_linear_recurrences():  #484 (line in Coconut source)
    assert (list)(_coconut_iter_getitem(factorial, _coconut.slice(None, 8))) == [1, 1, 2, 6, 24, 120, 720, 5040]  #485 (line in Coconut source)
    assert factorBack(factorialFactors(30)) == math.factorial(30)  #486 (line in Coconut source)
    assert all(  #487 (line in Coconut source)
        (f(n) + f(n + 1) == f(n + 2) for f in (fibonacci, lucas) for n in range(-10, 10)))  #488 (line in Coconut source)
    assert (fibonacci(0), fibonacci(1), lucas(0), lucas(1)) == (0, 1, 2, 1)  #490 (line in Coconut source)
    assert generalLucas(1, -1, 10) == (55, 89, 123, 199)  #491 (line in Coconut source)



def test_binomials():  #494 (line in Coconut source)
    assert _coconut_iter_getitem(binomial, 5) == binomialLine(5) == [1, 5, 10, 10, 5, 1]  #495 (line in Coconut source)
    assert (list)(_coconut_iter_getitem(_coconut_iter_getitem(binomialRotated, 2), _coconut.slice(None, 6))) == [1, 3, 6, 10, 15, 21]  #496 (line in Coconut source)
    assert all(  #497 (line in Coconut source)
        (factorBack(binomialFactors(n, k)) == math.comb(n, k)  #498 (line in Coconut source)
        for n in range(15) for k in range(n + 1)))  #499 (line in Coconut source)



def test_triangles():  #503 (line in Coconut source)
    assert [_coconut_iter_getitem(t, 4) for t in (stirling1, stirling2, lah, eulerian1, eulerian2)] == [  #504 (line in Coconut source)
        [0, 6, 11, 6, 1],  #505 (line in Coconut source)
        [0, 1, 7, 6, 1],  #506 (line in Coconut source)
        [120, 240, 120, 20, 1],  #507 (line in Coconut source)
        [1, 11, 11, 1],  #508 (line in Coconut source)
        [1, 22, 58, 24]]  #509 (line in Coconut source)



def test_bernoulli():  #513 (line in Coconut source)
    assert (list)(_coconut_iter_getitem(bernoulli, _coconut.slice(None, 9))) == [  #514 (line in Coconut source)
        1,  #515 (line in Coconut source)
        Fraction(-1, 2),  #516 (line in Coconut source)
        Fraction(1, 6),  #517 (line in Coconut source)
        0,  #518 (line in Coconut source)
        Fraction(-1, 30),  #519 (line in Coconut source)
        0,  #520 (line in Coconut source)
        Fraction(1, 42),  #521 (line in Coconut source)
        0,  #522 (line in Coconut source)
        Fraction(-1, 30)]  #523 (line in Coconut source)
    assert (list)(_coconut_iter_getitem(euler, _coconut.slice(None, 9))) == [1, 0, -1, 0, 5, 0, -61, 0, 1385]  #525 (line in Coconut source)
    assert (list)(_coconut_iter_getitem(eulerPolyAt1, _coconut.slice(None, 6))) == [  #526 (line in Coconut source)
        1, Fraction(1, 2), 0, Fraction(-1, 4), 0, Fraction(1, 2)]  #527 (line in Coconut source)
    assert all(  #529 (line in Coconut source)
        (sum((c * n**i for i, c in enumerate(faulhaberPoly(p)))) == sum(  #530 (line in Coconut source)
            (k**p for k in range(1, n + 1)))  #531 (line in Coconut source)
        for p in range(1, 6) for n in range(8)))  #533 (line in Coconut source)



def test_partitions():  #537 (line in Coconut source)
    assert (list)(_coconut_iter_getitem(partition, _coconut.slice(None, 10))) == [1, 1, 2, 3, 5, 7, 11, 15, 22, 30]  #538 (line in Coconut source)
    assert _coconut_iter_getitem(partition, 1000) == 24061467864032622473692149727991  #539 (line in Coconut source)



def test_zeta():  #542 (line in Coconut source)
    assert (list)(_coconut_iter_getitem(zetasEven, _coconut.slice(None, 4))) == [  #543 (line in Coconut source)
        Exact(0, Fraction(-1, 2)),  #544 (line in Coconut source)
        Exact(2, Fraction(1, 6)),  #545 (line in Coconut source)
        Exact(4, Fraction(1, 90)),  #546 (line in Coconut source)
        Exact(6, Fraction(1, 945))]  #547 (line in Coconut source)
    assert (list)(_coconut_iter_getitem(betasOdd, _coconut.slice(None, 3))) == [  #549 (line in Coconut source)
        Exact(1, Fraction(1, 4)), Exact(3, Fraction(1, 32)), Exact(5, Fraction(5, 1536))]  #550 (line in Coconut source)
    assert _coconut_iter_getitem(zetas(1e-14), 1) == math.inf  #552 (line in Coconut source)
    assert (list)(_coconut_iter_getitem(zetas(1e-14), _coconut.slice(2, 5))) == pytest.approx(  #553 (line in Coconut source)
        [math.pi**2 / 6, 1.2020569031595942, math.pi**4 / 90], abs=1e-14)  #554 (line in Coconut source)
    assert (list)(_coconut_iter_getitem(betas(1e-14), _coconut.slice(None, 4))) == pytest.approx(  #556 (line in Coconut source)
        [0.5, math.pi / 4, 0.915965594177219, math.pi**3 / 32], abs=1e-14)  #557 (line in Coconut source)
    assert _coconut_iter_getitem(zetaHurwitz(1e-14, 0.25), 0) == pytest.approx(0.25)  #559 (line in Coconut source)


# Equations and curves:



def test_cornacchia():  #565 (line in Coconut source)
    assert cornacchia(3, 700) == [(5, 15), (25, 5), (20, 10)]  #566 (line in Coconut source)
    assert all(  #567 (line in Coconut source)
        (sorted(cornacchia(d, m)) == [  #568 (line in Coconut source)
            (x, y) for x in range(1, m) for y in range(1, m) if x * x + d * y * y == m]  #569 (line in Coconut source)
        for m in range(2, 30) for d in range(1, m) if math.gcd(d, m) == 1))  #571 (line in Coconut source)



def test_montgomery_curves():  #575 (line in Coconut source)
    p = fromJust(Montgomery.newPoint(6, 4 * 10**9 + 7))  #576 (line in Coconut source)
    times = Montgomery.multiply  #577 (line in Coconut source)
    assert times(1, p) == p != times(2, p)  #578 (line in Coconut source)
    assert times(5, p) == Montgomery.add(p, times(3, p), times(2, p))  #579 (line in Coconut source)
    assert Montgomery.double(times(4, p)) == times(8, p)  #580 (line in Coconut source)
    assert Montgomery.newPoint(5, 4 * 10**9 + 7) == Nothing()  #581 (line in Coconut source)


# Dirichlet characters:



def test_roots_of_unity():  #587 (line in Coconut source)
    root = D.toRootOfUnity(Fraction(5, 6))  #588 (line in Coconut source)
    assert show(root) == "e^(5πi/3)" and show(stimes(3, root)) == "-1"  #589 (line in Coconut source)
    assert mappend(root, stimes(-1, root)) == D.toRootOfUnity(0)  #590 (line in Coconut source)
    assert D.toComplex(D.toRootOfUnity(Fraction(1, 4))) == 1j  #591 (line in Coconut source)



@pytest.mark.parametrize("n", [1, 2, 4, 8, 9, 15, 24, 45, 64])  #594 (line in Coconut source)
def test_dirichlet_characters(n: int):  #595 (line in Coconut source)
    units = [a for a in range(n) if math.gcd(a, n) == 1]  #596 (line in Coconut source)
    chars = list(D.allChars(n))  #597 (line in Coconut source)
    one = D.NonZero(D.toRootOfUnity(0))  #598 (line in Coconut source)
    assert len(chars) == totient(n)  #599 (line in Coconut source)

    def check(i: int, chi: D.DirichletCharacter) -> bool:  #601 (line in Coconut source)
        table = D.evalAll(chi)  #602 (line in Coconut source)
        total = sum((D.orZeroToNum(D.toComplex, x) for x in table))  #603 (line in Coconut source)
        order = D.orderChar(chi)  #604 (line in Coconut source)
        small = D.makePrimitive(chi).getPrimitiveChar  #605 (line in Coconut source)
        bigger = fromJust(D.induced(3 * n, chi))  #606 (line in Coconut source)
        primitive = all(  #607 (line in Coconut source)
            (d == n or any((table[a] != one for a in units if (a - 1) % d == 0))  #608 (line in Coconut source)
            for d in divisors(n)))  #609 (line in Coconut source)
        return all([  #611 (line in Coconut source)
            D.characterNumber(chi) == i,  #612 (line in Coconut source)
            D.validChar(chi),  #613 (line in Coconut source)
            table == tuple(map(chi, range(n))),  #614 (line in Coconut source)
            all(  #615 (line in Coconut source)
                (mappend(table[a], table[b]) == table[a * b % n]  #616 (line in Coconut source)
                for a in units[:9]  #617 (line in Coconut source)
                for b in units[:9])),  #618 (line in Coconut source)
            table[1 % n] == one,  #620 (line in Coconut source)
            abs(total - (totient(n) if D.isPrincipal(chi) else 0)) < 1e-9,  #621 (line in Coconut source)
            isJust(D.isRealCharacter(chi)) == all(  #622 (line in Coconut source)
                (mappend(table[a], table[a]) == one for a in units)),  #623 (line in Coconut source)
            [j for j in range(1, order + 1) if D.isPrincipal(stimes(j, chi))] == [order,],  #625 (line in Coconut source)
            D.fromTable(n, table) == Just(chi),  #626 (line in Coconut source)
            isJust(D.isPrimitive(chi)) == primitive,  #627 (line in Coconut source)
            isJust(D.isPrimitive(small)) and D.induced(n, small) == Just(chi),  #628 (line in Coconut source)
            all(  #629 (line in Coconut source)
                (bigger(a) == (table[a % n] if math.gcd(a, 3 * n) == 1 else D.Zero())  #630 (line in Coconut source)
                for a in range(3 * n)))])  #631 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(check, None, lambda: {"int": lambda: int, "D": lambda: D, "bool": lambda: bool})  #601 (line in Coconut source)


    assert all(starmap(check, enumerate(chars)))  #635 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_dirichlet_characters)  #594 (line in Coconut source)


def test_jacobi_character():  #638 (line in Coconut source)
    chi = fromJust(D.jacobiCharacter(45))  #639 (line in Coconut source)
    assert [D.toRealFunction(chi, a) for a in range(45)] == [  #640 (line in Coconut source)
        symbolToNum(jacobi(a, 45)) for a in range(45)]  #641 (line in Coconut source)
    assert D.jacobiCharacter(44) == Nothing()  #643 (line in Coconut source)



def test_characters_as_an_enum():  #646 (line in Coconut source)
    chi = D.indexToChar(45, 5)  #647 (line in Coconut source)
    assert show(chi(7)) == "NonZero e^(2πi/3)"  #648 (line in Coconut source)
    assert (fromEnum(chi), fromEnum(succ(chi))) == (5, 6)  #649 (line in Coconut source)
    assert [fromEnum(c) for c in enumFromTo(chi, D.indexToChar(45, 8))] == [5, 6, 7, 8]  #650 (line in Coconut source)
    assert D.principalChar(45) == D.indexToChar(45, 0) == D.indexToChar(45, 24)  #651 (line in Coconut source)
