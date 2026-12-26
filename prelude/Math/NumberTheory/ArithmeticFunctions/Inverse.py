#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x3a944e3c

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../../prelude-source/Math/NumberTheory/ArithmeticFunctions/Inverse.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Math.NumberTheory.ArithmeticFunctions.Inverse (from arithmoi): which numbers have a given totient,
or sum of divisors.

    asSetOfPreimages(inverseTotient, 120)       # {143, 155, 175, ...}
    inverseTotient(const(1), 120)               # 17: how many there are
    inverseTotient(ident, 120)                  # 4904: their sum
    inverseTotient(MaxNatural, 120)             # MaxNatural 462

The first argument puts each number into a semiring (see Data.Semiring), with 1 as its one, and the
answers are added up there, so its zero means that there aren't any. This is Alekseyev's algorithm, which multiplies the Dirichlet series of the
primes that could divide an answer, keeping only the terms that can still lead to one.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-3])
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



if TYPE_CHECKING:  #15 (line in Coconut source)
    import typing as T  #15 (line in Coconut source)
else:  #15 (line in Coconut source)
    try:  #15 (line in Coconut source)
        T = _coconut.typing  #15 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #15 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #15 (line in Coconut source)

from prelude.Data.Semiring import Mul  #17 (line in Coconut source)
from prelude.Data.Semiring import plus  #17 (line in Coconut source)
from prelude.Data.Semiring import times  #17 (line in Coconut source)
from prelude.Data.Semiring import zero  #17 (line in Coconut source)
from prelude.Math.NumberTheory.ArithmeticFunctions.Class import ArithmeticFunction  #18 (line in Coconut source)
from prelude.Math.NumberTheory.ArithmeticFunctions.Class import runFunctionOnFactors  #18 (line in Coconut source)
from prelude.Math.NumberTheory.ArithmeticFunctions.Standard import divisorsListA  #22 (line in Coconut source)
from prelude.Math.NumberTheory.ArithmeticFunctions.Standard import jordanA  #22 (line in Coconut source)
from prelude.Math.NumberTheory.ArithmeticFunctions.Standard import sigmaA  #22 (line in Coconut source)
from prelude.Math.NumberTheory.Logarithms import integerLogBase  #27 (line in Coconut source)
from prelude.Math.NumberTheory.Primes.Internal import factor_int  #28 (line in Coconut source)
from prelude.Math.NumberTheory.Primes.Internal import is_prime  #28 (line in Coconut source)
from prelude.Math.NumberTheory.Primes.Internal import primes_between  #28 (line in Coconut source)
from prelude.Math.NumberTheory.Primes.Types import factorise  #33 (line in Coconut source)
from prelude.Math.NumberTheory.Primes.Types import Prime  #33 (line in Coconut source)
from prelude.Math.NumberTheory.Roots import exactRoot  #34 (line in Coconut source)
from prelude.Math.NumberTheory.Roots import integerRoot  #34 (line in Coconut source)
from prelude.base.classes import asTypeOf  #35 (line in Coconut source)
from prelude.base.deriving import deriving  #36 (line in Coconut source)
from prelude.base.deriving import Ord  #36 (line in Coconut source)
from prelude.base.types import Just  #37 (line in Coconut source)


class _Powers(_coconut.NamedTuple("_Powers", [("prime", 'int'), ("powers", '_coconut.typing.Sequence[int]')])):  #40 (line in Coconut source)
    """A prime that might divide an answer, and how many times it could."""  #41 (line in Coconut source)


    __slots__ = ()  #40 (line in Coconut source)
    _coconut_is_data = True  #40 (line in Coconut source)
    __match_args__ = ('prime', 'powers')  #40 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #40 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #40 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #40 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #40 (line in Coconut source)
    def __eq__(self, other):  #40 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #40 (line in Coconut source)
    def __hash__(self):  #40 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #40 (line in Coconut source)
    if not TYPE_CHECKING:  #40 (line in Coconut source)
        prime: int  #40 (line in Coconut source)
        powers: _coconut.typing.Sequence[int]  #40 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #40 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #40 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #40 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #40 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #40 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (prime, powers,) = _coconut.data_field_getters(2)  #40 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #40 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('prime', 'powers'))  #40 (line in Coconut source)

