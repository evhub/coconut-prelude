#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xa0ceea6c

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../../prelude-source/Math/Combinat/Numbers/Sequences.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Math.Combinat.Numbers.Sequences: numbers that count things, all exactly.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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



import math as _math  #5 (line in Coconut source)
from fractions import Fraction  #6 (line in Coconut source)
from functools import lru_cache  #7 (line in Coconut source)

if TYPE_CHECKING:  #9 (line in Coconut source)
    import typing as T  #9 (line in Coconut source)
else:  #9 (line in Coconut source)
    try:  #9 (line in Coconut source)
        T = _coconut.typing  #9 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #9 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #9 (line in Coconut source)

from prelude.base.types import ErrorCall  #11 (line in Coconut source)
from prelude.Math.Combinat.Sign import negateIfOdd  #12 (line in Coconut source)


def _nonnegative(name: str, n: int) -> int:  #15 (line in Coconut source)
    if n < 0:  #16 (line in Coconut source)
        raise ErrorCall(f"{name}: input should be nonnegative")  #17 (line in Coconut source)
    return n  #18 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_nonnegative)  #15 (line in Coconut source)


@_coconut_tco  #21 (line in Coconut source)
def factorial(n: int) -> int:  #21 (line in Coconut source)
    """
    factorial :: Integral a => a -> Integer
    """  #24 (line in Coconut source)
    return _coconut_tail_call_of(_math.factorial)(_nonnegative("factorial", n))  #25 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(factorial)  #21 (line in Coconut source)


@_coconut_tco  #28 (line in Coconut source)
def doubleFactorial(n: int) -> int:  #28 (line in Coconut source)
    """
    doubleFactorial :: Integral a => a -> Integer
    -- n * (n - 2) * (n - 4) * …
    """  #32 (line in Coconut source)
    return _coconut_tail_call_of(_math.prod)(range(_nonnegative("doubleFactorial", n), 0, -2))  #33 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(doubleFactorial)  #28 (line in Coconut source)


@_coconut_tco  #36 (line in Coconut source)
def binomial(n: int, k: int) -> int:  #36 (line in Coconut source)
    """
    binomial :: Integral a => a -> a -> Integer
    -- how many ways there are to choose k of n things; 0 if there are none
    """  #40 (line in Coconut source)
    if 0 <= k <= n:  #41 (line in Coconut source)
        return _coconut_tail_call_of(_math.comb)(n, k)  #41 (line in Coconut source)
    return 0  #41 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(binomial)  #36 (line in Coconut source)


@_coconut_tco  #44 (line in Coconut source)
def signedBinomial(n: int, k: int) -> int:  #44 (line in Coconut source)
    """
    signedBinomial :: Int -> Int -> Integer
    -- the extension of binomial to negative numbers for which Pascal's rule still holds
    -- (except at (0, 0))
    """  #49 (line in Coconut source)
    if n >= 0:  #52 (line in Coconut source)
        return _coconut_tail_call_of(binomial)(n, k)  #51 (line in Coconut source)
    if k >= 0:  #54 (line in Coconut source)
        return _coconut_tail_call_of(negateIfOdd)(k, binomial(k - n - 1, k))  #53 (line in Coconut source)
    return _coconut_tail_call_of(negateIfOdd)(n + k, binomial(-k - 1, -n - 1))  #55 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(signedBinomial)  #44 (line in Coconut source)


