#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x97a26ea

# Compiled with Coconut version 3.4.0-post_dev44
# This file was compiled from ../../../../prelude-source/Math/NumberTheory/ArithmeticFunctions/Standard.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Math.NumberTheory.ArithmeticFunctions.Standard (from arithmoi): the well known ones.

Each function has one with an A after its name, an ArithmeticFunction, for combining with others.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev44', '39', True)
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



if TYPE_CHECKING:  #7 (line in Coconut source)
    import typing as T  #7 (line in Coconut source)
else:  #7 (line in Coconut source)
    try:  #7 (line in Coconut source)
        T = _coconut.typing  #7 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #7 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #7 (line in Coconut source)
from math import comb as _comb  #8 (line in Coconut source)
from math import lcm as _lcm  #8 (line in Coconut source)

from prelude.Data.Monoid import All  #10 (line in Coconut source)
from prelude.Data.Monoid import Product  #10 (line in Coconut source)
from prelude.Data.Monoid import Sum  #10 (line in Coconut source)
from prelude.Math.NumberTheory.ArithmeticFunctions.Class import ArithmeticFunction  #11 (line in Coconut source)
from prelude.Math.NumberTheory.ArithmeticFunctions.Class import runFunction  #11 (line in Coconut source)
from prelude.Math.NumberTheory.ArithmeticFunctions.Moebius import Moebius  # NOQA (re-exported)  #15 (line in Coconut source)
from prelude.Math.NumberTheory.ArithmeticFunctions.Moebius import MoebiusN  # NOQA (re-exported)  #15 (line in Coconut source)
from prelude.Math.NumberTheory.ArithmeticFunctions.Moebius import MoebiusP  # NOQA (re-exported)  #15 (line in Coconut source)
from prelude.Math.NumberTheory.ArithmeticFunctions.Moebius import MoebiusZ  # NOQA (re-exported)  #15 (line in Coconut source)
from prelude.Math.NumberTheory.ArithmeticFunctions.Moebius import runMoebius  # NOQA (re-exported)  #15 (line in Coconut source)
from prelude.Math.NumberTheory.ArithmeticFunctions.NFreedom import nFrees  # NOQA (re-exported)  #22 (line in Coconut source)
from prelude.Math.NumberTheory.ArithmeticFunctions.NFreedom import nFreesBlock  # NOQA (re-exported)  #22 (line in Coconut source)
from prelude.Math.NumberTheory.Primes.Types import Prime  #23 (line in Coconut source)


_coconut_typevar_N_0 = _coconut.typing.TypeVar("_coconut_typevar_N_0", infer_variance=True)  #26 (line in Coconut source)
_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #26 (line in Coconut source)

@_coconut_tco  #30 (line in Coconut source)
def multiplicative(func: _coconut.typing.Callable[[Prime[_coconut_typevar_N_0], int], _coconut_typevar_A_0]) -> ArithmeticFunction[_coconut_typevar_N_0, _coconut_typevar_A_0]:  #26 (line in Coconut source)
    """
    multiplicative :: Num a => (Prime n -> Word -> a) -> ArithmeticFunction n a
    -- the product of its values for each prime power
    """  #30 (line in Coconut source)
    return _coconut_tail_call_of(ArithmeticFunction)(_coconut_base_compose(func, (Product, 0, False)), (((lambda _coconut_obj: _coconut_obj.getProduct) if TYPE_CHECKING else _coconut.operator.attrgetter("getProduct"))), Product(1))  #31 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(multiplicative)  #26 (line in Coconut source)


_coconut_typevar_N_1 = _coconut.typing.TypeVar("_coconut_typevar_N_1", infer_variance=True)  #34 (line in Coconut source)
_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #34 (line in Coconut source)

@_coconut_tco  #38 (line in Coconut source)
def additive(func: _coconut.typing.Callable[[Prime[_coconut_typevar_N_1], int], _coconut_typevar_A_1]) -> ArithmeticFunction[_coconut_typevar_N_1, _coconut_typevar_A_1]:  #34 (line in Coconut source)
    """
    additive :: Num a => (Prime n -> Word -> a) -> ArithmeticFunction n a
    -- the sum of its values for each prime power
    """  #38 (line in Coconut source)
    return _coconut_tail_call_of(ArithmeticFunction)(_coconut_base_compose(func, (Sum, 0, False)), (((lambda _coconut_obj: _coconut_obj.getSum) if TYPE_CHECKING else _coconut.operator.attrgetter("getSum"))), Sum(0))  #39 (line in Coconut source)