if TYPE_CHECKING:  #44 (line in Coconut source)
    _Series = _coconut.TypeAliasType("_Series", 'T.Dict[int, T.Any]')  # type: _coconut.typing.TypeAlias  #44 (line in Coconut source)
else:  #44 (line in Coconut source)
    _Series = _coconut_type_alias('_Series', 'T.Dict[int, T.Any]', _coconut.globals())  #44 (line in Coconut source)



def _times(n: int, xs: _Series, ys: _Series) -> _Series:  #47 (line in Coconut source)
    """The product of two Dirichlet series, with only the terms that divide n."""  #48 (line in Coconut source)
    return collectby(  #49 (line in Coconut source)
        (_coconut.operator.itemgetter((0))), (  #50 (line in Coconut source)
            (x * y, times(a, b))  #52 (line in Coconut source)
            for x, a in xs.items()  #53 (line in Coconut source)
            for y, b in ys.items()  #54 (line in Coconut source)
            if n % (x * y) == 0),  #55 (line in Coconut source)
        value_func=(_coconut.operator.itemgetter((1))),  #57 (line in Coconut source)
        reduce_func=plus)  #58 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_times)  #47 (line in Coconut source)


@_coconut_tco  #62 (line in Coconut source)
def _invert(  #62 (line in Coconut source)
    point: _coconut.typing.Callable[[int], T.Any],  #63 (line in Coconut source)
    func: ArithmeticFunction[int, int],  #64 (line in Coconut source)
    candidates: _coconut.typing.Sequence[_Powers],  #65 (line in Coconut source)
    n: int  #66 (line in Coconut source)
    ) -> T.Any:  #67 (line in Coconut source)
    one = point(1)  #68 (line in Coconut source)

    @_coconut_tco  #70 (line in Coconut source)
    def value(p: int, k: int) -> int:  #70 (line in Coconut source)
        return _coconut_tail_call_of(func.finish)(func.onFactor(Prime(p), k))  #70 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(value, None, lambda: {"int": lambda: int})  #70 (line in Coconut source)


    def series(powers: _Powers) -> _Series:  #72 (line in Coconut source)
        terms = [(1, one),] + [  #73 (line in Coconut source)
            (value(powers.prime, k), point(powers.prime**k)) for k in powers.powers]  #74 (line in Coconut source)
        return collectby((_coconut.operator.itemgetter((0))), terms, value_func=(_coconut.operator.itemgetter((1))), reduce_func=plus)  #76 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(series, None, lambda: {"_Powers": lambda: _Powers, "_Series": lambda: _Series})  #72 (line in Coconut source)


    def could_give(p: int, powers: _Powers) -> bool:  #78 (line in Coconut source)
        """Whether a power of the prime has a value that p divides."""  #79 (line in Coconut source)
        return any((value(powers.prime, k) % p == 0 for k in powers.powers))  #80 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(could_give, None, lambda: {"int": lambda: int, "_Powers": lambda: _Powers, "bool": lambda: bool})  #78 (line in Coconut source)


    def step(state: (_coconut.typing.Tuple[_Series, _coconut.typing.Sequence[_Powers]]), factor: (_coconut.typing.Tuple[int, int])) -> (_coconut.typing.Tuple[_Series, _coconut.typing.Sequence[_Powers]]):  #82 (line in Coconut source)
        """
        With all of the primes that can give a p, after which a term without all of the p's that
        n has can't lead to an answer.
        """  #86 (line in Coconut source)
        found, left = state  #87 (line in Coconut source)
        p, k = factor  #88 (line in Coconut source)
        product = reduce(  #89 (line in Coconut source)
            _coconut_partial(_times, n), (series(q) for q in left if could_give(p, q)), found)  #90 (line in Coconut source)
        return (  #92 (line in Coconut source)
            {x: a for x, a in product.items() if x % p**k == 0},  #93 (line in Coconut source)
            [q for q in left if not could_give(p, q)])  #94 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(step, None, lambda: {"_coconut": lambda: _coconut, "_Series": lambda: _Series, "_Powers": lambda: _Powers, "int": lambda: int})  #82 (line in Coconut source)


    factors = sorted(factor_int(n), reverse=True)  #97 (line in Coconut source)
    start = ({1: one}, candidates)  #98 (line in Coconut source)
    # the ones that give none of n's primes have to give 1
    found, rest = reduce(step, factors, start)  #100 (line in Coconut source)
    total = reduce(_coconut_partial(_times, n), map(series, rest), found)  #101 (line in Coconut source)
    return _coconut_tail_call_of(total.get)(n, (asTypeOf)(zero, one))  #102 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_invert)  #62 (line in Coconut source)


