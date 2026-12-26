#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x4be361a2

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../../prelude-source/Math/NumberTheory/Recurrences/Bilinear.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Math.NumberTheory.Recurrences.Bilinear (from arithmoi): triangles of numbers, and the sequences
that are made from them. Each is an infinite list of rows:

    binomial$[5]                                # 1, 5, 10, 10, 5, 1
    bernoulli$[:7]                              # 1, -1/2, 1/6, 0, -1/30, 0, 1/42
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



from prelude.Math.NumberTheory.Primes.Internal import primes_between  #9 (line in Coconut source)
from prelude.Math.NumberTheory.Primes.Types import Prime  #10 (line in Coconut source)
from prelude.Math.NumberTheory.Recurrences.Linear import factorial  #11 (line in Coconut source)
from prelude.Math.NumberTheory.Recurrences.Linear import times_in_factorial  #11 (line in Coconut source)
from prelude.base.num import over  #12 (line in Coconut source)
from prelude.base.num import Rational  #12 (line in Coconut source)


#: binomial :: Semiring a => Infinite [a]
#: Pascal's triangle: binomial$[n][k] is comb(n, k)
binomial: _coconut.typing.Iterable[_coconut.typing.Sequence[int]] = iterate(lambda row: [*map((_coconut.operator.add), [*row, 0], [0, *row]),], [1,])  #17 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #17 (line in Coconut source)

#: binomialRotated :: Semiring a => Infinite (Infinite a)
#: Pascal's triangle by its diagonals: binomialRotated$[n]$[k] is comb(n + k, k)
binomialRotated: _coconut.typing.Iterable[_coconut.typing.Iterable[int]] = map(lambda n: binomialDiagonal(n), count())  #21 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #21 (line in Coconut source)


def binomialLine(n: int) -> _coconut.typing.Sequence[int]:  #24 (line in Coconut source)
    """
    binomialLine :: (Enum a, GcdDomain a) => a -> [a]
    -- binomial$[n], without the lines before it
    """  #28 (line in Coconut source)
    return (  #29 (line in Coconut source)
        (list)(  #32 (line in Coconut source)
        (scan)(lambda x, k: x * (n + 1 - k) // k,  #31 (line in Coconut source)
        range(1, n + 1)  #30 (line in Coconut source)
        , 1)))  #31 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(binomialLine)  #24 (line in Coconut source)


def binomialDiagonal(n: int) -> _coconut.typing.Iterable[int]:  #36 (line in Coconut source)
    """
    binomialDiagonal :: (Enum a, GcdDomain a) => a -> Infinite a
    -- binomialRotated$[n]: comb(n, 0), comb(n + 1, 1), comb(n + 2, 2), ...
    """  #40 (line in Coconut source)
    return (scan)(lambda x, k: x * (n + k) // k, count(1), 1)  #41 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(binomialDiagonal)  #36 (line in Coconut source)


def binomialFactors(n: int, k: int) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[Prime[int], int])]:  #44 (line in Coconut source)
    """
    binomialFactors :: Word -> Word -> [(Prime Word, Word)]
    -- the prime factors of comb(n, k)
    """  #48 (line in Coconut source)
    return [  #49 (line in Coconut source)
        (Prime(p), times)  #50 (line in Coconut source)
        for p in primes_between(2, n)  #51 (line in Coconut source)
        for times in [  #52 (line in Coconut source)
            times_in_factorial(p, n)  #53 (line in Coconut source)
            - times_in_factorial(p, n - k)  #54 (line in Coconut source)
            - times_in_factorial(p, k),]  #55 (line in Coconut source)
        if times]  #57 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(binomialFactors)  #44 (line in Coconut source)


def _next_row(func: _coconut.typing.Callable[[int, int, int], int], first: int, row: _coconut.typing.Sequence[int]) -> _coconut.typing.Sequence[int]:  #61 (line in Coconut source)
    """A row from the one before it: func(k, x, y) from the entries x and y above the k'th."""  #62 (line in Coconut source)
    return [first, *(func(k, x, y) for k, (x, y) in enumerate(zip(row, [*row[1:], 0]), 1))]  #63 (line in Coconut source)


#: stirling1 :: (Num a, Enum a) => Infinite [a]
#: stirling1$[n][k] is how many ways there are to put n things into k cycles
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_next_row)  #61 (line in Coconut source)


stirling1: _coconut.typing.Iterable[_coconut.typing.Sequence[int]] = scan(  #68 (line in Coconut source)
    lambda row, n: _next_row(lambda _, x, y: x + n * y, 0, row), count(), [1,])  #69 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #68 (line in Coconut source)

#: stirling2 :: (Num a, Enum a) => Infinite [a]
#: stirling2$[n][k] is how many ways there are to put n things into k sets
stirling2: _coconut.typing.Iterable[_coconut.typing.Sequence[int]] = iterate(_coconut_lambda_partial(_next_row, lambda k, x, y: x + k * y, 0), [1,])  #74 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #74 (line in Coconut source)

#: lah :: Integral a => Infinite [a]
#: lah$[n][k] is how many ways there are to put n + 1 things into k + 1 lists
lah: _coconut.typing.Iterable[_coconut.typing.Sequence[int]] = map(lambda n: _lah(n), count(1))  #78 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #78 (line in Coconut source)