# Divisors:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(additive)  #34 (line in Coconut source)


class _Divisors(_coconut.typing.NamedTuple("_Divisors", [("others", '_coconut.typing.Iterable[T.Any]')])):  #45 (line in Coconut source)
    """A number's divisors other than 1, in the order that Haskell finds them."""  #46 (line in Coconut source)
    __slots__ = ()  #45 (line in Coconut source)
    _coconut_is_data = True  #45 (line in Coconut source)
    __match_args__ = ('others',)  #45 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #45 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #45 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #45 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #45 (line in Coconut source)
    def __eq__(self, other):  #45 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #45 (line in Coconut source)
    def __hash__(self):  #45 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #45 (line in Coconut source)
    if not TYPE_CHECKING:  #45 (line in Coconut source)
        others: _coconut.typing.Iterable[T.Any]  #45 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #45 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #45 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #45 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #45 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #45 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (others,) = _coconut.data_field_getters(1)  #45 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #45 (line in Coconut source)

    def __mappend__(self, other: _Divisors) -> _Divisors:  #47 (line in Coconut source)
        return _Divisors([  #47 (line in Coconut source)
                *self.others,  #49 (line in Coconut source)
                *other.others,  #50 (line in Coconut source)
                *(x * y for x in self.others for y in other.others)])  #51 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('others',))  #47 (line in Coconut source)

def _powers(p: T.Any, k: int) -> _coconut.typing.Sequence[T.Any]:  #56 (line in Coconut source)
    return [p**i for i in range(1, k + 1)]  #57 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_powers)  #56 (line in Coconut source)


@_coconut_tco  #60 (line in Coconut source)
def _divisors_as(  #60 (line in Coconut source)
    collect: _coconut.typing.Callable[[_coconut.typing.Iterable[T.Any]], T.Any]  #61 (line in Coconut source)
    ) -> ArithmeticFunction[T.Any, T.Any]:  #62 (line in Coconut source)
    return _coconut_tail_call_of(ArithmeticFunction)(  #62 (line in Coconut source)
        lambda p, k: _Divisors(_powers(p.unPrime, k)),  #63 (line in Coconut source)
        lambda found: collect([1, *found.others]),  #64 (line in Coconut source)
        _Divisors([]))  #65 (line in Coconut source)


#: divisorsA :: (Ord n, Num n) => ArithmeticFunction n (Set n)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_divisors_as)  #60 (line in Coconut source)


divisorsA: ArithmeticFunction[T.Any, T.FrozenSet[T.Any]] = _divisors_as(frozenset)  #70 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #70 (line in Coconut source)


_coconut_typevar_N_2 = _coconut.typing.TypeVar("_coconut_typevar_N_2", infer_variance=True)  #73 (line in Coconut source)

@_coconut_tco  #77 (line in Coconut source)
def divisors(n: _coconut_typevar_N_2) -> T.FrozenSet[_coconut_typevar_N_2]:  #73 (line in Coconut source)
    """
    divisors :: (UniqueFactorisation n, Ord n) => n -> Set n
    -- the ones that aren't negative, or other associates
    """  #77 (line in Coconut source)
    return _coconut_tail_call_of(runFunction)(divisorsA, n)  #78 (line in Coconut source)


#: divisorsListA :: Num n => ArithmeticFunction n [n]
if not TYPE_CHECKING: _coconut_lazy_annotate_def(divisors)  #73 (line in Coconut source)


divisorsListA: ArithmeticFunction[T.Any, T.List[T.Any]] = _divisors_as(list)  #82 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #82 (line in Coconut source)


_coconut_typevar_N_3 = _coconut.typing.TypeVar("_coconut_typevar_N_3", infer_variance=True)  #85 (line in Coconut source)