def pascalRow(n: int) -> T.List[int]:  #59 (line in Coconut source)
    """
    pascalRow :: Integral a => a -> [Integer]
    -- binomial(n, k) for each k
    """  #63 (line in Coconut source)
    return list(scan(lambda x, k: x * (n - k) // (k + 1), range(n), 1))  #64 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pascalRow)  #59 (line in Coconut source)


def multinomial(sizes: _coconut.typing.Iterable[int]) -> int:  #67 (line in Coconut source)
    """
    multinomial :: Integral a => [a] -> Integer
    -- how many ways there are to put things into groups of these sizes
    """  #71 (line in Coconut source)
    _coconut_where_found_0 = list(sizes)  #73 (line in Coconut source)


    return factorial(sum(_coconut_where_found_0)) // _math.prod(map(factorial, _coconut_where_found_0))  #72 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(multinomial)  #67 (line in Coconut source)


def catalan(n: int) -> int:  #76 (line in Coconut source)
    """
    catalan :: Integral a => a -> Integer
    """  #79 (line in Coconut source)
    return 0 if n < 0 else binomial(2 * n, n) // (n + 1)  #80 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(catalan)  #76 (line in Coconut source)


def catalanTriangle(n: int, k: int) -> int:  #83 (line in Coconut source)
    """
    catalanTriangle :: Integral a => a -> a -> Integer
    -- the paths with n steps up and k steps down that never go below where they started
    """  #87 (line in Coconut source)
    return binomial(n + k, n) * (n - k + 1) // (n + 1) if 0 <= k <= n else 0  #88 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(catalanTriangle)  #83 (line in Coconut source)


@lru_cache(maxsize=256)  #91 (line in Coconut source)
@_coconut_lazy_annotated  #92 (line in Coconut source)
def _stirling_row(n: int) -> T.Tuple[int, ...]:  #92 (line in Coconut source)
    """signedStirling1st(n, k) for each k from 0."""  #93 (line in Coconut source)
    return reduce(_next_stirling_row, range(n), (1,))  #94 (line in Coconut source)



def _next_stirling_row(row: T.Tuple[int, ...], n: int) -> T.Tuple[int, ...]:  #97 (line in Coconut source)
    return tuple((before - n * x for before, x in zip((0, *row), (*row, 0))))  #98 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_next_stirling_row)  #97 (line in Coconut source)


def signedStirling1stArray(n: int) -> T.List[int]:  #101 (line in Coconut source)
    """
    signedStirling1stArray :: Integral a => a -> Array Int Integer
    -- signedStirling1st(n, k) for each k from 1 to n
    """  #105 (line in Coconut source)
    return list(_stirling_row(n)[1:])  #106 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(signedStirling1stArray)  #101 (line in Coconut source)


def signedStirling1st(n: int, k: int) -> int:  #109 (line in Coconut source)
    """
    signedStirling1st :: Integral a => a -> a -> Integer
    -- the coefficient of x^k in x * (x - 1) * … * (x - n + 1)
    """  #113 (line in Coconut source)
    return _stirling_row(n)[k] if 0 <= k <= n else 0  #114 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(signedStirling1st)  #109 (line in Coconut source)


def unsignedStirling1st(n: int, k: int) -> int:  #117 (line in Coconut source)
    """
    unsignedStirling1st :: Integral a => a -> a -> Integer
    -- the permutations of n things with k cycles
    """  #121 (line in Coconut source)
    return abs(signedStirling1st(n, k))  #122 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unsignedStirling1st)  #117 (line in Coconut source)


def stirling2nd(n: int, k: int) -> int:  #125 (line in Coconut source)
    """
    stirling2nd :: Integral a => a -> a -> Integer
    -- the ways to divide n things into k sets that aren't empty
    """  #129 (line in Coconut source)
    return (  #130 (line in Coconut source)
        sum(  #131 (line in Coconut source)
            (negateIfOdd(k - i, binomial(k, i) * i**n) for i in range(k + 1))  #132 (line in Coconut source)
        ) // factorial(k)  #133 (line in Coconut source)
        if 0 <= k <= n  #134 (line in Coconut source)
        else 0)  #135 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(stirling2nd)  #125 (line in Coconut source)


def bernoulli(n: int) -> Fraction:  #139 (line in Coconut source)
    """
    bernoulli :: Integral a => a -> Rational
    -- of which bernoulli(1) is -1/2
    """  #143 (line in Coconut source)
    _coconut_where_size_0 = _nonnegative("bernoulli", n)  #151 (line in Coconut source)


    return sum((  #144 (line in Coconut source)
            Fraction(negateIfOdd(k, factorial(k) * stirling2nd(_coconut_where_size_0, k)), k + 1)  #146 (line in Coconut source)
            for k in range(_coconut_where_size_0 + 1)),  #147 (line in Coconut source)
        Fraction(0))  #149 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(bernoulli)  #139 (line in Coconut source)


def bellNumber(n: int) -> int:  #154 (line in Coconut source)
    """
    bellNumber :: Integral a => a -> Integer
    -- the ways to divide n things into sets
    """  #158 (line in Coconut source)
    _coconut_where_size_1 = _nonnegative("bellNumber", n)  #160 (line in Coconut source)


    return sum((stirling2nd(_coconut_where_size_1, k) for k in range(_coconut_where_size_1 + 1)))  #159 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(bellNumber)  #154 (line in Coconut source)


def bellNumbersArray(n: int) -> T.List[int]:  #163 (line in Coconut source)
    """
    bellNumbersArray :: Integral a => a -> Array Int Integer
    -- the Bell numbers from 0 to n
    """  #167 (line in Coconut source)
    return reduce(  #168 (line in Coconut source)
        lambda bells, m: bells + [sum(map((_coconut.operator.mul), pascalRow(m), bells)),],  #169 (line in Coconut source)
        range(n),  #170 (line in Coconut source)
        [1,])  #171 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bellNumbersArray)  #163 (line in Coconut source)


__all__ = [  #175 (line in Coconut source)
    "factorial",  #176 (line in Coconut source)
    "doubleFactorial",  #177 (line in Coconut source)
    "binomial",  #178 (line in Coconut source)
    "signedBinomial",  #179 (line in Coconut source)
    "pascalRow",  #180 (line in Coconut source)
    "multinomial",  #181 (line in Coconut source)
    "catalan",  #182 (line in Coconut source)
    "catalanTriangle",  #183 (line in Coconut source)
    "signedStirling1stArray",  #184 (line in Coconut source)
    "signedStirling1st",  #185 (line in Coconut source)
    "unsignedStirling1st",  #186 (line in Coconut source)
    "stirling2nd",  #187 (line in Coconut source)
    "bernoulli",  #188 (line in Coconut source)
    "bellNumber",  #189 (line in Coconut source)
    "bellNumbersArray"]  #190 (line in Coconut source)
