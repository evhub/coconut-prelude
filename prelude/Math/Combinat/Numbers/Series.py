#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xcd74eeb1

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../../prelude-source/Math/Combinat/Numbers/Series.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Math.Combinat.Numbers.Series: power series, as the infinite iterators of
their coefficients.

    from prelude.Math.Combinat.Numbers.Series import coinSeries, expSeries, mulSeries
    coinSeries([1, 5, 10, 25])$[100]                   # 242 ways to change a dollar
    list(mulSeries(expSeries(), expSeries())$[:4])     # 1, 2, 2, 4/3

A series can be given as any iterable, which goes on with zeros if it ends. In
Haskell the names of particular series are values; here they're functions, since
an iterator is used up when it's gone through. Dividing ints gives Fractions.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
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



if TYPE_CHECKING:  #14 (line in Coconut source)
    import typing as T  #14 (line in Coconut source)
else:  #14 (line in Coconut source)
    try:  #14 (line in Coconut source)
        T = _coconut.typing  #14 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #14 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #14 (line in Coconut source)
from fractions import Fraction  #15 (line in Coconut source)

from prelude.base.types import ErrorCall  #17 (line in Coconut source)
from prelude.Data.List import repeat  #18 (line in Coconut source)
from prelude.Math.Combinat.Numbers.Sequences import catalan  #19 (line in Coconut source)
from prelude.Math.Combinat.Sign import Sign  #20 (line in Coconut source)
from prelude.Math.Combinat.Sign import signValue  #20 (line in Coconut source)


if TYPE_CHECKING:  #23 (line in Coconut source)
    Series = _coconut.TypeAliasType("Series", '_coconut.typing.Iterable[T.Any]')  # type: _coconut.typing.TypeAlias  #23 (line in Coconut source)
else:  #23 (line in Coconut source)
    Series = _coconut_type_alias('Series', '_coconut.typing.Iterable[T.Any]', _coconut.globals())  #23 (line in Coconut source)



def _endless(series: Series) -> Series:  #26 (line in Coconut source)
    return _coconut_chain(_coconut_lazy_list(_coconut_func() for _coconut_func in (_coconut_eager_thunk(lambda: series), lambda: repeat(0))))  #26 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_endless)  #26 (line in Coconut source)


@_coconut_tco  #29 (line in Coconut source)
def unitSeries() -> Series:  #29 (line in Coconut source)
    """
    unitSeries :: Num a => [a]
    -- 1
    """  #33 (line in Coconut source)
    return _coconut_tail_call_of(constSeries)(1)  #34 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unitSeries)  #29 (line in Coconut source)


@_coconut_tco  #37 (line in Coconut source)
def zeroSeries() -> Series:  #37 (line in Coconut source)
    """
    zeroSeries :: Num a => [a]
    -- 0
    """  #41 (line in Coconut source)
    return _coconut_tail_call_of(repeat)(0)  #42 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zeroSeries)  #37 (line in Coconut source)


@_coconut_tco  #45 (line in Coconut source)
def constSeries(x: T.Any) -> Series:  #45 (line in Coconut source)
    """
    constSeries :: Num a => a -> [a]
    """  #48 (line in Coconut source)
    return _coconut_tail_call_of(_endless)([x,])  #49 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(constSeries)  #45 (line in Coconut source)


@_coconut_tco  #52 (line in Coconut source)
def idSeries() -> Series:  #52 (line in Coconut source)
    """
    idSeries :: Num a => [a]
    -- x
    """  #56 (line in Coconut source)
    return _coconut_tail_call_of(powerTerm)(1)  #57 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(idSeries)  #52 (line in Coconut source)


@_coconut_tco  #60 (line in Coconut source)
def powerTerm(n: int) -> Series:  #60 (line in Coconut source)
    """
    powerTerm :: Num a => Int -> [a]
    -- x^n
    """  #64 (line in Coconut source)
    return _coconut_tail_call_of(_endless)([*[0,] * n, 1])  #65 (line in Coconut source)


# Arithmetic:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(powerTerm)  #60 (line in Coconut source)


@_coconut_tco  #71 (line in Coconut source)
def _over(x: T.Any, y: T.Any) -> T.Any:  #71 (line in Coconut source)
    if (_coconut.isinstance)(x, int) and (_coconut.isinstance)(y, int):  #72 (line in Coconut source)
        return _coconut_tail_call_of(Fraction)(x, y)  #72 (line in Coconut source)
    return x / y  #72 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_over)  #71 (line in Coconut source)