@_coconut_tco  #105 (line in Coconut source)
def inverseJordan(j: int, point: _coconut.typing.Callable[[int], T.Any], n: int) -> T.Any:  #105 (line in Coconut source)
    """
    inverseJordan :: (Semiring b, Integral a, Euclidean a, UniqueFactorisation a) => Word -> (a -> b) -> a -> b
    -- the sum (in the semiring) of the numbers x with jordan(j, x) == n
    """  #109 (line in Coconut source)
    _coconut_where_factors_0 = factorise(n)  #111 (line in Coconut source)
    _coconut_where_times_in_0 = {p.unPrime: k for p, k in _coconut_where_factors_0}  #112 (line in Coconut source)
    _coconut_where_candidates_0 = [  #113 (line in Coconut source)
        _Powers(p, range(1, _coconut_where_times_in_0.get(p, 0) + 2))  #114 (line in Coconut source)
        for d in runFunctionOnFactors(divisorsListA, _coconut_where_factors_0)  #115 (line in Coconut source)
        for root in [exactRoot(j, d + 1),] if  #116 (line in Coconut source)
        (isinstance)(root, Just)  #117 (line in Coconut source)
        for p in root  #118 (line in Coconut source)
        if is_prime(p)]  #119 (line in Coconut source)


    return _coconut_tail_call_of(_invert)(point, jordanA(j), _coconut_where_candidates_0, n)  #110 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(inverseJordan)  #105 (line in Coconut source)


@_coconut_tco  #123 (line in Coconut source)
def inverseTotient(point: _coconut.typing.Callable[[int], T.Any], n: int) -> T.Any:  #123 (line in Coconut source)
    """
    inverseTotient :: (Semiring b, Integral a, Euclidean a, UniqueFactorisation a) => (a -> b) -> a -> b
    """  #126 (line in Coconut source)
    return _coconut_tail_call_of(inverseJordan)(1, point, n)  #127 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(inverseTotient)  #123 (line in Coconut source)


@_coconut_tco  #130 (line in Coconut source)
def inverseSigmaK(j: int, point: _coconut.typing.Callable[[int], T.Any], n: int) -> T.Any:  #130 (line in Coconut source)
    """
    inverseSigmaK :: (Semiring b, Euclidean a, UniqueFactorisation a, Integral a) => Word -> (a -> b) -> a -> b
    -- the sum (in the semiring) of the numbers x with sigma(j, x) == n
    """  #134 (line in Coconut source)
    return _coconut_tail_call_of(_invert)(point, sigmaA(j), _sigma_candidates(j, n), n)  #135 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(inverseSigmaK)  #130 (line in Coconut source)


