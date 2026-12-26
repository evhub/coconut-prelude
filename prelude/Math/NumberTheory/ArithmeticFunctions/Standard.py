#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x48896ad0

# Compiled with Coconut version 3.4.0-post_dev75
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



if TYPE_CHECKING:  #7 (line in Coconut source)
    import typing as T  #7 (line in Coconut source)
else:  #7 (line in Coconut source)
    try:  #7 (line in Coconut source)
        T = _coconut.typing  #7 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #7 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #7 (line in Coconut source)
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


class _Divisors(_coconut.NamedTuple("_Divisors", [("others", '_coconut.typing.Iterable[T.Any]')])):  #45 (line in Coconut source)
    """A number's divisors other than 1, in the order that Haskell finds them."""  #46 (line in Coconut source)

    __slots__ = ()  #45 (line in Coconut source)
    _coconut_is_data = True  #45 (line in Coconut source)
    __match_args__ = ('others',)  #45 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #45 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #45 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #45 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #45 (line in Coconut source)
    def __eq__(self, other):  #45 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #45 (line in Coconut source)
    def __hash__(self):  #45 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #45 (line in Coconut source)
    if not TYPE_CHECKING:  #45 (line in Coconut source)
        others: _coconut.typing.Iterable[T.Any]  #45 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #45 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #45 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #45 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #45 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #45 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (others,) = _coconut.data_field_getters(1)  #45 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #45 (line in Coconut source)

    def __mappend__(self, other: _Divisors) -> _Divisors:  #48 (line in Coconut source)
        return _Divisors([  #48 (line in Coconut source)
                *self.others,  #50 (line in Coconut source)
                *other.others,  #51 (line in Coconut source)
                *(x * y for x in self.others for y in other.others)])  #52 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('others',))  #48 (line in Coconut source)

def _powers(p: T.Any, k: int) -> _coconut.typing.Sequence[T.Any]:  #57 (line in Coconut source)
    return [p**i for i in range(1, k + 1)]  #58 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_powers)  #57 (line in Coconut source)


@_coconut_tco  #61 (line in Coconut source)
def _divisors_as(  #61 (line in Coconut source)
    collect: _coconut.typing.Callable[[_coconut.typing.Iterable[T.Any]], T.Any]  #62 (line in Coconut source)
    ) -> ArithmeticFunction[T.Any, T.Any]:  #63 (line in Coconut source)
    return _coconut_tail_call_of(ArithmeticFunction)(  #63 (line in Coconut source)
        lambda p, k: _Divisors(_powers(p.unPrime, k)),  #64 (line in Coconut source)
        lambda found: collect([1, *found.others]),  #65 (line in Coconut source)
        _Divisors([]))  #66 (line in Coconut source)


#: divisorsA :: (Ord n, Num n) => ArithmeticFunction n (Set n)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_divisors_as)  #61 (line in Coconut source)


divisorsA: ArithmeticFunction[T.Any, T.FrozenSet[T.Any]] = _divisors_as(frozenset)  #71 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #71 (line in Coconut source)


_coconut_typevar_N_2 = _coconut.typing.TypeVar("_coconut_typevar_N_2", infer_variance=True)  #74 (line in Coconut source)

@_coconut_tco  #78 (line in Coconut source)
def divisors(n: _coconut_typevar_N_2) -> T.FrozenSet[_coconut_typevar_N_2]:  #74 (line in Coconut source)
    """
    divisors :: (UniqueFactorisation n, Ord n) => n -> Set n
    -- the ones that aren't negative, or other associates
    """  #78 (line in Coconut source)
    return _coconut_tail_call_of(runFunction)(divisorsA, n)  #79 (line in Coconut source)


#: divisorsListA :: Num n => ArithmeticFunction n [n]
if not TYPE_CHECKING: _coconut_lazy_annotate_def(divisors)  #74 (line in Coconut source)


divisorsListA: ArithmeticFunction[T.Any, T.List[T.Any]] = _divisors_as(list)  #83 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #83 (line in Coconut source)


_coconut_typevar_N_3 = _coconut.typing.TypeVar("_coconut_typevar_N_3", infer_variance=True)  #86 (line in Coconut source)