def addSeries(xs: Series, ys: Series) -> Series:  #75 (line in Coconut source)
    """
    addSeries :: Num a => [a] -> [a] -> [a]
    -- (this and subSeries end when both do)
    """  #79 (line in Coconut source)
    return (x + y for x, y in zip_longest(xs, ys, fillvalue=0))  #80 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(addSeries)  #75 (line in Coconut source)


def sumSeries(series: _coconut.typing.Iterable[Series]) -> Series:  #83 (line in Coconut source)
    """
    sumSeries :: Num a => [[a]] -> [a]
    """  #86 (line in Coconut source)
    return map(sum, zip_longest(*series, fillvalue=0))  #87 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sumSeries)  #83 (line in Coconut source)


def subSeries(xs: Series, ys: Series) -> Series:  #90 (line in Coconut source)
    """
    subSeries :: Num a => [a] -> [a] -> [a]
    """  #93 (line in Coconut source)
    return (x - y for x, y in zip_longest(xs, ys, fillvalue=0))  #94 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(subSeries)  #90 (line in Coconut source)


def negateSeries(xs: Series) -> Series:  #97 (line in Coconut source)
    """
    negateSeries :: Num a => [a] -> [a]
    """  #100 (line in Coconut source)
    return map((_coconut_minus), xs)  #101 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(negateSeries)  #97 (line in Coconut source)


def scaleSeries(n: T.Any, xs: Series) -> Series:  #104 (line in Coconut source)
    """
    scaleSeries :: Num a => a -> [a] -> [a]
    """  #107 (line in Coconut source)
    return map((_coconut_complex_partial(_coconut.operator.mul, {1: n}, 2, ())), xs)  #108 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scaleSeries)  #104 (line in Coconut source)


def _recurrence(next_: _coconut.typing.Callable[[int, T.List[T.Any]], T.Any]) -> Series:  #111 (line in Coconut source)
    """A series whose coefficients each come from a function of their position and all those before."""  #112 (line in Coconut source)
    done: T.List[T.Any] = []  #113 (line in Coconut source)
    # (an iterator, since getting the nth item of Coconut's map skips the ones before it)
    return iter(map((lambda n: _appended(done, next_(n, done))), count()))  #115 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_recurrence)  #111 (line in Coconut source)


def _appended(done: T.List[T.Any], x: T.Any) -> T.Any:  #118 (line in Coconut source)
    done.append(x)  # NOQA (it's the series' own list, and copying it for each would take quadratic time)  #119 (line in Coconut source)
    return x  #120 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_appended)  #118 (line in Coconut source)


def _seen(series: Series) -> _coconut.typing.Callable[[int], T.Any]:  #123 (line in Coconut source)
    """A function to get any coefficient of a series, each of which is only worked out once."""  #124 (line in Coconut source)
    left = iter(_endless(series))  #125 (line in Coconut source)
    done: T.List[T.Any] = []  #126 (line in Coconut source)
    return _coconut_partial(_coefficient, left, done)  #127 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_seen)  #123 (line in Coconut source)


def _coefficient(left: T.Iterator[T.Any], done: T.List[T.Any], n: int) -> T.Any:  #130 (line in Coconut source)
    done.extend(_coconut_iter_getitem(left, _coconut.slice(None, max(n + 1 - len(done), 0))))  # NOQA (as in _appended)  #131 (line in Coconut source)
    return done[n]  #132 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coefficient)  #130 (line in Coconut source)


@_coconut_tco  #135 (line in Coconut source)
def mulSeries(xs: Series, ys: Series) -> Series:  #135 (line in Coconut source)
    """
    mulSeries :: Num a => [a] -> [a] -> [a]
    """  #138 (line in Coconut source)
    _coconut_where_x_0, _coconut_where_y_0 = _seen(xs), _seen(ys)  #140 (line in Coconut source)


    return _coconut_tail_call_of(_recurrence)(lambda n, _: sum(_coconut_where_x_0(i) * _coconut_where_y_0(n - i) for i in range(n + 1)))  #139 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(mulSeries)  #135 (line in Coconut source)


