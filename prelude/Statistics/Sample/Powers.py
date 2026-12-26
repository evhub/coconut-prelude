#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x4a0c0594

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../prelude-source/Statistics/Sample/Powers.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Statistics.Sample.Powers (the statistics package): a summary of a sample, the
sums of its powers, that its moments can be found from in constant time, and
that can be put together with another's. They aren't as precise as
Statistics.Sample's.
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
if TYPE_CHECKING:
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, fmap, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, MatchError, CoconutWarning, MYPY, enumerate, filter, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType]
else:
    from __coconut__ import *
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



import math as _math  #8 (line in Coconut source)

from prelude.base.types import error  #10 (line in Coconut source)
from prelude.Data.Vector import Vector  #11 (line in Coconut source)


class Powers(_coconut.NamedTuple("Powers", [("sums", 'Vector[float]')])):  #14 (line in Coconut source)
    """
    newtype Powers = Powers (Vector Double)
    -- a Semigroup, for powers of the same order
    """  #18 (line in Coconut source)

    __slots__ = ()  #14 (line in Coconut source)
    _coconut_is_data = True  #14 (line in Coconut source)
    __match_args__ = ('sums',)  #14 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #14 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #14 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #14 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #14 (line in Coconut source)
    def __eq__(self, other):  #14 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #14 (line in Coconut source)
    def __hash__(self):  #14 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #14 (line in Coconut source)
    if not TYPE_CHECKING:  #14 (line in Coconut source)
        sums: Vector[float]  #14 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #14 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #14 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #14 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #14 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #14 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (sums,) = _coconut.data_field_getters(1)  #14 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #14 (line in Coconut source)

    def __mappend__(self, other: Powers) -> Powers:  #20 (line in Coconut source)
        return Powers(tuple((a + b for a, b in zip(self.sums, other.sums))))  #21 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('sums',))  #21 (line in Coconut source)

@_coconut_tco  #24 (line in Coconut source)
def powers(k: int, xs: _coconut.typing.Iterable[float]) -> Powers:  #24 (line in Coconut source)
    """
    powers :: Vector v Double => Int -> v Double -> Powers
    -- up to the kth ones, of which there must be at least 2
    """  #28 (line in Coconut source)
    if k < 2:  #30 (line in Coconut source)
        return _coconut_tail_call_of(error)("powers: too few powers")  #30 (line in Coconut source)
    return Powers(reduce(  #31 (line in Coconut source)
            lambda sums, x: tuple((s + x**i for i, s in enumerate(sums))),  #32 (line in Coconut source)
            xs,  #33 (line in Coconut source)
            (0.0,) * (k + 1)))  #34 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(powers)  #24 (line in Coconut source)


def order(p: Powers) -> int:  #39 (line in Coconut source)
    """
    order :: Powers -> Int
    -- the greatest power
    """  #43 (line in Coconut source)
    return len(p.sums) - 1  #44 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(order)  #39 (line in Coconut source)


def count(p: Powers) -> int:  #47 (line in Coconut source)
    """
    count :: Powers -> Int
    """  #50 (line in Coconut source)
    return int(p.sums[0])  #51 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(count)  #47 (line in Coconut source)


def sum(p: Powers) -> float:  #54 (line in Coconut source)
    """
    sum :: Powers -> Double
    """  #57 (line in Coconut source)
    return p.sums[1]  #58 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sum)  #54 (line in Coconut source)


def mean(p: Powers) -> float:  #61 (line in Coconut source)
    """
    mean :: Powers -> Double
    """  #64 (line in Coconut source)
    return p.sums[1] / p.sums[0] if p.sums[0] else 0.0  #65 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mean)  #61 (line in Coconut source)


@_coconut_tco  #68 (line in Coconut source)
def centralMoment(k: int, p: Powers) -> float:  #68 (line in Coconut source)
    """
    centralMoment :: Int -> Powers -> Double
    """  #71 (line in Coconut source)
    _coconut_where_m_0 = mean(p)  #82 (line in Coconut source)


    if not 0 <= k <= order(p):  #74 (line in Coconut source)
        return _coconut_tail_call_of(error)(f"centralMoment: invalid argument {k}, of {order(p)} powers")  #73 (line in Coconut source)
    return 1.0 if k == 0 else reduce(  #75 (line in Coconut source)
            lambda total, i: total + _math.comb(k, i) * (-_coconut_where_m_0)**(k - i) * p.sums[i],  #77 (line in Coconut source)
            range(k + 1),  #78 (line in Coconut source)
            0.0  #79 (line in Coconut source)
        ) / p.sums[0]  #80 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(centralMoment)  #68 (line in Coconut source)


@_coconut_tco  #85 (line in Coconut source)
def variance(p: Powers) -> float:  #85 (line in Coconut source)
    """
    variance :: Powers -> Double
    """  #88 (line in Coconut source)
    return _coconut_tail_call_of(centralMoment)(2, p)  #89 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(variance)  #85 (line in Coconut source)


def varianceUnbiased(p: Powers) -> float:  #92 (line in Coconut source)
    """
    varianceUnbiased :: Powers -> Double
    """  #95 (line in Coconut source)
    _coconut_where_n_0 = count(p)  #97 (line in Coconut source)


    return variance(p) * _coconut_where_n_0 / (_coconut_where_n_0 - 1) if _coconut_where_n_0 > 1 else 0.0  #96 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(varianceUnbiased)  #92 (line in Coconut source)


@_coconut_tco  #100 (line in Coconut source)
def stdDev(p: Powers) -> float:  #100 (line in Coconut source)
    """
    stdDev :: Powers -> Double
    """  #103 (line in Coconut source)
    return _coconut_tail_call_of((_math.sqrt))(variance(p))  #104 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(stdDev)  #100 (line in Coconut source)


def skewness(p: Powers) -> float:  #107 (line in Coconut source)
    """
    skewness :: Powers -> Double
    """  #110 (line in Coconut source)
    return centralMoment(3, p) * variance(p)**(-1.5)  #111 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(skewness)  #107 (line in Coconut source)


def kurtosis(p: Powers) -> float:  #114 (line in Coconut source)
    """
    kurtosis :: Powers -> Double
    """  #117 (line in Coconut source)
    return centralMoment(4, p) / variance(p)**2 - 3  #118 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(kurtosis)  #114 (line in Coconut source)


__all__ = [  #121 (line in Coconut source)
    "Powers",  #122 (line in Coconut source)
    "powers",  #123 (line in Coconut source)
    "order",  #124 (line in Coconut source)
    "count",  #125 (line in Coconut source)
    "sum",  #126 (line in Coconut source)
    "mean",  #127 (line in Coconut source)
    "centralMoment",  #128 (line in Coconut source)
    "variance",  #129 (line in Coconut source)
    "varianceUnbiased",  #130 (line in Coconut source)
    "stdDev",  #131 (line in Coconut source)
    "skewness",  #132 (line in Coconut source)
    "kurtosis"]  #133 (line in Coconut source)
