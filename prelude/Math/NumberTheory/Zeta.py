#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x9f4c1703

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../prelude-source/Math/NumberTheory/Zeta.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Math.NumberTheory.Zeta (from arithmoi): the values of the zeta and beta functions for whole numbers.

    zetasEven$[:3]                      # -1/2, 1/6 * pi**2, and 1/90 * pi**4, exactly
    zetas(1e-14)$[3]                    # 1.2020569031595945: Apéry's constant

Each is an infinite list, whose n'th element is the value at n.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__))))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-2])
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



from fractions import Fraction as _Fraction  #10 (line in Coconut source)
from math import factorial as _factorial  #11 (line in Coconut source)
from math import inf as _inf  #11 (line in Coconut source)
from math import prod as _prod  #11 (line in Coconut source)

from prelude.Data.ExactPi import Exact  #13 (line in Coconut source)
from prelude.Data.ExactPi import ExactPi  #13 (line in Coconut source)
from prelude.Data.ExactPi import getRationalLimit  #13 (line in Coconut source)
from prelude.Data.ExactPi import rationalApproximations  #13 (line in Coconut source)
from prelude.Math.NumberTheory.Recurrences.Bilinear import bernoulli  #14 (line in Coconut source)
from prelude.Math.NumberTheory.Recurrences.Bilinear import euler  #14 (line in Coconut source)


#: zetasEven :: Infinite ExactPi
#: exact values of the Riemann zeta function at 0, 2, 4, ...
zetasEven: _coconut.typing.Iterable[ExactPi] = map(  #19 (line in Coconut source)
    lambda k, b: Exact(2 * k, (-1)**(k + 1) * b * _Fraction(4**k, 2 * _factorial(2 * k))),  #20 (line in Coconut source)
    count(),  #21 (line in Coconut source)
    _coconut_iter_getitem(bernoulli, _coconut.slice(None, None, 2)))  #22 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #19 (line in Coconut source)


def _numbers(eps: float, exact: _coconut.typing.Iterable[ExactPi]) -> _coconut.typing.Iterable[float]:  #26 (line in Coconut source)
    return (map)(  #27 (line in Coconut source)
        _coconut_base_compose(rationalApproximations, (_coconut_lambda_partial(getRationalLimit, lambda a, b: abs(a - b) < eps), 0, False)), exact)  #28 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_numbers)  #26 (line in Coconut source)


def _interleave(xs: _coconut.typing.Iterable[float], ys: _coconut.typing.Iterable[float]) -> _coconut.typing.Iterable[float]:  #32 (line in Coconut source)
    return (flatten)(zip(xs, ys))  #32 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_interleave)  #32 (line in Coconut source)


def zetas(eps: float) -> _coconut.typing.Iterable[float]:  #35 (line in Coconut source)
    """
    zetas :: (Floating a, Ord a) => a -> Infinite a
    -- the Riemann zeta function at 0, 1, 2, ..., to about the given precision
    """  #39 (line in Coconut source)
    _coconut_where_even_0 = _numbers(eps, zetasEven)  #44 (line in Coconut source)


    #: betasOdd :: Infinite ExactPi
    #: exact values of the Dirichlet beta function at 1, 3, 5, ...
    return _coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in (lambda: [_coconut_iter_getitem(_coconut_where_even_0, 0), _inf], lambda: scan(  #40 (line in Coconut source)
        lambda x, y: max(1.0, min(y, 1 + (x - 1) / 2)),  #41 (line in Coconut source)
        _interleave(_coconut_iter_getitem(_coconut_where_even_0, _coconut.slice(1, None)), _coconut_iter_getitem(zetaHurwitz(eps, 1.0), _coconut.slice(3, None, 2)))))))  #42 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(zetas)  #35 (line in Coconut source)