def productOfSeries(series: _coconut.typing.Iterable[Series]) -> Series:  #143 (line in Coconut source)
    """
    productOfSeries :: Num a => [[a]] -> [a]
    """  #146 (line in Coconut source)
    return reduce(mulSeries, series, unitSeries())  #147 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(productOfSeries)  #143 (line in Coconut source)


@_coconut_tco  #150 (line in Coconut source)
def divSeries(xs: Series, ys: Series) -> Series:  #150 (line in Coconut source)
    """
    divSeries :: (Eq a, Fractional a) => [a] -> [a] -> [a]
    -- if both start with zeros, those cancel out
    """  #154 (line in Coconut source)
    _coconut_where_x_1, _coconut_where_y_1 = _seen(xs), _seen(ys)  #158 (line in Coconut source)
    _coconut_where_zeros_0 = (  #159 (line in Coconut source)
        _coconut_iter_getitem(((filter)(lambda n: _coconut_where_x_1(n) != 0 or _coconut_where_y_1(n) != 0,  #161 (line in Coconut source)
        count())), (0)))  #160 (line in Coconut source)


    return _coconut_tail_call_of(_recurrence)(  #155 (line in Coconut source)
        lambda n, done: _over(_coconut_where_x_1(n + _coconut_where_zeros_0) - _convolved(_coconut_where_y_1, _coconut_where_zeros_0, done, n), _coconut_where_y_1(_coconut_where_zeros_0)))  #156 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(divSeries)  #150 (line in Coconut source)


def _convolved(y: _coconut.typing.Callable[[int], T.Any], offset: int, done: T.List[T.Any], n: int) -> T.Any:  #166 (line in Coconut source)
    """The part of the nth coefficient of done * y that comes from what's done."""  #167 (line in Coconut source)
    return sum((done[i] * y(n - i + offset) for i in range(n)))  #168 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_convolved)  #166 (line in Coconut source)


@_coconut_tco  #171 (line in Coconut source)
def reciprocalSeries(series: Series) -> Series:  #171 (line in Coconut source)
    """
    reciprocalSeries :: (Eq a, Fractional a) => [a] -> [a]
    """  #174 (line in Coconut source)
    return _coconut_tail_call_of(divSeries)(  #175 (line in Coconut source)
        unitSeries(), _starting("reciprocalSeries", "other than 0", _coconut_partial((_coconut.operator.ne), 0), series))  #176 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(reciprocalSeries)  #171 (line in Coconut source)


def _starting(name: str, what: str, wanted: _coconut.typing.Callable[[T.Any], bool], series: Series) -> Series:  #180 (line in Coconut source)
    """A series whose first coefficient has been checked."""  #181 (line in Coconut source)
    coefficient = _seen(series)  #182 (line in Coconut source)
    if not wanted(coefficient(0)):  #183 (line in Coconut source)
        raise ErrorCall(  #184 (line in Coconut source)
            f"{name}: the series must start with a coefficient that is {what}")  #185 (line in Coconut source)
    return map(coefficient, count())  #187 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_starting)  #180 (line in Coconut source)


@_coconut_tco  #190 (line in Coconut source)
def integralReciprocalSeries(series: Series) -> Series:  #190 (line in Coconut source)
    """
    integralReciprocalSeries :: (Eq a, Num a) => [a] -> [a]
    -- of a series that starts with 1, without dividing anything
    """  #194 (line in Coconut source)
    _coconut_where_x_2 = _seen(_starting("integralReciprocalSeries", "1", (_coconut_complex_partial(_coconut.operator.eq, {1: 1}, 2, ())), series))  #196 (line in Coconut source)


    return _coconut_tail_call_of(_recurrence)(lambda n, done: int(n == 0) - _convolved(_coconut_where_x_2, 0, done, n))  #195 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(integralReciprocalSeries)  #190 (line in Coconut source)