def _sigma_candidates(j: int, n: int) -> _coconut.typing.Sequence[_Powers]:  #138 (line in Coconut source)
    """
    Every prime and power whose sum of divisors divides n: for small primes, by trying each power,
    and for the rest, by taking a root of each divisor.
    """  #142 (line in Coconut source)
    divs = runFunctionOnFactors(divisorsListA, factorise(n))  #143 (line in Coconut source)
    limit = max(len(divs), 2)  #144 (line in Coconut source)
    small = (  #145 (line in Coconut source)
        (p, k)  #146 (line in Coconut source)
        for p in primes_between(2, limit)  #147 (line in Coconut source)
        for k in range(1, integerLogBase(p**j, n) + 1 if p**j <= n else 1)  #148 (line in Coconut source)
        if n % ((p**(j * (k + 1)) - 1) // (p**j - 1)) == 0)  #149 (line in Coconut source)
    large = (  #151 (line in Coconut source)
        (p, k)  #152 (line in Coconut source)
        for d in divs  #153 (line in Coconut source)
        if d > limit  #154 (line in Coconut source)
        for k in range(1, integerLogBase(limit, d) // j + 1)  #155 (line in Coconut source)
        for p in [integerRoot(k * j, d - 1),]  #156 (line in Coconut source)
        if p > limit and p**(j * (k + 1)) - 1 == d * (p**j - 1) and is_prime(p))  #157 (line in Coconut source)
    powers = collectby((_coconut.operator.itemgetter((0))), _coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in (_coconut_eager_thunk(lambda: small), _coconut_eager_thunk(lambda: large)))), value_func=(_coconut.operator.itemgetter((1))))  #159 (line in Coconut source)
    return [_Powers(p, sorted(ks)) for p, ks in powers.items()]  #160 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sigma_candidates)  #138 (line in Coconut source)


@_coconut_tco  #163 (line in Coconut source)
def inverseSigma(point: _coconut.typing.Callable[[int], T.Any], n: int) -> T.Any:  #163 (line in Coconut source)
    """
    inverseSigma :: (Semiring b, Euclidean a, UniqueFactorisation a, Integral a) => (a -> b) -> a -> b
    """  #166 (line in Coconut source)
    return _coconut_tail_call_of(inverseSigmaK)(1, point, n)  #167 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(inverseSigma)  #163 (line in Coconut source)


def asSetOfPreimages(inverse: _coconut.typing.Callable[[_coconut.typing.Callable[[int], T.Any], int], T.Any], n: int) -> T.FrozenSet[int]:  #170 (line in Coconut source)
    """
    asSetOfPreimages :: (Ord a, Semiring a) => (forall b. Semiring b => (a -> b) -> a -> b) -> a -> Set a
    -- the numbers themselves
    """  #174 (line in Coconut source)
    return frozenset((x.getMul for x in inverse(lambda x: frozenset([Mul(x),]), n)))  #175 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asSetOfPreimages)  #170 (line in Coconut source)


@deriving(Ord)  #178 (line in Coconut source)
class MaxNatural(_coconut.NamedTuple("MaxNatural", [("unMaxNatural", 'int')])):  #179 (line in Coconut source)
    """
    newtype MaxNatural = MaxNatural { unMaxNatural :: Natural }
    -- a semiring whose plus is max, so that an inverse gives the largest number, or 0
    """  #183 (line in Coconut source)
    __slots__ = ()  #179 (line in Coconut source)
    _coconut_is_data = True  #179 (line in Coconut source)
    __match_args__ = ('unMaxNatural',)  #179 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #179 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #179 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #179 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #179 (line in Coconut source)
    def __eq__(self, other):  #179 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #179 (line in Coconut source)
    def __hash__(self):  #179 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #179 (line in Coconut source)
    if not TYPE_CHECKING:  #179 (line in Coconut source)
        unMaxNatural: int  #179 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #179 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #179 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #179 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #179 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #179 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (unMaxNatural,) = _coconut.data_field_getters(1)  #179 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #179 (line in Coconut source)

    def __plus__(self, other: MaxNatural) -> MaxNatural:  # type: ignore  #184 (line in Coconut source)
        return max(self, other)  # type: ignore  #184 (line in Coconut source)


    @_coconut_tco  #186 (line in Coconut source)
    def __times__(self, other: MaxNatural) -> MaxNatural:  #186 (line in Coconut source)
        return _coconut_tail_call_of(MaxNatural)(  #186 (line in Coconut source)
            self.unMaxNatural * other.unMaxNatural)  #187 (line in Coconut source)


    @staticmethod  #190 (line in Coconut source)
    @_coconut_tco  #191 (line in Coconut source)
    def __zero__() -> MaxNatural:  #191 (line in Coconut source)
        return _coconut_tail_call_of(MaxNatural)(0)  #191 (line in Coconut source)


    @staticmethod  #193 (line in Coconut source)
    @_coconut_tco  #194 (line in Coconut source)
    def __one__() -> MaxNatural:  #194 (line in Coconut source)
        return _coconut_tail_call_of(MaxNatural)(1)  #194 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('unMaxNatural',))  #194 (line in Coconut source)

@deriving(Ord)  #197 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('MinNaturals'))  #198 (line in Coconut source)
class _coconut_union_MinNaturals(_coconut.union_base):  #198 (line in Coconut source)
    """
    data MinNatural = MinNatural { unMinNatural :: !Natural } | Infinity
    -- a semiring whose plus is min, so that an inverse gives the smallest number, or Infinity
    """  #202 (line in Coconut source)
    __slots__ = ()  #198 (line in Coconut source)
    if TYPE_CHECKING:  #198 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[MinNatural], _coconut.typing.Type[Infinity]], ...]]'  #198 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_MinNaturals]]'  #198 (line in Coconut source)
    else:  #198 (line in Coconut source)
        _coconut_union_variants = ('MinNatural', 'Infinity')  #198 (line in Coconut source)

    def __plus__(self: MinNaturals, other: MinNaturals) -> MinNaturals:  # type: ignore  # pyright: ignore[reportGeneralTypeIssues]  #208 (line in Coconut source)
        return min(self, other)  # type: ignore  #208 (line in Coconut source)


    if TYPE_CHECKING:  #210 (line in Coconut source)
        def __times__(self: MinNaturals, other: MinNaturals) -> MinNaturals:  # pyright: ignore[reportGeneralTypeIssues]  #210 (line in Coconut source)

            if _coconut.isinstance(self, MinNatural) and _coconut.isinstance(other, MinNatural):  #212 (line in Coconut source)
                x = self.unMinNatural  #212 (line in Coconut source)
                y = other.unMinNatural  #212 (line in Coconut source)
                return MinNatural(x * y)  #212 (line in Coconut source)
            return Infinity()  #213 (line in Coconut source)

    else:  #210 (line in Coconut source)
        @_coconut_match_params('2 self, other', {"other": 'MinNaturals', "return": 'MinNaturals'}, classdict=_coconut.locals())  #210 (line in Coconut source)
        def __times__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #210 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #210 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #210 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #210 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #210 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #210 (line in Coconut source)
            if not _coconut_match_check_0:  #212 (line in Coconut source)
                if _coconut_match_args_len == 2:  #212 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0]  #212 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[1]  #212 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_temp_0, MinNatural)) and (_coconut.isinstance(_coconut_match_temp_1, MinNatural)):  #212 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut_match_data_fields(_coconut_match_temp_0, MinNatural, 'MinNatural', 1)  #212 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut_match_data_fields(_coconut_match_temp_1, MinNatural, 'MinNatural', 1)  #212 (line in Coconut source)
                        if (_coconut_match_temp_2 is not None) and (_coconut_match_temp_3 is not None):  #212 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_2[0]  #212 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_3[0]  #212 (line in Coconut source)
                            if not _coconut_match_kwargs:  #212 (line in Coconut source)
                                _coconut_match_check_0 = True  #212 (line in Coconut source)
                if _coconut_match_check_0:  #212 (line in Coconut source)
                    x = _coconut_match_set_name_x  #212 (line in Coconut source)
                    y = _coconut_match_set_name_y  #212 (line in Coconut source)

                    return MinNatural(x * y)  #212 (line in Coconut source)

            if not _coconut_match_check_0:  #213 (line in Coconut source)
                if _coconut_match_args_len == 2:  #213 (line in Coconut source)
                    if not _coconut_match_kwargs:  #213 (line in Coconut source)
                        _coconut_match_check_0 = True  #213 (line in Coconut source)
                if _coconut_match_check_0:  #213 (line in Coconut source)

                    return Infinity()  #213 (line in Coconut source)


            if _coconut_match_check_0 is False:  #210 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __times__', _coconut_match_args, _coconut_match_kwargs)  #210 (line in Coconut source)




    @staticmethod  #215 (line in Coconut source)
    def __zero__() -> MinNaturals:  #216 (line in Coconut source)
        return Infinity()  #216 (line in Coconut source)


    @staticmethod  #218 (line in Coconut source)
    def __one__() -> MinNaturals:  #219 (line in Coconut source)
        return MinNatural(1)  #219 (line in Coconut source)


    #: Haskell's versions for Word, which have a limit

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #198 (line in Coconut source)
class MinNatural(_coconut_union_MinNaturals, _coconut.NamedTuple("MinNatural", [("unMinNatural", 'int')]), _coconut.union_variant):  #203 (line in Coconut source)
    __slots__ = ()  #203 (line in Coconut source)
    _coconut_is_data = True  #203 (line in Coconut source)
    __match_args__ = ('unMinNatural',)  #203 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #203 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #203 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #203 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #203 (line in Coconut source)
    def __eq__(self, other):  #203 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #203 (line in Coconut source)
    def __hash__(self):  #203 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #203 (line in Coconut source)
    if not TYPE_CHECKING:  #203 (line in Coconut source)
        unMinNatural: int  #203 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #203 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #203 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #203 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #203 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #203 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (unMinNatural,) = _coconut.data_field_getters(1)  #203 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #203 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('unMinNatural',))  #203 (line in Coconut source)

class Infinity(_coconut_union_MinNaturals, _coconut.collections.namedtuple("Infinity", ()), _coconut.union_variant):  #205 (line in Coconut source)
    __slots__ = ()  #205 (line in Coconut source)
    _coconut_is_data = True  #205 (line in Coconut source)
    __match_args__ = ()  #205 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #205 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #205 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #205 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #205 (line in Coconut source)
    def __eq__(self, other):  #205 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #205 (line in Coconut source)
    def __hash__(self):  #205 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #205 (line in Coconut source)
    if not TYPE_CHECKING:  #205 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #205 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #205 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #205 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #205 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #205 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #205 (line in Coconut source)


if TYPE_CHECKING:  #198 (line in Coconut source)
    MinNaturals = MinNatural | Infinity  #198 (line in Coconut source)
else:  #198 (line in Coconut source)
    _coconut_union_MinNaturals.__union_variants__ = (MinNatural, Infinity)  #198 (line in Coconut source)
    _coconut_union_MinNaturals.__union__ = _coconut_union_MinNaturals  #198 (line in Coconut source)
    MinNaturals = _coconut_union_MinNaturals  #198 (line in Coconut source)

MinWord = MinNatural  #223 (line in Coconut source)
MaxWord = MaxNatural  #224 (line in Coconut source)


__all__ = [  #227 (line in Coconut source)
    "MinWord",  #228 (line in Coconut source)
    "MaxWord",  #229 (line in Coconut source)
    "inverseJordan",  #230 (line in Coconut source)
    "inverseTotient",  #231 (line in Coconut source)
    "inverseSigmaK",  #232 (line in Coconut source)
    "inverseSigma",  #233 (line in Coconut source)
    "asSetOfPreimages",  #234 (line in Coconut source)
    "MaxNatural",  #235 (line in Coconut source)
    "MinNaturals",  #236 (line in Coconut source)
    "MinNatural",  #237 (line in Coconut source)
    "Infinity"]  #238 (line in Coconut source)