@_coconut_tco  #89 (line in Coconut source)
def divisorsList(n: _coconut_typevar_N_3) -> T.List[_coconut_typevar_N_3]:  #85 (line in Coconut source)
    """
    divisorsList :: UniqueFactorisation n => n -> [n]
    -- in no particular order
    """  #89 (line in Coconut source)
    return _coconut_tail_call_of(runFunction)(divisorsListA, n)  #90 (line in Coconut source)


#: divisorsSmall :: Int -> IntSet
if not TYPE_CHECKING: _coconut_lazy_annotate_def(divisorsList)  #85 (line in Coconut source)


divisorsSmall = divisors  #94 (line in Coconut source)

#: divisorsSmallA :: ArithmeticFunction Int IntSet
divisorsSmallA = divisorsA  #97 (line in Coconut source)


class _DivisorsTo(_coconut.typing.NamedTuple("_DivisorsTo", [("limit", 'T.Any'), ("others", '_coconut.typing.Iterable[T.Any]')])):  #100 (line in Coconut source)
    __slots__ = ()  #100 (line in Coconut source)
    _coconut_is_data = True  #100 (line in Coconut source)
    __match_args__ = ('limit', 'others')  #100 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #100 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #100 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #100 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #100 (line in Coconut source)
    def __eq__(self, other):  #100 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #100 (line in Coconut source)
    def __hash__(self):  #100 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #100 (line in Coconut source)
    if not TYPE_CHECKING:  #100 (line in Coconut source)
        limit: T.Any  #100 (line in Coconut source)
        others: _coconut.typing.Iterable[T.Any]  #100 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #100 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #100 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #100 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #100 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #100 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (limit, others,) = _coconut.data_field_getters(2)  #100 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #100 (line in Coconut source)

    def __mappend__(self, other: _DivisorsTo) -> _DivisorsTo:  #101 (line in Coconut source)
        return _DivisorsTo(  #101 (line in Coconut source)
            self.limit, [  #102 (line in Coconut source)
                *self.others,  #104 (line in Coconut source)
                *other.others,  #105 (line in Coconut source)
                *(x * y for x in self.others for y in other.others if x * y <= self.limit)])  #106 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('limit', 'others'))  #101 (line in Coconut source)

@_coconut_tco  #111 (line in Coconut source)
def divisorsToA(limit: int) -> ArithmeticFunction[int, T.FrozenSet[int]]:  #111 (line in Coconut source)
    """
    divisorsToA :: (UniqueFactorisation n, Integral n) => n -> ArithmeticFunction n (Set n)
    """  #114 (line in Coconut source)
    return _coconut_tail_call_of(ArithmeticFunction)(  #115 (line in Coconut source)
        lambda p, k: _DivisorsTo(limit, [x for x in _powers(p.unPrime, k) if x <= limit]),  #116 (line in Coconut source)
        lambda found: frozenset([1, *found.others] if limit >= 1 else []),  #117 (line in Coconut source)
        _DivisorsTo(limit, []))  #118 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(divisorsToA)  #111 (line in Coconut source)


@_coconut_tco  #122 (line in Coconut source)
def divisorsTo(limit: int, n: int) -> T.FrozenSet[int]:  #122 (line in Coconut source)
    """
    divisorsTo :: (UniqueFactorisation n, Integral n) => n -> n -> Set n
    -- the divisors of n that are no more than the limit
    """  #126 (line in Coconut source)
    return _coconut_tail_call_of(runFunction)(divisorsToA(limit), n)  #127 (line in Coconut source)


#: tauA :: Num a => ArithmeticFunction n a
if not TYPE_CHECKING: _coconut_lazy_annotate_def(divisorsTo)  #122 (line in Coconut source)


tauA: ArithmeticFunction[T.Any, int] = multiplicative(lambda _, k: k + 1)  #131 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #131 (line in Coconut source)


@_coconut_tco  #134 (line in Coconut source)
def tau(n: T.Any) -> int:  #134 (line in Coconut source)
    """
    tau :: (UniqueFactorisation n, Num a) => n -> a
    divisorCount = tau
    -- how many divisors n has
    """  #139 (line in Coconut source)
    return _coconut_tail_call_of(runFunction)(tauA, n)  #140 (line in Coconut source)