@_coconut_tco  #90 (line in Coconut source)
def divisorsList(n: _coconut_typevar_N_3) -> T.List[_coconut_typevar_N_3]:  #86 (line in Coconut source)
    """
    divisorsList :: UniqueFactorisation n => n -> [n]
    -- in no particular order
    """  #90 (line in Coconut source)
    return _coconut_tail_call_of(runFunction)(divisorsListA, n)  #91 (line in Coconut source)


#: divisorsSmall :: Int -> IntSet
if not TYPE_CHECKING: _coconut_lazy_annotate_def(divisorsList)  #86 (line in Coconut source)


divisorsSmall = divisors  #95 (line in Coconut source)

#: divisorsSmallA :: ArithmeticFunction Int IntSet
divisorsSmallA = divisorsA  #98 (line in Coconut source)


class _DivisorsTo(_coconut.NamedTuple("_DivisorsTo", [("limit", 'T.Any'), ("others", '_coconut.typing.Iterable[T.Any]')])):  #101 (line in Coconut source)
    __slots__ = ()  #101 (line in Coconut source)
    _coconut_is_data = True  #101 (line in Coconut source)
    __match_args__ = ('limit', 'others')  #101 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #101 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #101 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #101 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #101 (line in Coconut source)
    def __eq__(self, other):  #101 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #101 (line in Coconut source)
    def __hash__(self):  #101 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #101 (line in Coconut source)
    if not TYPE_CHECKING:  #101 (line in Coconut source)
        limit: T.Any  #101 (line in Coconut source)
        others: _coconut.typing.Iterable[T.Any]  #101 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #101 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #101 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #101 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #101 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #101 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (limit, others,) = _coconut.data_field_getters(2)  #101 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #101 (line in Coconut source)

    def __mappend__(self, other: _DivisorsTo) -> _DivisorsTo:  #102 (line in Coconut source)
        return _DivisorsTo(  #102 (line in Coconut source)
            self.limit, [  #103 (line in Coconut source)
                *self.others,  #105 (line in Coconut source)
                *other.others,  #106 (line in Coconut source)
                *(x * y for x in self.others for y in other.others if x * y <= self.limit)])  #107 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('limit', 'others'))  #102 (line in Coconut source)

@_coconut_tco  #112 (line in Coconut source)
def divisorsToA(limit: int) -> ArithmeticFunction[int, T.FrozenSet[int]]:  #112 (line in Coconut source)
    """
    divisorsToA :: (UniqueFactorisation n, Integral n) => n -> ArithmeticFunction n (Set n)
    """  #115 (line in Coconut source)
    return _coconut_tail_call_of(ArithmeticFunction)(  #116 (line in Coconut source)
        lambda p, k: _DivisorsTo(limit, [x for x in _powers(p.unPrime, k) if x <= limit]),  #117 (line in Coconut source)
        lambda found: frozenset([1, *found.others] if limit >= 1 else []),  #118 (line in Coconut source)
        _DivisorsTo(limit, []))  #119 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(divisorsToA)  #112 (line in Coconut source)


@_coconut_tco  #123 (line in Coconut source)
def divisorsTo(limit: int, n: int) -> T.FrozenSet[int]:  #123 (line in Coconut source)
    """
    divisorsTo :: (UniqueFactorisation n, Integral n) => n -> n -> Set n
    -- the divisors of n that are no more than the limit
    """  #127 (line in Coconut source)
    return _coconut_tail_call_of(runFunction)(divisorsToA(limit), n)  #128 (line in Coconut source)


#: tauA :: Num a => ArithmeticFunction n a
if not TYPE_CHECKING: _coconut_lazy_annotate_def(divisorsTo)  #123 (line in Coconut source)


tauA: ArithmeticFunction[T.Any, int] = multiplicative(lambda _, k: k + 1)  #132 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #132 (line in Coconut source)


@_coconut_tco  #135 (line in Coconut source)
def tau(n: T.Any) -> int:  #135 (line in Coconut source)
    """
    tau :: (UniqueFactorisation n, Num a) => n -> a
    divisorCount = tau
    -- how many divisors n has
    """  #140 (line in Coconut source)
    return _coconut_tail_call_of(runFunction)(tauA, n)  #141 (line in Coconut source)