def _lah(n: int) -> _coconut.typing.Sequence[int]:  #81 (line in Coconut source)
    return (  #82 (line in Coconut source)
        (list)(  #85 (line in Coconut source)
        (_coconut_complex_partial(scan, {0: lambda x, k: x * (n - k) // (k * (k + 1)), 2: _coconut_iter_getitem(factorial, n)}, 3, ()))(  #84 (line in Coconut source)
        range(1, n))))  #83 (line in Coconut source)


#: eulerian1 :: (Num a, Enum a) => Infinite [a]
#: eulerian1$[n][k] is how many orders of n things go up k times
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_lah)  #81 (line in Coconut source)


eulerian1: _coconut.typing.Iterable[_coconut.typing.Sequence[int]] = scan(  #91 (line in Coconut source)
    lambda row, n: _next_row(lambda k, x, y: (n - k) * x + (k + 1) * y, 1, row), count(1), [])  #92 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #91 (line in Coconut source)

#: eulerian2 :: (Num a, Enum a) => Infinite [a]
#: the Eulerian numbers of the second order
eulerian2: _coconut.typing.Iterable[_coconut.typing.Sequence[int]] = scan(  #97 (line in Coconut source)
    lambda row, n: _next_row(lambda k, x, y: (2 * n - k - 1) * x + (k + 1) * y, 1, row),  #98 (line in Coconut source)
    count(1), [])  #99 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #97 (line in Coconut source)


def _by_stirling(start: int, func: _coconut.typing.Callable[[int], Rational]) -> _coconut.typing.Iterable[Rational]:  #104 (line in Coconut source)
    """The sums of (-1) ** k * k! * func(k) * stirling2$[n][k + start], for each n."""  #105 (line in Coconut source)
    return map(  #106 (line in Coconut source)
        lambda row: sum(  #107 (line in Coconut source)
            ((-1)**k * f * func(k) * s  #108 (line in Coconut source)
            for k, (f, s) in enumerate(zip(factorial, row[start:])))  #109 (line in Coconut source)
        ) + over(0, 1),  #110 (line in Coconut source)
        stirling2)  #111 (line in Coconut source)


#: bernoulli :: Integral a => Infinite (Ratio a)
#: the Bernoulli numbers, the second of which is -1/2
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_by_stirling)  #104 (line in Coconut source)


bernoulli: _coconut.typing.Iterable[Rational] = _by_stirling(0, lambda k: over(1, k + 1))  #117 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #117 (line in Coconut source)


def faulhaberPoly(p: int) -> _coconut.typing.Sequence[Rational]:  #120 (line in Coconut source)
    """
    faulhaberPoly :: (GcdDomain a, Integral a) => Int -> [Ratio a]
    -- the coefficients of the polynomial f for which f(n) is the sum of k ** p for each k up to n
    """  #124 (line in Coconut source)
    numbers = (list)(_coconut_iter_getitem(bernoulli, _coconut.slice(None, p + 1)))  #125 (line in Coconut source)
    return [  #126 (line in Coconut source)
        over(0, 1), *(  #127 (line in Coconut source)
            (-1)**(p + 1 - k) * c * numbers[p + 1 - k] / (p + 1)  #129 (line in Coconut source)
            for k, c in enumerate(binomialLine(p + 1)[1:], 1))]  #130 (line in Coconut source)


#: euler :: Integral a => Infinite a
#: the Euler numbers
if not TYPE_CHECKING: _coconut_lazy_annotate_def(faulhaberPoly)  #120 (line in Coconut source)


euler: _coconut.typing.Iterable[int] = map(  #137 (line in Coconut source)
    (((lambda _coconut_obj: _coconut_obj.numerator) if TYPE_CHECKING else _coconut.operator.attrgetter("numerator"))),  #138 (line in Coconut source)
    _coconut_iter_getitem(_by_stirling(  #139 (line in Coconut source)
        1,  #140 (line in Coconut source)
        lambda k: over(0 if k % 4 == 3 else (-1)**(k // 4), 2**(k // 2))), _coconut.slice(1, None)))  #141 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #137 (line in Coconut source)

#: eulerPolyAt1 :: Integral a => Infinite (Ratio a)
#: the values at 1 of the Euler polynomials
eulerPolyAt1: _coconut.typing.Iterable[Rational] = _coconut_iter_getitem(_by_stirling(1, lambda k: over(1, 2**k)), _coconut.slice(1, None))  #147 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #147 (line in Coconut source)


__all__ = [  #150 (line in Coconut source)
    "binomial",  #151 (line in Coconut source)
    "binomialRotated",  #152 (line in Coconut source)
    "stirling1",  #153 (line in Coconut source)
    "stirling2",  #154 (line in Coconut source)
    "lah",  #155 (line in Coconut source)
    "eulerian1",  #156 (line in Coconut source)
    "eulerian2",  #157 (line in Coconut source)
    "bernoulli",  #158 (line in Coconut source)
    "euler",  #159 (line in Coconut source)
    "eulerPolyAt1",  #160 (line in Coconut source)
    "binomialLine",  #161 (line in Coconut source)
    "binomialDiagonal",  #162 (line in Coconut source)
    "binomialFactors",  #163 (line in Coconut source)
    "faulhaberPoly"]  #164 (line in Coconut source)