@_coconut_tco  #199 (line in Coconut source)
def composeSeries(xs: Series, ys: Series) -> Series:  #199 (line in Coconut source)
    """
    composeSeries :: (Eq a, Num a) => [a] -> [a] -> [a]
    -- the first function of the second, which has to be 0 at 0
    """  #203 (line in Coconut source)
    _coconut_where_f_0 = _seen(xs)  #205 (line in Coconut source)
    _coconut_where_g_0 = _seen(_starting("composeSeries", "0 for the inner series", (_coconut_complex_partial(_coconut.operator.eq, {1: 0}, 2, ())), ys))  #206 (line in Coconut source)

    @memoize()  #208 (line in Coconut source)
    @_coconut_tco  #209 (line in Coconut source)
    def _coconut_where_power_0(k, n):  #209 (line in Coconut source)
        if k:  #212 (line in Coconut source)
            # (those with a smaller n are known by the time that they're needed)
            return sum((_coconut_where_g_0(i) * _coconut_where_power_0(k - 1, n - i) for i in range(1, n - k + 2)))  #211 (line in Coconut source)
        return _coconut_tail_call_of(int)(n == 0)  #213 (line in Coconut source)



    return _coconut_tail_call_of(_recurrence)(lambda n, _: sum(_coconut_where_f_0(k) * _coconut_where_power_0(k, n) for k in range(n + 1)))  #204 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(composeSeries)  #199 (line in Coconut source)


@_coconut_tco  #217 (line in Coconut source)
def substitute(xs: Series, ys: Series) -> Series:  #217 (line in Coconut source)
    """
    substitute :: (Eq a, Num a) => [a] -> [a] -> [a]
    -- composeSeries the other way around
    """  #221 (line in Coconut source)
    return _coconut_tail_call_of(composeSeries)(ys, xs)  #222 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(substitute)  #217 (line in Coconut source)


def lagrangeInversion(series: Series) -> Series:  #225 (line in Coconut source)
    """
    lagrangeInversion :: (Eq a, Fractional a) => [a] -> [a]
    -- the inverse function of one that's 0 at 0, but whose derivative isn't
    """  #229 (line in Coconut source)
    # Lagrange's formula: the inverse's nth coefficient is the one of x^(n - 1) in (x / f(x))^n / n
    _coconut_where_starting_0 = _seen(_starting("lagrangeInversion", "0", (_coconut_complex_partial(_coconut.operator.eq, {1: 0}, 2, ())), series))  #232 (line in Coconut source)
    _coconut_where_h_0 = _seen(reciprocalSeries((_coconut_where_starting_0(n) for n in count(1))))  #233 (line in Coconut source)


    return _coconut_chain(_coconut_lazy_list(_coconut_func() for _coconut_func in (lambda: [0,], lambda: (_over(_power_coefficient(_coconut_where_h_0, n, n - 1), n) for n in count(1)))))  #231 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(lagrangeInversion)  #225 (line in Coconut source)


def _power_coefficient(h: _coconut.typing.Callable[[int], T.Any], n: int, last: int) -> T.Any:  #236 (line in Coconut source)
    """The coefficient of x^last in h^n."""  #237 (line in Coconut source)
    return _coconut_iter_getitem(_recurrence(lambda m, done: (  #238 (line in Coconut source)
        _over(  #239 (line in Coconut source)
            sum((((n + 1) * k - m) * h(k) * done[m - k] for k in range(1, m + 1))),  #240 (line in Coconut source)
            m * h(0)  #241 (line in Coconut source)
        ) if m else h(0)**n)),  #242 (line in Coconut source)
        last)  #243 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_power_coefficient)  #236 (line in Coconut source)


def differentiateSeries(series: Series) -> Series:  #246 (line in Coconut source)
    """
    differentiateSeries :: Num a => [a] -> [a]
    """  #249 (line in Coconut source)
    return map((_coconut.operator.mul), count(1), _coconut_iter_getitem(series, _coconut.slice(1, None)))  #250 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(differentiateSeries)  #246 (line in Coconut source)


def integrateSeries(series: Series) -> Series:  #253 (line in Coconut source)
    """
    integrateSeries :: Fractional a => [a] -> [a]
    """  #256 (line in Coconut source)
    return _coconut_chain(_coconut_lazy_list(_coconut_func() for _coconut_func in (lambda: [0,], lambda: map(_over, series, count(1)))))  #257 (line in Coconut source)


# Particular functions:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(integrateSeries)  #253 (line in Coconut source)


def expSeries() -> Series:  #263 (line in Coconut source)
    """
    expSeries :: Fractional a => [a]
    """  #266 (line in Coconut source)
    return scan((_coconut.operator.truediv), count(1), Fraction(1))  #267 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(expSeries)  #263 (line in Coconut source)