#: divisorCount :: (UniqueFactorisation n, Num a) => n -> a
if not TYPE_CHECKING: _coconut_lazy_annotate_def(tau)  #135 (line in Coconut source)


divisorCount = tau  #145 (line in Coconut source)


def _sum_of_powers(q: int, k: int) -> int:  #148 (line in Coconut source)
    """1 + q + ... + q ** k"""  #149 (line in Coconut source)
    return (q**(k + 1) - 1) // (q - 1)  #150 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sum_of_powers)  #148 (line in Coconut source)


@_coconut_tco  #153 (line in Coconut source)
def sigmaA(j: int) -> ArithmeticFunction[int, int]:  #153 (line in Coconut source)
    """
    sigmaA :: (Integral n, Num a, GcdDomain a) => Word -> ArithmeticFunction n a
    """  #156 (line in Coconut source)
    if j:  #157 (line in Coconut source)
        return _coconut_tail_call_of(multiplicative)(lambda p, k: _sum_of_powers(p.unPrime**j, k))  #157 (line in Coconut source)
    return tauA  #157 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sigmaA)  #153 (line in Coconut source)


@_coconut_tco  #160 (line in Coconut source)
def sigma(j: int, n: int) -> int:  #160 (line in Coconut source)
    """
    sigma :: (UniqueFactorisation n, Integral n, Num a, GcdDomain a) => Word -> n -> a
    -- the sum of the j'th powers of n's divisors
    """  #164 (line in Coconut source)
    return _coconut_tail_call_of(runFunction)(sigmaA(j), n)  #165 (line in Coconut source)


# Counting what has no factor in common:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sigma)  #160 (line in Coconut source)


@_coconut_tco  #171 (line in Coconut source)
def jordanA(j: int) -> ArithmeticFunction[T.Any, T.Any]:  #171 (line in Coconut source)
    """
    jordanA :: Num n => Word -> ArithmeticFunction n n
    """  #174 (line in Coconut source)
    return _coconut_tail_call_of(multiplicative)(lambda p, k: _jordan(p.unPrime**j, k) if j else 0)  #175 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(jordanA)  #171 (line in Coconut source)


def _jordan(q: T.Any, k: int) -> T.Any:  #178 (line in Coconut source)
    return (q - 1) * q**(k - 1)  #178 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_jordan)  #178 (line in Coconut source)


_coconut_typevar_N_4 = _coconut.typing.TypeVar("_coconut_typevar_N_4", infer_variance=True)  #181 (line in Coconut source)

@_coconut_tco  #185 (line in Coconut source)
def jordan(j: int, n: _coconut_typevar_N_4) -> _coconut_typevar_N_4:  #181 (line in Coconut source)
    """
    jordan :: UniqueFactorisation n => Word -> n -> n
    -- how many tuples of j numbers up to n have no factor in common with each other and n
    """  #185 (line in Coconut source)
    return _coconut_tail_call_of(runFunction)(jordanA(j), n)  #186 (line in Coconut source)


#: totientA :: Num n => ArithmeticFunction n n
if not TYPE_CHECKING: _coconut_lazy_annotate_def(jordan)  #181 (line in Coconut source)


totientA = jordanA(1)  #190 (line in Coconut source)


_coconut_typevar_N_5 = _coconut.typing.TypeVar("_coconut_typevar_N_5", infer_variance=True)  #193 (line in Coconut source)

@_coconut_tco  #197 (line in Coconut source)
def totient(n: _coconut_typevar_N_5) -> _coconut_typevar_N_5:  #193 (line in Coconut source)
    """
    totient :: UniqueFactorisation n => n -> n
    -- how many numbers up to n have no factor in common with it
    """  #197 (line in Coconut source)
    return _coconut_tail_call_of(runFunction)(totientA, n)  #198 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(totient)  #193 (line in Coconut source)


def _carmichael(p: Prime[int], k: int) -> int:  #201 (line in Coconut source)
    return _jordan(p.unPrime, k) // (2 if p.unPrime == 2 and k > 2 else 1)  #202 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_carmichael)  #201 (line in Coconut source)