#: divisorCount :: (UniqueFactorisation n, Num a) => n -> a
if not TYPE_CHECKING: _coconut_lazy_annotate_def(tau)  #134 (line in Coconut source)


divisorCount = tau  #144 (line in Coconut source)


def _sum_of_powers(q: int, k: int) -> int:  #147 (line in Coconut source)
    """1 + q + ... + q ** k"""  #148 (line in Coconut source)
    return (q**(k + 1) - 1) // (q - 1)  #149 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sum_of_powers)  #147 (line in Coconut source)


@_coconut_tco  #152 (line in Coconut source)
def sigmaA(j: int) -> ArithmeticFunction[int, int]:  #152 (line in Coconut source)
    """
    sigmaA :: (Integral n, Num a, GcdDomain a) => Word -> ArithmeticFunction n a
    """  #155 (line in Coconut source)
    if j:  #156 (line in Coconut source)
        return _coconut_tail_call_of(multiplicative)(lambda p, k: _sum_of_powers(p.unPrime**j, k))  #156 (line in Coconut source)
    return tauA  #156 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sigmaA)  #152 (line in Coconut source)


@_coconut_tco  #159 (line in Coconut source)
def sigma(j: int, n: int) -> int:  #159 (line in Coconut source)
    """
    sigma :: (UniqueFactorisation n, Integral n, Num a, GcdDomain a) => Word -> n -> a
    -- the sum of the j'th powers of n's divisors
    """  #163 (line in Coconut source)
    return _coconut_tail_call_of(runFunction)(sigmaA(j), n)  #164 (line in Coconut source)


# Counting what has no factor in common:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sigma)  #159 (line in Coconut source)


@_coconut_tco  #170 (line in Coconut source)
def jordanA(j: int) -> ArithmeticFunction[T.Any, T.Any]:  #170 (line in Coconut source)
    """
    jordanA :: Num n => Word -> ArithmeticFunction n n
    """  #173 (line in Coconut source)
    return _coconut_tail_call_of(multiplicative)(lambda p, k: _jordan(p.unPrime**j, k) if j else 0)  #174 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(jordanA)  #170 (line in Coconut source)


def _jordan(q: T.Any, k: int) -> T.Any:  #177 (line in Coconut source)
    return (q - 1) * q**(k - 1)  #177 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_jordan)  #177 (line in Coconut source)


_coconut_typevar_N_4 = _coconut.typing.TypeVar("_coconut_typevar_N_4", infer_variance=True)  #180 (line in Coconut source)

@_coconut_tco  #184 (line in Coconut source)
def jordan(j: int, n: _coconut_typevar_N_4) -> _coconut_typevar_N_4:  #180 (line in Coconut source)
    """
    jordan :: UniqueFactorisation n => Word -> n -> n
    -- how many tuples of j numbers up to n have no factor in common with each other and n
    """  #184 (line in Coconut source)
    return _coconut_tail_call_of(runFunction)(jordanA(j), n)  #185 (line in Coconut source)


#: totientA :: Num n => ArithmeticFunction n n
if not TYPE_CHECKING: _coconut_lazy_annotate_def(jordan)  #180 (line in Coconut source)


totientA = jordanA(1)  #189 (line in Coconut source)


_coconut_typevar_N_5 = _coconut.typing.TypeVar("_coconut_typevar_N_5", infer_variance=True)  #192 (line in Coconut source)

@_coconut_tco  #196 (line in Coconut source)
def totient(n: _coconut_typevar_N_5) -> _coconut_typevar_N_5:  #192 (line in Coconut source)
    """
    totient :: UniqueFactorisation n => n -> n
    -- how many numbers up to n have no factor in common with it
    """  #196 (line in Coconut source)
    return _coconut_tail_call_of(runFunction)(totientA, n)  #197 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(totient)  #192 (line in Coconut source)


def _carmichael(p: Prime[int], k: int) -> int:  #200 (line in Coconut source)
    return _jordan(p.unPrime, k) // (2 if p.unPrime == 2 and k > 2 else 1)  #201 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_carmichael)  #200 (line in Coconut source)