def _every_other(first: int, sign: int) -> Series:  #270 (line in Coconut source)
    """The coefficients of exp's series at every other power, whose signs can alternate."""  #271 (line in Coconut source)
    return (  #272 (line in Coconut source)
        x * sign**(n // 2) if n % 2 == first else 0  #273 (line in Coconut source)
        for n, x in enumerate(expSeries()))  #274 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_every_other)  #270 (line in Coconut source)


@_coconut_tco  #278 (line in Coconut source)
def cosSeries() -> Series:  #278 (line in Coconut source)
    """
    cosSeries :: Fractional a => [a]
    """  #281 (line in Coconut source)
    return _coconut_tail_call_of(_every_other)(0, -1)  #282 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cosSeries)  #278 (line in Coconut source)


@_coconut_tco  #285 (line in Coconut source)
def sinSeries() -> Series:  #285 (line in Coconut source)
    """
    sinSeries :: Fractional a => [a]
    """  #288 (line in Coconut source)
    return _coconut_tail_call_of(_every_other)(1, -1)  #289 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sinSeries)  #285 (line in Coconut source)


@_coconut_tco  #292 (line in Coconut source)
def coshSeries() -> Series:  #292 (line in Coconut source)
    """
    coshSeries :: Fractional a => [a]
    """  #295 (line in Coconut source)
    return _coconut_tail_call_of(_every_other)(0, 1)  #296 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(coshSeries)  #292 (line in Coconut source)


@_coconut_tco  #299 (line in Coconut source)
def sinhSeries() -> Series:  #299 (line in Coconut source)
    """
    sinhSeries :: Fractional a => [a]
    """  #302 (line in Coconut source)
    return _coconut_tail_call_of(_every_other)(1, 1)  #303 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sinhSeries)  #299 (line in Coconut source)


def log1Series() -> Series:  #306 (line in Coconut source)
    """
    log1Series :: Fractional a => [a]
    -- of log(1 + x)
    """  #310 (line in Coconut source)
    return _coconut_chain(_coconut_lazy_list(_coconut_func() for _coconut_func in (lambda: [0,], lambda: (Fraction(1 if n % 2 else -1, n) for n in count(1)))))  #311 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(log1Series)  #306 (line in Coconut source)


def dyckSeries() -> Series:  #314 (line in Coconut source)
    """
    dyckSeries :: Num a => [a]
    -- the Catalan numbers
    """  #318 (line in Coconut source)
    return map(catalan, count())  #319 (line in Coconut source)


# Generating functions:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dyckSeries)  #314 (line in Coconut source)


@_coconut_tco  #325 (line in Coconut source)
def _feedback(terms: T.List[(_coconut.typing.Tuple[T.Any, int])], series: Series) -> Series:  #325 (line in Coconut source)
    """A series divided by 1 - the sum of a * x^k for each (a, k)."""  #326 (line in Coconut source)
    _coconut_where_x_3 = _seen(series)  #330 (line in Coconut source)


    return _coconut_tail_call_of(_recurrence)(  #327 (line in Coconut source)
        lambda n, done: _coconut_where_x_3(n) + sum((a * done[n - k] for a, k in terms if k <= n)))  #328 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_feedback)  #325 (line in Coconut source)


def _ones(ks: _coconut.typing.Iterable[int]) -> T.List[(_coconut.typing.Tuple[T.Any, int])]:  #333 (line in Coconut source)
    return [(1, k) for k in ks]  #333 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_ones)  #333 (line in Coconut source)


@_coconut_tco  #336 (line in Coconut source)
def coinSeries(ks: _coconut.typing.Iterable[int]) -> Series:  #336 (line in Coconut source)
    """
    coinSeries :: [Int] -> [Integer]
    -- how many ways there are to pay each amount with coins of these sizes, which is the
    -- product of 1 / (1 - x^k)
    """  #341 (line in Coconut source)
    return _coconut_tail_call_of(convolveWithCoinSeries)(ks, unitSeries())  #342 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(coinSeries)  #336 (line in Coconut source)


@_coconut_tco  #345 (line in Coconut source)
def coinSeries_(terms: _coconut.typing.Iterable[(_coconut.typing.Tuple[T.Any, int])]) -> Series:  #345 (line in Coconut source)
    """
    coinSeries' :: Num a => [(a, Int)] -> [a]
    -- the product of 1 / (1 - a * x^k)
    """  #349 (line in Coconut source)
    return _coconut_tail_call_of(convolveWithCoinSeries_)(terms, unitSeries())  #350 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(coinSeries_)  #345 (line in Coconut source)


@_coconut_tco  #353 (line in Coconut source)
def convolveWithCoinSeries(ks: _coconut.typing.Iterable[int], series: Series) -> Series:  #353 (line in Coconut source)
    """
    convolveWithCoinSeries :: [Int] -> [Integer] -> [Integer]
    """  #356 (line in Coconut source)
    return _coconut_tail_call_of(convolveWithCoinSeries_)(_ones(ks), series)  #357 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(convolveWithCoinSeries)  #353 (line in Coconut source)


def convolveWithCoinSeries_(terms: _coconut.typing.Iterable[(_coconut.typing.Tuple[T.Any, int])], series: Series) -> Series:  #360 (line in Coconut source)
    """
    convolveWithCoinSeries' :: Num a => [(a, Int)] -> [a] -> [a]
    """  #363 (line in Coconut source)
    return reduce(lambda xs, term: _feedback([term,], xs), terms, series)  #364 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(convolveWithCoinSeries_)  #360 (line in Coconut source)


@_coconut_tco  #367 (line in Coconut source)
def pseries(ks: _coconut.typing.Iterable[int]) -> Series:  #367 (line in Coconut source)
    """
    pseries :: [Int] -> [Integer]
    -- 1 / (1 - x^k1 - x^k2 - …): how many ways there are to pay with coins in some order
    """  #371 (line in Coconut source)
    return _coconut_tail_call_of(convolveWithPSeries)(ks, unitSeries())  #372 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pseries)  #367 (line in Coconut source)


@_coconut_tco  #375 (line in Coconut source)
def pseries_(terms: _coconut.typing.Iterable[(_coconut.typing.Tuple[T.Any, int])]) -> Series:  #375 (line in Coconut source)
    """
    pseries' :: Num a => [(a, Int)] -> [a]
    -- 1 / (1 - a1 * x^k1 - a2 * x^k2 - …)
    """  #379 (line in Coconut source)
    return _coconut_tail_call_of(convolveWithPSeries_)(terms, unitSeries())  #380 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pseries_)  #375 (line in Coconut source)


@_coconut_tco  #383 (line in Coconut source)
def convolveWithPSeries(ks: _coconut.typing.Iterable[int], series: Series) -> Series:  #383 (line in Coconut source)
    """
    convolveWithPSeries :: [Int] -> [Integer] -> [Integer]
    """  #386 (line in Coconut source)
    return _coconut_tail_call_of(convolveWithPSeries_)(_ones(ks), series)  #387 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(convolveWithPSeries)  #383 (line in Coconut source)


@_coconut_tco  #390 (line in Coconut source)
def convolveWithPSeries_(terms: _coconut.typing.Iterable[(_coconut.typing.Tuple[T.Any, int])], series: Series) -> Series:  #390 (line in Coconut source)
    """
    convolveWithPSeries' :: Num a => [(a, Int)] -> [a] -> [a]
    """  #393 (line in Coconut source)
    return _coconut_tail_call_of(_feedback)(list(terms), series)  #394 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(convolveWithPSeries_)  #390 (line in Coconut source)


@_coconut_tco  #397 (line in Coconut source)
def signedPSeries(terms: _coconut.typing.Iterable[(_coconut.typing.Tuple[Sign, int])]) -> Series:  #397 (line in Coconut source)
    """
    signedPSeries :: [(Sign, Int)] -> [Integer]
    -- 1 / (1 ± x^k1 ± x^k2 ± …), with these signs
    """  #401 (line in Coconut source)
    return _coconut_tail_call_of(convolveWithSignedPSeries)(terms, unitSeries())  #402 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(signedPSeries)  #397 (line in Coconut source)


@_coconut_tco  #405 (line in Coconut source)
def convolveWithSignedPSeries(terms: _coconut.typing.Iterable[(_coconut.typing.Tuple[Sign, int])], series: Series) -> Series:  #405 (line in Coconut source)
    """
    convolveWithSignedPSeries :: [(Sign, Int)] -> [Integer] -> [Integer]
    """  #408 (line in Coconut source)
    return _coconut_tail_call_of(convolveWithPSeries_)([(-signValue(sign), k) for sign, k in terms], series)  #409 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(convolveWithSignedPSeries)  #405 (line in Coconut source)


@_coconut_tco  #412 (line in Coconut source)
def productPSeries(kss: _coconut.typing.Iterable[_coconut.typing.Iterable[int]]) -> Series:  #412 (line in Coconut source)
    """
    productPSeries :: [[Int]] -> [Integer]
    """  #415 (line in Coconut source)
    return _coconut_tail_call_of(convolveWithProductPSeries)(kss, unitSeries())  #416 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(productPSeries)  #412 (line in Coconut source)


@_coconut_tco  #419 (line in Coconut source)
def productPSeries_(terms: _coconut.typing.Iterable[_coconut.typing.Iterable[(_coconut.typing.Tuple[T.Any, int])]]) -> Series:  #419 (line in Coconut source)
    """
    productPSeries' :: Num a => [[(a, Int)]] -> [a]
    """  #422 (line in Coconut source)
    return _coconut_tail_call_of(convolveWithProductPSeries_)(terms, unitSeries())  #423 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(productPSeries_)  #419 (line in Coconut source)


@_coconut_tco  #426 (line in Coconut source)
def convolveWithProductPSeries(kss: _coconut.typing.Iterable[_coconut.typing.Iterable[int]], series: Series) -> Series:  #426 (line in Coconut source)
    """
    convolveWithProductPSeries :: [[Int]] -> [Integer] -> [Integer]
    """  #429 (line in Coconut source)
    return _coconut_tail_call_of(convolveWithProductPSeries_)(map(_ones, kss), series)  #430 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(convolveWithProductPSeries)  #426 (line in Coconut source)


def convolveWithProductPSeries_(terms: _coconut.typing.Iterable[_coconut.typing.Iterable[(_coconut.typing.Tuple[T.Any, int])]], series: Series) -> Series:  #433 (line in Coconut source)
    """
    convolveWithProductPSeries' :: Num a => [[(a, Int)]] -> [a] -> [a]
    """  #436 (line in Coconut source)
    return reduce(flip(convolveWithPSeries_), terms, series)  #437 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(convolveWithProductPSeries_)  #433 (line in Coconut source)


__all__ = [  #440 (line in Coconut source)
    "Series",  #441 (line in Coconut source)
    "unitSeries",  #442 (line in Coconut source)
    "zeroSeries",  #443 (line in Coconut source)
    "constSeries",  #444 (line in Coconut source)
    "idSeries",  #445 (line in Coconut source)
    "powerTerm",  #446 (line in Coconut source)
    "addSeries",  #447 (line in Coconut source)
    "sumSeries",  #448 (line in Coconut source)
    "subSeries",  #449 (line in Coconut source)
    "negateSeries",  #450 (line in Coconut source)
    "scaleSeries",  #451 (line in Coconut source)
    "mulSeries",  #452 (line in Coconut source)
    "productOfSeries",  #453 (line in Coconut source)
    "divSeries",  #454 (line in Coconut source)
    "reciprocalSeries",  #455 (line in Coconut source)
    "integralReciprocalSeries",  #456 (line in Coconut source)
    "composeSeries",  #457 (line in Coconut source)
    "substitute",  #458 (line in Coconut source)
    "lagrangeInversion",  #459 (line in Coconut source)
    "differentiateSeries",  #460 (line in Coconut source)
    "integrateSeries",  #461 (line in Coconut source)
    "expSeries",  #462 (line in Coconut source)
    "cosSeries",  #463 (line in Coconut source)
    "sinSeries",  #464 (line in Coconut source)
    "coshSeries",  #465 (line in Coconut source)
    "sinhSeries",  #466 (line in Coconut source)
    "log1Series",  #467 (line in Coconut source)
    "dyckSeries",  #468 (line in Coconut source)
    "coinSeries",  #469 (line in Coconut source)
    "coinSeries_",  #470 (line in Coconut source)
    "convolveWithCoinSeries",  #471 (line in Coconut source)
    "convolveWithCoinSeries_",  #472 (line in Coconut source)
    "pseries",  #473 (line in Coconut source)
    "pseries_",  #474 (line in Coconut source)
    "convolveWithPSeries",  #475 (line in Coconut source)
    "convolveWithPSeries_",  #476 (line in Coconut source)
    "signedPSeries",  #477 (line in Coconut source)
    "convolveWithSignedPSeries",  #478 (line in Coconut source)
    "productPSeries",  #479 (line in Coconut source)
    "productPSeries_",  #480 (line in Coconut source)
    "convolveWithProductPSeries",  #481 (line in Coconut source)
    "convolveWithProductPSeries_"]  #482 (line in Coconut source)