class _LCM(_coconut.NamedTuple("_LCM", [("getLCM", 'int')])):  #205 (line in Coconut source)
    __slots__ = ()  #205 (line in Coconut source)
    _coconut_is_data = True  #205 (line in Coconut source)
    __match_args__ = ('getLCM',)  #205 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #205 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #205 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #205 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #205 (line in Coconut source)
    def __eq__(self, other):  #205 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #205 (line in Coconut source)
    def __hash__(self):  #205 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #205 (line in Coconut source)
    if not TYPE_CHECKING:  #205 (line in Coconut source)
        getLCM: int  #205 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #205 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #205 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #205 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #205 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #205 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getLCM,) = _coconut.data_field_getters(1)  #205 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #205 (line in Coconut source)

    def __mappend__(self, other: _LCM) -> _LCM:  #206 (line in Coconut source)
        return _LCM(_lcm(self.getLCM, other.getLCM))  #206 (line in Coconut source)


    #: carmichaelA :: Integral n => ArithmeticFunction n n

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getLCM',))  #206 (line in Coconut source)

carmichaelA: ArithmeticFunction[int, int] = ArithmeticFunction(  #210 (line in Coconut source)
    _coconut_base_compose(_carmichael, (_LCM, 0, False)), (((lambda _coconut_obj: _coconut_obj.getLCM) if TYPE_CHECKING else _coconut.operator.attrgetter("getLCM"))), _LCM(1))  #211 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #210 (line in Coconut source)


@_coconut_tco  #215 (line in Coconut source)
def carmichael(n: int) -> int:  #215 (line in Coconut source)
    """
    carmichael :: (UniqueFactorisation n, Integral n) => n -> n
    -- the least k such that x ** k is 1 by the modulus n, for every x without a factor in common
    """  #219 (line in Coconut source)
    return _coconut_tail_call_of(runFunction)(carmichaelA, n)  #220 (line in Coconut source)


# Ramanujan's tau:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(carmichael)  #215 (line in Coconut source)