class _LCM(_coconut.typing.NamedTuple("_LCM", [("getLCM", 'int')])):  #204 (line in Coconut source)
    __slots__ = ()  #204 (line in Coconut source)
    _coconut_is_data = True  #204 (line in Coconut source)
    __match_args__ = ('getLCM',)  #204 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #204 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #204 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #204 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #204 (line in Coconut source)
    def __eq__(self, other):  #204 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #204 (line in Coconut source)
    def __hash__(self):  #204 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #204 (line in Coconut source)
    if not TYPE_CHECKING:  #204 (line in Coconut source)
        getLCM: int  #204 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #204 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #204 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #204 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #204 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #204 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getLCM,) = _coconut.data_field_getters(1)  #204 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #204 (line in Coconut source)

    def __mappend__(self, other: _LCM) -> _LCM:  #205 (line in Coconut source)
        return _LCM(_lcm(self.getLCM, other.getLCM))  #205 (line in Coconut source)


#: carmichaelA :: Integral n => ArithmeticFunction n n

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getLCM',))  #205 (line in Coconut source)

carmichaelA: ArithmeticFunction[int, int] = ArithmeticFunction(  #209 (line in Coconut source)
    _coconut_base_compose(_carmichael, (_LCM, 0, False)), (((lambda _coconut_obj: _coconut_obj.getLCM) if TYPE_CHECKING else _coconut.operator.attrgetter("getLCM"))), _LCM(1))  #210 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #209 (line in Coconut source)


@_coconut_tco  #214 (line in Coconut source)
def carmichael(n: int) -> int:  #214 (line in Coconut source)
    """
    carmichael :: (UniqueFactorisation n, Integral n) => n -> n
    -- the least k such that x ** k is 1 by the modulus n, for every x without a factor in common
    """  #218 (line in Coconut source)
    return _coconut_tail_call_of(runFunction)(carmichaelA, n)  #219 (line in Coconut source)


# Ramanujan's tau:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(carmichael)  #214 (line in Coconut source)