betasOdd: _coconut.typing.Iterable[ExactPi] = map(  #49 (line in Coconut source)
    lambda k, e: Exact(  #50 (line in Coconut source)
        2 * k + 1, (-1)**k * _Fraction(e, 4**(k + 1) * _factorial(2 * k))),  #51 (line in Coconut source)
    count(),  #53 (line in Coconut source)
    _coconut_iter_getitem(euler, _coconut.slice(None, None, 2)))  #54 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #49 (line in Coconut source)


def betas(eps: float) -> _coconut.typing.Iterable[float]:  #58 (line in Coconut source)
    """
    betas :: (Floating a, Ord a) => a -> Infinite a
    -- the Dirichlet beta function at 0, 1, 2, ..., to about the given precision
    """  #62 (line in Coconut source)
    _coconut_where_odd_0 = _numbers(eps, betasOdd)  #66 (line in Coconut source)
    _coconut_where_even_1 = map(  #67 (line in Coconut source)
        lambda quarter, more, k: (quarter - more) / 16**k,  #68 (line in Coconut source)
        _coconut_iter_getitem(zetaHurwitz(eps, 0.25), _coconut.slice(2, None, 2)),  #69 (line in Coconut source)
        _coconut_iter_getitem(zetaHurwitz(eps, 0.75), _coconut.slice(2, None, 2)),  #70 (line in Coconut source)
        count(1))  #71 (line in Coconut source)


    return _coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in (lambda: [0.5, _coconut_iter_getitem(_coconut_where_odd_0, 0)], lambda: scan(  #63 (line in Coconut source)
        lambda x, y: min(1.0, max(y, 1 + (x - 1) / 2)), _interleave(_coconut_where_even_1, _coconut_iter_getitem(_coconut_where_odd_0, _coconut.slice(1, None)))))))  #64 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(betas)  #58 (line in Coconut source)


def zetaHurwitz(eps: float, a: float) -> _coconut.typing.Iterable[float]:  #75 (line in Coconut source)
    """
    zetaHurwitz :: (Floating a, Ord a) => a -> a -> Infinite a
    -- the Hurwitz zeta function at 0, 1, 2, ..., with the second argument a, by the
    --  Euler-Maclaurin formula
    """  #80 (line in Coconut source)
    digits = sum((1 for _ in (takewhile)((_coconut_complex_partial(_coconut.operator.ge, {1: 1}, 2, ())), iterate((_coconut_complex_partial(_coconut.operator.truediv, {1: 10}, 2, ())), 1 / eps))))  #81 (line in Coconut source)
    n = digits * 33 // 10  #82 (line in Coconut source)
    end = a + n  #83 (line in Coconut source)
    corrections = [  #84 (line in Coconut source)
        float(b / _factorial(2 * j)) / end**(2 * j - 1)  #85 (line in Coconut source)
        for j, b in enumerate(_coconut_iter_getitem(bernoulli, _coconut.slice(2, 2 * n + 2, 2)), 1)]  #86 (line in Coconut source)

    def at(s: int) -> float:  #89 (line in Coconut source)
        """The first n terms, an integral for the rest, and corrections by its derivatives."""  #90 (line in Coconut source)
        rising = (_prod(range(s, s + 2 * j - 1)) for j in count(1))  #91 (line in Coconut source)
        return (  #92 (line in Coconut source)
            sum(((a + k)**-s for k in range(n)))  #93 (line in Coconut source)
            + (end**(1 - s) / (s - 1) if s != 1 else _inf)  #94 (line in Coconut source)
            + end**-s * (0.5 + sum((c * r for c, r in zip(corrections, rising)))))  #95 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(at, None, lambda: {"int": lambda: int, "float": lambda: float})  #89 (line in Coconut source)


    return map(at, count())  #98 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zetaHurwitz)  #75 (line in Coconut source)


__all__ = [  #101 (line in Coconut source)
    "zetasEven",  #102 (line in Coconut source)
    "betasOdd",  #103 (line in Coconut source)
    "zetas",  #104 (line in Coconut source)
    "betas",  #105 (line in Coconut source)
    "zetaHurwitz"]  #106 (line in Coconut source)