def _ramanujan(p: int, k: int) -> int:  #226 (line in Coconut source)
    if k == 0:  #227 (line in Coconut source)
        return 1  #228 (line in Coconut source)
    if k > 1:  #229 (line in Coconut source)
        tp = _ramanujan(p, 1)  #230 (line in Coconut source)
        return sum(  #231 (line in Coconut source)
            ((-(p**11))**j * _comb(k - j, j) * tp**(k - 2 * j)  #232 (line in Coconut source)
            for j in range(k // 2 + 1)))  #233 (line in Coconut source)
    if p == 2:  #235 (line in Coconut source)
        return -24  #236 (line in Coconut source)
    halves = sum((sigma(5, j) * sigma(5, p - j) for j in range(1, p // 2 + 1)))  #237 (line in Coconut source)
    return (65 * (p**11 + 1) + 691 * (p**5 + 1) - 691 * 252 * 2 * halves) // 756  #238 (line in Coconut source)


#: ramanujanA :: ArithmeticFunction Integer Integer
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_ramanujan)  #226 (line in Coconut source)


ramanujanA: ArithmeticFunction[int, int] = multiplicative(  #242 (line in Coconut source)
    lambda p, k: _ramanujan(p.unPrime, k))  #243 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #242 (line in Coconut source)


@_coconut_tco  #247 (line in Coconut source)
def ramanujan(n: int) -> int:  #247 (line in Coconut source)
    """
    ramanujan :: Integer -> Integer
    -- the n'th coefficient of the modular discriminant: 1, -24, 252, -1472, 4830, ...
    """  #251 (line in Coconut source)
    return _coconut_tail_call_of(runFunction)(ramanujanA, n)  #252 (line in Coconut source)


# About how many prime factors there are:


#: moebiusA :: ArithmeticFunction n Moebius
if not TYPE_CHECKING: _coconut_lazy_annotate_def(ramanujan)  #247 (line in Coconut source)


moebiusA: ArithmeticFunction[T.Any, Moebius] = ArithmeticFunction(  #259 (line in Coconut source)
    lambda _, k: MoebiusN() if k == 1 else MoebiusP() if k == 0 else MoebiusZ(),  #260 (line in Coconut source)
    ident,  #261 (line in Coconut source)
    MoebiusP())  #262 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #259 (line in Coconut source)


@_coconut_tco  #266 (line in Coconut source)
def moebius(n: T.Any) -> Moebius:  #266 (line in Coconut source)
    """
    moebius :: UniqueFactorisation n => n -> Moebius
    -- MoebiusZ if a square divides n, or else MoebiusP if it has an even number of prime factors
    """  #270 (line in Coconut source)
    return _coconut_tail_call_of(runFunction)(moebiusA, n)  #271 (line in Coconut source)


#: liouvilleA :: Num a => ArithmeticFunction n a
if not TYPE_CHECKING: _coconut_lazy_annotate_def(moebius)  #266 (line in Coconut source)


liouvilleA: ArithmeticFunction[T.Any, int] = multiplicative(lambda _, k: (-1)**k)  #275 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #275 (line in Coconut source)


@_coconut_tco  #278 (line in Coconut source)
def liouville(n: T.Any) -> int:  #278 (line in Coconut source)
    """
    liouville :: (UniqueFactorisation n, Num a) => n -> a
    -- 1 if n has an even number of prime factors, counting each as often as it divides n, or -1
    """  #282 (line in Coconut source)
    return _coconut_tail_call_of(runFunction)(liouvilleA, n)  #283 (line in Coconut source)


#: smallOmegaA :: Num a => ArithmeticFunction n a
if not TYPE_CHECKING: _coconut_lazy_annotate_def(liouville)  #278 (line in Coconut source)


smallOmegaA: ArithmeticFunction[T.Any, int] = additive(const(1))  #287 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #287 (line in Coconut source)


@_coconut_tco  #290 (line in Coconut source)
def smallOmega(n: T.Any) -> int:  #290 (line in Coconut source)
    """
    smallOmega :: (UniqueFactorisation n, Num a) => n -> a
    -- the number of distinct prime factors
    """  #294 (line in Coconut source)
    return _coconut_tail_call_of(runFunction)(smallOmegaA, n)  #295 (line in Coconut source)


#: bigOmegaA :: ArithmeticFunction n Word
if not TYPE_CHECKING: _coconut_lazy_annotate_def(smallOmega)  #290 (line in Coconut source)


bigOmegaA: ArithmeticFunction[T.Any, int] = additive(lambda _, k: k)  #299 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #299 (line in Coconut source)


@_coconut_tco  #302 (line in Coconut source)
def bigOmega(n: T.Any) -> int:  #302 (line in Coconut source)
    """
    bigOmega :: UniqueFactorisation n => n -> Word
    -- the number of prime factors, counting each as often as it divides n
    """  #306 (line in Coconut source)
    return _coconut_tail_call_of(runFunction)(bigOmegaA, n)  #307 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bigOmega)  #302 (line in Coconut source)


class _Primes(_coconut.NamedTuple("_Primes", [("found", '_coconut.typing.Iterable[T.Any]')])):  #310 (line in Coconut source)
    __slots__ = ()  #310 (line in Coconut source)
    _coconut_is_data = True  #310 (line in Coconut source)
    __match_args__ = ('found',)  #310 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #310 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #310 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #310 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #310 (line in Coconut source)
    def __eq__(self, other):  #310 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #310 (line in Coconut source)
    def __hash__(self):  #310 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #310 (line in Coconut source)
    if not TYPE_CHECKING:  #310 (line in Coconut source)
        found: _coconut.typing.Iterable[T.Any]  #310 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #310 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #310 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #310 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #310 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #310 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (found,) = _coconut.data_field_getters(1)  #310 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #310 (line in Coconut source)

    def __mappend__(self, other: _Primes) -> _Primes:  #311 (line in Coconut source)
        return _Primes(  #311 (line in Coconut source)
            [*self.found, *other.found])  #312 (line in Coconut source)


    #: expMangoldtA :: Num n => ArithmeticFunction n n

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('found',))  #311 (line in Coconut source)

expMangoldtA: ArithmeticFunction[T.Any, T.Any] = ArithmeticFunction(lambda p, _: _Primes([p.unPrime,]), lambda seen: seen.found[0] if len(seen.found) == 1 else 1, _Primes([]))  # type: ignore  #317 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  # type: ignore  #317 (line in Coconut source)


_coconut_typevar_N_6 = _coconut.typing.TypeVar("_coconut_typevar_N_6", infer_variance=True)  #324 (line in Coconut source)

@_coconut_tco  #328 (line in Coconut source)
def expMangoldt(n: _coconut_typevar_N_6) -> _coconut_typevar_N_6:  #324 (line in Coconut source)
    """
    expMangoldt :: UniqueFactorisation n => n -> n
    -- p if n is a power of the prime p, or 1: exp of the von Mangoldt function
    """  #328 (line in Coconut source)
    return _coconut_tail_call_of(runFunction)(expMangoldtA, n)  #329 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(expMangoldt)  #324 (line in Coconut source)


@_coconut_tco  #332 (line in Coconut source)
def isNFreeA(j: int) -> ArithmeticFunction[T.Any, bool]:  #332 (line in Coconut source)
    """
    isNFreeA :: Word -> ArithmeticFunction n Bool
    """  #335 (line in Coconut source)
    return _coconut_tail_call_of(ArithmeticFunction)(lambda _, k: All(k < j), (((lambda _coconut_obj: _coconut_obj.getAll) if TYPE_CHECKING else _coconut.operator.attrgetter("getAll"))), All(True))  #336 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isNFreeA)  #332 (line in Coconut source)


@_coconut_tco  #339 (line in Coconut source)
def isNFree(j: int, n: T.Any) -> bool:  #339 (line in Coconut source)
    """
    isNFree :: UniqueFactorisation n => Word -> n -> Bool
    -- whether no j'th power divides n
    """  #343 (line in Coconut source)
    return _coconut_tail_call_of(runFunction)(isNFreeA(j), n)  #344 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isNFree)  #339 (line in Coconut source)


__all__ = [  #347 (line in Coconut source)
    "Moebius",  #348 (line in Coconut source)
    "MoebiusN",  #349 (line in Coconut source)
    "MoebiusZ",  #350 (line in Coconut source)
    "MoebiusP",  #351 (line in Coconut source)
    "runMoebius",  #352 (line in Coconut source)
    "nFrees",  #353 (line in Coconut source)
    "nFreesBlock",  #354 (line in Coconut source)
    "divisorsA",  #355 (line in Coconut source)
    "divisorsListA",  #356 (line in Coconut source)
    "divisorsSmall",  #357 (line in Coconut source)
    "divisorsSmallA",  #358 (line in Coconut source)
    "tauA",  #359 (line in Coconut source)
    "divisorCount",  #360 (line in Coconut source)
    "totientA",  #361 (line in Coconut source)
    "carmichaelA",  #362 (line in Coconut source)
    "ramanujanA",  #363 (line in Coconut source)
    "moebiusA",  #364 (line in Coconut source)
    "liouvilleA",  #365 (line in Coconut source)
    "smallOmegaA",  #366 (line in Coconut source)
    "bigOmegaA",  #367 (line in Coconut source)
    "expMangoldtA",  #368 (line in Coconut source)
    "multiplicative",  #369 (line in Coconut source)
    "additive",  #370 (line in Coconut source)
    "divisors",  #371 (line in Coconut source)
    "divisorsList",  #372 (line in Coconut source)
    "divisorsToA",  #373 (line in Coconut source)
    "divisorsTo",  #374 (line in Coconut source)
    "tau",  #375 (line in Coconut source)
    "sigmaA",  #376 (line in Coconut source)
    "sigma",  #377 (line in Coconut source)
    "jordanA",  #378 (line in Coconut source)
    "jordan",  #379 (line in Coconut source)
    "totient",  #380 (line in Coconut source)
    "carmichael",  #381 (line in Coconut source)
    "ramanujan",  #382 (line in Coconut source)
    "moebius",  #383 (line in Coconut source)
    "liouville",  #384 (line in Coconut source)
    "smallOmega",  #385 (line in Coconut source)
    "bigOmega",  #386 (line in Coconut source)
    "expMangoldt",  #387 (line in Coconut source)
    "isNFreeA",  #388 (line in Coconut source)
    "isNFree"]  #389 (line in Coconut source)