def _ramanujan(p: int, k: int) -> int:  #225 (line in Coconut source)
    if k == 0:  #226 (line in Coconut source)
        return 1  #227 (line in Coconut source)
    if k > 1:  #228 (line in Coconut source)
        tp = _ramanujan(p, 1)  #229 (line in Coconut source)
        return sum(  #230 (line in Coconut source)
            ((-(p**11))**j * _comb(k - j, j) * tp**(k - 2 * j)  #231 (line in Coconut source)
            for j in range(k // 2 + 1)))  #232 (line in Coconut source)
    if p == 2:  #234 (line in Coconut source)
        return -24  #235 (line in Coconut source)
    halves = sum((sigma(5, j) * sigma(5, p - j) for j in range(1, p // 2 + 1)))  #236 (line in Coconut source)
    return (65 * (p**11 + 1) + 691 * (p**5 + 1) - 691 * 252 * 2 * halves) // 756  #237 (line in Coconut source)


#: ramanujanA :: ArithmeticFunction Integer Integer
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_ramanujan)  #225 (line in Coconut source)


ramanujanA: ArithmeticFunction[int, int] = multiplicative(  #241 (line in Coconut source)
    lambda p, k: _ramanujan(p.unPrime, k))  #242 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #241 (line in Coconut source)


@_coconut_tco  #246 (line in Coconut source)
def ramanujan(n: int) -> int:  #246 (line in Coconut source)
    """
    ramanujan :: Integer -> Integer
    -- the n'th coefficient of the modular discriminant: 1, -24, 252, -1472, 4830, ...
    """  #250 (line in Coconut source)
    return _coconut_tail_call_of(runFunction)(ramanujanA, n)  #251 (line in Coconut source)


# About how many prime factors there are:


#: moebiusA :: ArithmeticFunction n Moebius
if not TYPE_CHECKING: _coconut_lazy_annotate_def(ramanujan)  #246 (line in Coconut source)


moebiusA: ArithmeticFunction[T.Any, Moebius] = ArithmeticFunction(  #258 (line in Coconut source)
    lambda _, k: MoebiusN() if k == 1 else MoebiusP() if k == 0 else MoebiusZ(),  #259 (line in Coconut source)
    ident,  #260 (line in Coconut source)
    MoebiusP())  #261 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #258 (line in Coconut source)


@_coconut_tco  #265 (line in Coconut source)
def moebius(n: T.Any) -> Moebius:  #265 (line in Coconut source)
    """
    moebius :: UniqueFactorisation n => n -> Moebius
    -- MoebiusZ if a square divides n, or else MoebiusP if it has an even number of prime factors
    """  #269 (line in Coconut source)
    return _coconut_tail_call_of(runFunction)(moebiusA, n)  #270 (line in Coconut source)


#: liouvilleA :: Num a => ArithmeticFunction n a
if not TYPE_CHECKING: _coconut_lazy_annotate_def(moebius)  #265 (line in Coconut source)


liouvilleA: ArithmeticFunction[T.Any, int] = multiplicative(lambda _, k: (-1)**k)  #274 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #274 (line in Coconut source)


@_coconut_tco  #277 (line in Coconut source)
def liouville(n: T.Any) -> int:  #277 (line in Coconut source)
    """
    liouville :: (UniqueFactorisation n, Num a) => n -> a
    -- 1 if n has an even number of prime factors, counting each as often as it divides n, or -1
    """  #281 (line in Coconut source)
    return _coconut_tail_call_of(runFunction)(liouvilleA, n)  #282 (line in Coconut source)


#: smallOmegaA :: Num a => ArithmeticFunction n a
if not TYPE_CHECKING: _coconut_lazy_annotate_def(liouville)  #277 (line in Coconut source)


smallOmegaA: ArithmeticFunction[T.Any, int] = additive(const(1))  #286 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #286 (line in Coconut source)


@_coconut_tco  #289 (line in Coconut source)
def smallOmega(n: T.Any) -> int:  #289 (line in Coconut source)
    """
    smallOmega :: (UniqueFactorisation n, Num a) => n -> a
    -- the number of distinct prime factors
    """  #293 (line in Coconut source)
    return _coconut_tail_call_of(runFunction)(smallOmegaA, n)  #294 (line in Coconut source)


#: bigOmegaA :: ArithmeticFunction n Word
if not TYPE_CHECKING: _coconut_lazy_annotate_def(smallOmega)  #289 (line in Coconut source)


bigOmegaA: ArithmeticFunction[T.Any, int] = additive(lambda _, k: k)  #298 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #298 (line in Coconut source)


@_coconut_tco  #301 (line in Coconut source)
def bigOmega(n: T.Any) -> int:  #301 (line in Coconut source)
    """
    bigOmega :: UniqueFactorisation n => n -> Word
    -- the number of prime factors, counting each as often as it divides n
    """  #305 (line in Coconut source)
    return _coconut_tail_call_of(runFunction)(bigOmegaA, n)  #306 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bigOmega)  #301 (line in Coconut source)


class _Primes(_coconut.typing.NamedTuple("_Primes", [("found", '_coconut.typing.Iterable[T.Any]')])):  #309 (line in Coconut source)
    __slots__ = ()  #309 (line in Coconut source)
    _coconut_is_data = True  #309 (line in Coconut source)
    __match_args__ = ('found',)  #309 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #309 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #309 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #309 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #309 (line in Coconut source)
    def __eq__(self, other):  #309 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #309 (line in Coconut source)
    def __hash__(self):  #309 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #309 (line in Coconut source)
    if not TYPE_CHECKING:  #309 (line in Coconut source)
        found: _coconut.typing.Iterable[T.Any]  #309 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #309 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #309 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #309 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #309 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #309 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (found,) = _coconut.data_field_getters(1)  #309 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #309 (line in Coconut source)

    def __mappend__(self, other: _Primes) -> _Primes:  #310 (line in Coconut source)
        return _Primes(  #310 (line in Coconut source)
            [*self.found, *other.found])  #311 (line in Coconut source)


#: expMangoldtA :: Num n => ArithmeticFunction n n

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('found',))  #310 (line in Coconut source)

expMangoldtA: ArithmeticFunction[T.Any, T.Any] = ArithmeticFunction(lambda p, _: _Primes([p.unPrime,]), lambda seen: seen.found[0] if len(seen.found) == 1 else 1, _Primes([]))  # type: ignore  #316 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  # type: ignore  #316 (line in Coconut source)


_coconut_typevar_N_6 = _coconut.typing.TypeVar("_coconut_typevar_N_6", infer_variance=True)  #323 (line in Coconut source)

@_coconut_tco  #327 (line in Coconut source)
def expMangoldt(n: _coconut_typevar_N_6) -> _coconut_typevar_N_6:  #323 (line in Coconut source)
    """
    expMangoldt :: UniqueFactorisation n => n -> n
    -- p if n is a power of the prime p, or 1: exp of the von Mangoldt function
    """  #327 (line in Coconut source)
    return _coconut_tail_call_of(runFunction)(expMangoldtA, n)  #328 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(expMangoldt)  #323 (line in Coconut source)


@_coconut_tco  #331 (line in Coconut source)
def isNFreeA(j: int) -> ArithmeticFunction[T.Any, bool]:  #331 (line in Coconut source)
    """
    isNFreeA :: Word -> ArithmeticFunction n Bool
    """  #334 (line in Coconut source)
    return _coconut_tail_call_of(ArithmeticFunction)(lambda _, k: All(k < j), (((lambda _coconut_obj: _coconut_obj.getAll) if TYPE_CHECKING else _coconut.operator.attrgetter("getAll"))), All(True))  #335 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isNFreeA)  #331 (line in Coconut source)


@_coconut_tco  #338 (line in Coconut source)
def isNFree(j: int, n: T.Any) -> bool:  #338 (line in Coconut source)
    """
    isNFree :: UniqueFactorisation n => Word -> n -> Bool
    -- whether no j'th power divides n
    """  #342 (line in Coconut source)
    return _coconut_tail_call_of(runFunction)(isNFreeA(j), n)  #343 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isNFree)  #338 (line in Coconut source)


__all__ = [  #346 (line in Coconut source)
    "Moebius",  #347 (line in Coconut source)
    "MoebiusN",  #348 (line in Coconut source)
    "MoebiusZ",  #349 (line in Coconut source)
    "MoebiusP",  #350 (line in Coconut source)
    "runMoebius",  #351 (line in Coconut source)
    "nFrees",  #352 (line in Coconut source)
    "nFreesBlock",  #353 (line in Coconut source)
    "divisorsA",  #354 (line in Coconut source)
    "divisorsListA",  #355 (line in Coconut source)
    "divisorsSmall",  #356 (line in Coconut source)
    "divisorsSmallA",  #357 (line in Coconut source)
    "tauA",  #358 (line in Coconut source)
    "divisorCount",  #359 (line in Coconut source)
    "totientA",  #360 (line in Coconut source)
    "carmichaelA",  #361 (line in Coconut source)
    "ramanujanA",  #362 (line in Coconut source)
    "moebiusA",  #363 (line in Coconut source)
    "liouvilleA",  #364 (line in Coconut source)
    "smallOmegaA",  #365 (line in Coconut source)
    "bigOmegaA",  #366 (line in Coconut source)
    "expMangoldtA",  #367 (line in Coconut source)
    "multiplicative",  #368 (line in Coconut source)
    "additive",  #369 (line in Coconut source)
    "divisors",  #370 (line in Coconut source)
    "divisorsList",  #371 (line in Coconut source)
    "divisorsToA",  #372 (line in Coconut source)
    "divisorsTo",  #373 (line in Coconut source)
    "tau",  #374 (line in Coconut source)
    "sigmaA",  #375 (line in Coconut source)
    "sigma",  #376 (line in Coconut source)
    "jordanA",  #377 (line in Coconut source)
    "jordan",  #378 (line in Coconut source)
    "totient",  #379 (line in Coconut source)
    "carmichael",  #380 (line in Coconut source)
    "ramanujan",  #381 (line in Coconut source)
    "moebius",  #382 (line in Coconut source)
    "liouville",  #383 (line in Coconut source)
    "smallOmega",  #384 (line in Coconut source)
    "bigOmega",  #385 (line in Coconut source)
    "expMangoldt",  #386 (line in Coconut source)
    "isNFreeA",  #387 (line in Coconut source)
    "isNFree"]  #388 (line in Coconut source)
