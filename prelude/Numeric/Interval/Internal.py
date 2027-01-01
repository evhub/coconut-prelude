#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xc846c518

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../prelude-source/Numeric/Interval/Internal.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Numeric.Interval.Internal: what the intervals of Numeric.Interval and
Numeric.Interval.NonEmpty share, which is nearly everything: the types only
differ in what they do when there would be nothing in an interval.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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



import math as _math  #7 (line in Coconut source)
if TYPE_CHECKING:  #8 (line in Coconut source)
    import typing as T  #8 (line in Coconut source)
else:  #8 (line in Coconut source)
    try:  #8 (line in Coconut source)
        T = _coconut.typing  #8 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #8 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #8 (line in Coconut source)

from prelude.base.num import acos  #10 (line in Coconut source)
from prelude.base.num import acosh  #10 (line in Coconut source)
from prelude.base.num import asin  #10 (line in Coconut source)
from prelude.base.num import asinh  #10 (line in Coconut source)
from prelude.base.num import atan  #10 (line in Coconut source)
from prelude.base.num import atanh  #10 (line in Coconut source)
from prelude.base.num import cos  #10 (line in Coconut source)
from prelude.base.num import cosh  #10 (line in Coconut source)
from prelude.base.num import div  #10 (line in Coconut source)
from prelude.base.num import exp  #10 (line in Coconut source)
from prelude.base.num import FloatingNumber  #10 (line in Coconut source)
from prelude.base.num import log  #10 (line in Coconut source)
from prelude.base.num import quot  #10 (line in Coconut source)
from prelude.base.num import Rational  #10 (line in Coconut source)
from prelude.base.num import signum  #10 (line in Coconut source)
from prelude.base.num import sin  #10 (line in Coconut source)
from prelude.base.num import sinh  #10 (line in Coconut source)
from prelude.base.num import tan  #10 (line in Coconut source)
from prelude.base.num import tanh  #10 (line in Coconut source)
from prelude.Control.Exception import DivideByZero  #31 (line in Coconut source)


class EmptyInterval(ArithmeticError):  #34 (line in Coconut source)
    """
    data EmptyInterval = EmptyInterval
    """  #37 (line in Coconut source)

    def __init__(self) -> None:  #39 (line in Coconut source)
        super().__init__("empty interval")  #40 (line in Coconut source)





    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #40 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #40 (line in Coconut source)

class Enclosure(FloatingNumber):  #57 (line in Coconut source)
    """
    The base class of intervals. What a function gives for an interval holds
    everything that it gives for the numbers in it.
    """  #61 (line in Coconut source)
    __slots__ = ()  #62 (line in Coconut source)

    def _ends(self) -> _coconut.typing.Optional[(_coconut.typing.Tuple[T.Any, T.Any])]:  #64 (line in Coconut source)
        """The least and the greatest number, or None if it's empty."""  #65 (line in Coconut source)
        raise NotImplementedError  #66 (line in Coconut source)


    def _between(self, low: T.Any, high: T.Any) -> T.Self:  #68 (line in Coconut source)
        """An interval of the same type between two numbers, whichever way around they are."""  #69 (line in Coconut source)
        raise NotImplementedError  #70 (line in Coconut source)


    def _nothing(self, exc: Exception) -> T.Self:  #72 (line in Coconut source)
        """An empty interval, or an exception if there isn't one."""  #73 (line in Coconut source)
        raise exc  #74 (line in Coconut source)


    def _nearest(self, x: T.Any) -> T.Self:  #76 (line in Coconut source)
        """What to give when all of an argument is outside of a function's domain, and x is the closest result."""  #77 (line in Coconut source)
        raise NotImplementedError  #78 (line in Coconut source)


    @_coconut_tco  #80 (line in Coconut source)
    def _map(self, func: _coconut.typing.Callable[[T.Any, T.Any], T.Self]) -> T.Self:  #80 (line in Coconut source)
        _coconut_where_ends_0 = self._ends()  #82 (line in Coconut source)

        if _coconut_where_ends_0 is None:  #81 (line in Coconut source)
            return self  #81 (line in Coconut source)
        return _coconut_tail_call_of(func)(*_coconut_where_ends_0)  #81 (line in Coconut source)


    @_coconut_tco  #84 (line in Coconut source)
    def _map2(  #84 (line in Coconut source)
        self,  #85 (line in Coconut source)
        func: _coconut.typing.Callable[[T.Any, T.Any, T.Any, T.Any], T.Self],  #86 (line in Coconut source)
        other: T.Any  #87 (line in Coconut source)
        ) -> T.Self:  #88 (line in Coconut source)
        _coconut_where_xs_0, _coconut_where_ys_0 = self._ends(), endsOf(other)  #90 (line in Coconut source)

        if _coconut_where_xs_0 is None:  #89 (line in Coconut source)
            return self  #89 (line in Coconut source)
        if _coconut_where_ys_0 is None:  #89 (line in Coconut source)
            return other  #89 (line in Coconut source)
        return _coconut_tail_call_of(func)(*_coconut_where_xs_0, *_coconut_where_ys_0)  #89 (line in Coconut source)


    @_coconut_tco  #92 (line in Coconut source)
    def _corners(self, op: _coconut.typing.Callable[[T.Any, T.Any], T.Any], other: T.Any) -> T.Self:  #92 (line in Coconut source)
        return _coconut_tail_call_of(self._map2)(  #93 (line in Coconut source)
            lambda a, b, c, d: self._spanning([op(a, c), op(a, d), op(b, c), op(b, d)]),  #94 (line in Coconut source)
            other)  #95 (line in Coconut source)


    @_coconut_tco  #98 (line in Coconut source)
    def _spanning(self, xs: T.List[T.Any]) -> T.Self:  #98 (line in Coconut source)
        return _coconut_tail_call_of(self._between)(min(xs), max(xs))  #98 (line in Coconut source)


    @_coconut_tco  #100 (line in Coconut source)
    def _increasing(self, func: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Self:  #100 (line in Coconut source)
        return _coconut_tail_call_of(self._map)(lambda a, b: self._between(func(a), func(b)))  #101 (line in Coconut source)

    # Num and Fractional:


    @_coconut_tco  # type: ignore  #105 (line in Coconut source)
    def __add__(self, other: T.Any) -> T.Self:  # type: ignore  #105 (line in Coconut source)
        return _coconut_tail_call_of(self._map2)(lambda a, b, c, d: self._between(a + c, b + d), other)  #106 (line in Coconut source)


    def __radd__(self, other: T.Any) -> T.Self:  #108 (line in Coconut source)
        return self + other  #108 (line in Coconut source)


    @_coconut_tco  #110 (line in Coconut source)
    def __sub__(self, other: T.Any) -> T.Self:  #110 (line in Coconut source)
        return _coconut_tail_call_of(self._map2)(lambda a, b, c, d: self._between(a - d, b - c), other)  #111 (line in Coconut source)


    def __rsub__(self, other: T.Any) -> T.Self:  #113 (line in Coconut source)
        return -self + other  #113 (line in Coconut source)

    @_coconut_tco  # type: ignore  #114 (line in Coconut source)
    def __mul__(self, other: T.Any) -> T.Self:  # type: ignore  #114 (line in Coconut source)
        return _coconut_tail_call_of(self._corners)(_times, other)  # type: ignore  #114 (line in Coconut source)

    def __rmul__(self, other: T.Any) -> T.Self:  # type: ignore  #115 (line in Coconut source)
        return self * other  # type: ignore  #115 (line in Coconut source)

    @_coconut_tco  #116 (line in Coconut source)
    def __neg__(self) -> T.Self:  #116 (line in Coconut source)
        return _coconut_tail_call_of(self._map)(lambda a, b: self._between(-b, -a))  #116 (line in Coconut source)

    @_coconut_tco  #117 (line in Coconut source)
    def __signum__(self) -> T.Self:  #117 (line in Coconut source)
        return _coconut_tail_call_of(self._increasing)(signum)  #117 (line in Coconut source)


    @_coconut_tco  #119 (line in Coconut source)
    def __abs__(self) -> T.Self:  #119 (line in Coconut source)
        return _coconut_tail_call_of(self._map)(  #120 (line in Coconut source)
            lambda a, b: self if a >= 0 else -self if b <= 0 else self._between(  #121 (line in Coconut source)
                0, max(-a, b)))  #122 (line in Coconut source)


    @_coconut_tco  #126 (line in Coconut source)
    def __truediv__(self, other: T.Any) -> T.Self:  #126 (line in Coconut source)
        ends = endsOf(other)  #127 (line in Coconut source)
        if ends is None:  #128 (line in Coconut source)
            return other  #129 (line in Coconut source)
        c, d = ends  #130 (line in Coconut source)
        if c > 0 or d < 0:  #131 (line in Coconut source)
            return _coconut_tail_call_of(self._corners)((_coconut.operator.truediv), other)  #132 (line in Coconut source)
        if c == 0 and d == 0:  #133 (line in Coconut source)
            return _coconut_tail_call_of(self._nothing)(DivideByZero("division by zero"))  #134 (line in Coconut source)
        return _coconut_tail_call_of(self._map)(lambda a, b: self._over_zero(a, b, c, d))  #135 (line in Coconut source)


    @_coconut_tco  #137 (line in Coconut source)
    def _over_zero(self, a: T.Any, b: T.Any, c: T.Any, d: T.Any) -> T.Self:  #137 (line in Coconut source)
        """a to b over c to d, which has 0 in it."""  #138 (line in Coconut source)
        if a == 0 and b == 0:  #139 (line in Coconut source)
            return self  #140 (line in Coconut source)
        if c == 0 and (b < 0 or a >= 0):  #141 (line in Coconut source)
            if b < 0:  #142 (line in Coconut source)
                return _coconut_tail_call_of(self._between)(-inf_, b / d)  #142 (line in Coconut source)
            return _coconut_tail_call_of(self._between)(a / d, inf_)  #142 (line in Coconut source)
        if d == 0 and (b < 0 or a >= 0):  #143 (line in Coconut source)
            if b < 0:  #144 (line in Coconut source)
                return _coconut_tail_call_of(self._between)(b / c, inf_)  #144 (line in Coconut source)
            return _coconut_tail_call_of(self._between)(-inf_, a / c)  #144 (line in Coconut source)
        return _coconut_tail_call_of(self._between)(-inf_, inf_)  #145 (line in Coconut source)


    def __rtruediv__(self, other: T.Any) -> T.Self:  #147 (line in Coconut source)
        return self._between(other, other) / self  #147 (line in Coconut source)


    @_coconut_tco  #149 (line in Coconut source)
    def __pow__(self, n: T.Any) -> T.Self:  #149 (line in Coconut source)
        """
        A power. As in Haskell, that of a number that isn't an int is by way of a logarithm;
        an even one of an interval with 0 in it is as narrow as it can be.
        """  #153 (line in Coconut source)
        if not (_coconut.isinstance)(n, int):  #154 (line in Coconut source)
            return _coconut_tail_call_of(exp)(log(self) * n)  #155 (line in Coconut source)
        if n < 0:  #156 (line in Coconut source)
            return 1 / self**-n  #157 (line in Coconut source)
        return _coconut_tail_call_of((abs(self) if n % 2 == 0 else self)._increasing)((_coconut_complex_partial(_coconut.operator.pow, {1: n}, 2, ())))  #158 (line in Coconut source)


    @_coconut_tco  #160 (line in Coconut source)
    def __rpow__(self, base: T.Any) -> T.Self:  #160 (line in Coconut source)
        return _coconut_tail_call_of(exp)(self * log(base))  #160 (line in Coconut source)

    # RealFrac:


    @_coconut_tco  #164 (line in Coconut source)
    def __toRational__(self) -> Rational:  #164 (line in Coconut source)
        return _coconut_tail_call_of(midpoint)(self._map(  #164 (line in Coconut source)
            lambda a, b: T.cast(T.Any, type(self))(Rational(a), Rational(b))))  #165 (line in Coconut source)


    def __float__(self) -> float:  #168 (line in Coconut source)
        return float(midpoint(self))  #168 (line in Coconut source)

    @_coconut_tco  #169 (line in Coconut source)
    def __floor__(self) -> int:  #169 (line in Coconut source)
        return _coconut_tail_call_of(_math.floor)(inf(self))  #169 (line in Coconut source)

    @_coconut_tco  #170 (line in Coconut source)
    def __ceil__(self) -> int:  #170 (line in Coconut source)
        return _coconut_tail_call_of(_math.ceil)(sup(self))  #170 (line in Coconut source)

    def __round__(self, digits: _coconut.typing.Optional[int]=None) -> T.Any:  #171 (line in Coconut source)
        return round(midpoint(self), digits)  #171 (line in Coconut source)

    @_coconut_tco  #172 (line in Coconut source)
    def __trunc__(self) -> int:  #172 (line in Coconut source)
        return _coconut_tail_call_of(_math.trunc)(midpoint(self))  #172 (line in Coconut source)

    @_coconut_tco  #173 (line in Coconut source)
    def __int__(self) -> int:  #173 (line in Coconut source)
        return _coconut_tail_call_of(_math.trunc)(midpoint(self))  #173 (line in Coconut source)

    # Floating:


    @_coconut_tco  #177 (line in Coconut source)
    def _periodic(  #177 (line in Coconut source)
        self,  #178 (line in Coconut source)
        period: float,  #179 (line in Coconut source)
        whole: T.Self,  #180 (line in Coconut source)
        slope: _coconut.typing.Callable[[float], float],  #181 (line in Coconut source)
        func: _coconut.typing.Callable[[float], float]  #182 (line in Coconut source)
        ) -> T.Self:  #183 (line in Coconut source)
        """
        A function that goes up and down between the ends of whole, once in a period, given one
        that has the sign of its slope.
        """  #187 (line in Coconut source)
        if width(self) > period:  #188 (line in Coconut source)
            return whole  #189 (line in Coconut source)
        return _coconut_tail_call_of(self._map)(  #190 (line in Coconut source)
            lambda a, b: _follow(self, whole, slope(a), slope(b), func(a), func(b)))  #191 (line in Coconut source)


    @_coconut_tco  #194 (line in Coconut source)
    def _symmetric(self, x: T.Any) -> T.Self:  #194 (line in Coconut source)
        return _coconut_tail_call_of(self._between)(-x, x)  #194 (line in Coconut source)


    @_coconut_tco  #196 (line in Coconut source)
    def __exp__(self) -> T.Self:  #196 (line in Coconut source)
        return _coconut_tail_call_of(self._increasing)(_coconut_partial(_limited, exp))  #196 (line in Coconut source)


    @_coconut_tco  #198 (line in Coconut source)
    def __log__(self) -> T.Self:  #198 (line in Coconut source)
        return _coconut_tail_call_of(self._map)(lambda a, b: (  #199 (line in Coconut source)
            self._nearest(-inf_) if b < 0 else self._between(_log(a), _log(b))))  #200 (line in Coconut source)


    @_coconut_tco  #203 (line in Coconut source)
    def __sqrt__(self) -> T.Self:  #203 (line in Coconut source)
        return _coconut_tail_call_of(self._map)(lambda a, b: (  #204 (line in Coconut source)
            self._nearest(0) if b < 0 else self._between(max(0, a)**0.5, b**0.5)))  #205 (line in Coconut source)


    @_coconut_tco  #208 (line in Coconut source)
    def __sin__(self) -> T.Self:  #208 (line in Coconut source)
        return _coconut_tail_call_of(self._periodic)(  #208 (line in Coconut source)
            2 * _math.pi, self._symmetric(1), cos, sin)  #209 (line in Coconut source)


    @_coconut_tco  #212 (line in Coconut source)
    def __cos__(self) -> T.Self:  #212 (line in Coconut source)
        return _coconut_tail_call_of(self._periodic)(  #212 (line in Coconut source)
            2 * _math.pi, self._symmetric(1), lambda x: -sin(x), cos)  #213 (line in Coconut source)


    @_coconut_tco  #216 (line in Coconut source)
    def __tan__(self) -> T.Self:  #216 (line in Coconut source)
        return _coconut_tail_call_of(self._periodic)(  #216 (line in Coconut source)
            _math.pi, self._symmetric(inf_), lambda x: 1, tan)  #217 (line in Coconut source)


    @_coconut_tco  #220 (line in Coconut source)
    def __asin__(self) -> T.Self:  #220 (line in Coconut source)
        return _coconut_tail_call_of(self._within)(-1, 1, asin)  #220 (line in Coconut source)

    @_coconut_tco  #221 (line in Coconut source)
    def __acos__(self) -> T.Self:  #221 (line in Coconut source)
        return _coconut_tail_call_of(self._within)(-1, 1, acos)  #221 (line in Coconut source)

    @_coconut_tco  #222 (line in Coconut source)
    def __atan__(self) -> T.Self:  #222 (line in Coconut source)
        return _coconut_tail_call_of(self._increasing)(atan)  #222 (line in Coconut source)

    @_coconut_tco  #223 (line in Coconut source)
    def __sinh__(self) -> T.Self:  #223 (line in Coconut source)
        return _coconut_tail_call_of(self._increasing)(_coconut_partial(_limited, sinh))  #223 (line in Coconut source)

    @_coconut_tco  #224 (line in Coconut source)
    def __cosh__(self) -> T.Self:  #224 (line in Coconut source)
        return _coconut_tail_call_of(abs(self)._increasing)(_coconut_partial(_limited, cosh))  #224 (line in Coconut source)

    @_coconut_tco  #225 (line in Coconut source)
    def __tanh__(self) -> T.Self:  #225 (line in Coconut source)
        return _coconut_tail_call_of(self._increasing)(tanh)  #225 (line in Coconut source)

    @_coconut_tco  #226 (line in Coconut source)
    def __asinh__(self) -> T.Self:  #226 (line in Coconut source)
        return _coconut_tail_call_of(self._increasing)(asinh)  #226 (line in Coconut source)

    @_coconut_tco  #227 (line in Coconut source)
    def __acosh__(self) -> T.Self:  #227 (line in Coconut source)
        return _coconut_tail_call_of(self._within)(1, inf_, acosh)  #227 (line in Coconut source)


    @_coconut_tco  #229 (line in Coconut source)
    def __atanh__(self) -> T.Self:  #229 (line in Coconut source)
        return _coconut_tail_call_of(self._within)(  #229 (line in Coconut source)
            -1, 1, lambda x: atanh(x) if abs(x) < 1 else inf_ * x)  #230 (line in Coconut source)


    @_coconut_tco  #233 (line in Coconut source)
    def _within(self, low: T.Any, high: T.Any, func: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Self:  #233 (line in Coconut source)
        """A monotonic function whose domain is from low to high."""  #234 (line in Coconut source)
        return _coconut_tail_call_of(self._map)(lambda a, b: (  #235 (line in Coconut source)
            self._nearest(func(low if b < low else high))  #236 (line in Coconut source)
            if b < low or a > high  #237 (line in Coconut source)
            else self._spanning([func(max(low, a)), func(min(high, b))])))  #238 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #235 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #235 (line in Coconut source)

inf_: float = _math.inf  #242 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #242 (line in Coconut source)


@_coconut_tco  #245 (line in Coconut source)
def endsOf(x: T.Any) -> _coconut.typing.Optional[(_coconut.typing.Tuple[T.Any, T.Any])]:  #245 (line in Coconut source)
    """The ends of an interval, or of the one that only has a number in it."""  #246 (line in Coconut source)
    if (_coconut.isinstance)(x, Enclosure):  #247 (line in Coconut source)
        return _coconut_tail_call_of(x._ends)()  #247 (line in Coconut source)
    return (x, x)  #247 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(endsOf)  #245 (line in Coconut source)


def _times(x: T.Any, y: T.Any) -> T.Any:  #250 (line in Coconut source)
    """A product, where 0 times infinity is 0, since an interval's ends are never infinity itself."""  #251 (line in Coconut source)
    return 0 if x == 0 or y == 0 else x * y  #252 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_times)  #250 (line in Coconut source)


def _limited(func: _coconut.typing.Callable[[T.Any], T.Any], x: T.Any) -> T.Any:  #255 (line in Coconut source)
    """A function whose results can be too large for a float, which are infinity in Haskell."""  #256 (line in Coconut source)
    try:  #257 (line in Coconut source)
        return func(x)  #258 (line in Coconut source)
    except OverflowError:  #259 (line in Coconut source)
        return inf_ if x > 0 else -inf_  #260 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_limited)  #255 (line in Coconut source)


@_coconut_tco  #263 (line in Coconut source)
def _log(x: T.Any) -> T.Any:  #263 (line in Coconut source)
    if x > 0:  #263 (line in Coconut source)
        return _coconut_tail_call_of(log)(x)  #263 (line in Coconut source)
    return -inf_  #263 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_log)  #263 (line in Coconut source)


@_coconut_tco  #266 (line in Coconut source)
def _follow(  #266 (line in Coconut source)
    x: T.Any,  #267 (line in Coconut source)
    whole: T.Any,  #268 (line in Coconut source)
    slope1: float,  #269 (line in Coconut source)
    slope2: float,  #270 (line in Coconut source)
    y1: float,  #271 (line in Coconut source)
    y2: float  #272 (line in Coconut source)
    ) -> T.Any:  #273 (line in Coconut source)
    """What a periodic function covers, from its slopes and values at both ends of less than a period."""  #274 (line in Coconut source)
    low, high = whole._ends()  #275 (line in Coconut source)
    if slope1 * slope2 > 0:  #276 (line in Coconut source)
        # it has either only gone one way, or turned around twice
        if (y2 - y1) * slope1 >= 0:  #278 (line in Coconut source)
            return _coconut_tail_call_of(x._between)(min(y1, y2), max(y1, y2))  #278 (line in Coconut source)
        return whole  #278 (line in Coconut source)
    if slope1 > 0:  #279 (line in Coconut source)
        return _coconut_tail_call_of(x._between)(min(y1, y2), high)  #280 (line in Coconut source)
    if slope1 < 0:  #281 (line in Coconut source)
        return _coconut_tail_call_of(x._between)(low, max(y1, y2))  #282 (line in Coconut source)
    if slope2 != 0:  #283 (line in Coconut source)
        if (y2 - y1) * slope2 > 0:  #284 (line in Coconut source)
            return _coconut_tail_call_of(x._between)(min(y1, y2), max(y1, y2))  #284 (line in Coconut source)
        return whole  #284 (line in Coconut source)
    return _coconut_tail_call_of(x._between)(min(y1, y2), max(y1, y2))  #285 (line in Coconut source)


# Functions on any interval:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_follow)  #266 (line in Coconut source)


def inf(x: T.Any) -> T.Any:  #291 (line in Coconut source)
    """
    inf :: Interval a -> a
    -- the least number in an interval, which can't be empty
    """  #295 (line in Coconut source)
    return _known_ends(x)[0]  #296 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(inf)  #291 (line in Coconut source)


def sup(x: T.Any) -> T.Any:  #299 (line in Coconut source)
    """
    sup :: Interval a -> a
    -- the greatest number in an interval, which can't be empty
    """  #303 (line in Coconut source)
    return _known_ends(x)[1]  #304 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sup)  #299 (line in Coconut source)


def _known_ends(x: T.Any) -> (_coconut.typing.Tuple[T.Any, T.Any]):  #307 (line in Coconut source)
    ends = endsOf(x)  #308 (line in Coconut source)
    if ends is None:  #309 (line in Coconut source)
        raise EmptyInterval()  #310 (line in Coconut source)
    return ends  #311 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_known_ends)  #307 (line in Coconut source)


def null(x: T.Any) -> bool:  #314 (line in Coconut source)
    """
    null :: Interval a -> Bool
    """  #317 (line in Coconut source)
    return endsOf(x) is None  #318 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(null)  #314 (line in Coconut source)


def singular(x: T.Any) -> bool:  #321 (line in Coconut source)
    """
    singular :: Ord a => Interval a -> Bool
    -- whether there's exactly one number in it
    """  #325 (line in Coconut source)
    return not null(x) and inf(x) == sup(x)  #326 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(singular)  #321 (line in Coconut source)


def width(x: T.Any) -> T.Any:  #329 (line in Coconut source)
    """
    width :: Num a => Interval a -> a
    """  #332 (line in Coconut source)
    return 0 if null(x) else sup(x) - inf(x)  #333 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(width)  #329 (line in Coconut source)


def midpoint(x: T.Any) -> T.Any:  #336 (line in Coconut source)
    """
    midpoint :: Fractional a => Interval a -> a
    """  #339 (line in Coconut source)
    return inf(x) + (sup(x) - inf(x)) / 2  #340 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(midpoint)  #336 (line in Coconut source)


def member(n: T.Any, x: T.Any) -> bool:  #343 (line in Coconut source)
    """
    member :: Ord a => a -> Interval a -> Bool
    """  #346 (line in Coconut source)
    return not null(x) and inf(x) <= n <= sup(x)  #347 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(member)  #343 (line in Coconut source)


def notMember(n: T.Any, x: T.Any) -> bool:  #350 (line in Coconut source)
    """
    notMember :: Ord a => a -> Interval a -> Bool
    """  #353 (line in Coconut source)
    return not member(n, x)  #354 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(notMember)  #350 (line in Coconut source)


@_coconut_tco  #357 (line in Coconut source)
def magnitude(x: T.Any) -> T.Any:  #357 (line in Coconut source)
    """
    magnitude :: (Num a, Ord a) => Interval a -> a
    -- the greatest absolute value
    """  #361 (line in Coconut source)
    return _coconut_tail_call_of((sup))(  #362 (line in Coconut source)
        (abs)(x))  #364 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(magnitude)  #357 (line in Coconut source)


@_coconut_tco  #369 (line in Coconut source)
def mignitude(x: T.Any) -> T.Any:  #369 (line in Coconut source)
    """
    mignitude :: (Num a, Ord a) => Interval a -> a
    -- the least absolute value
    """  #373 (line in Coconut source)
    return _coconut_tail_call_of((inf))(  #374 (line in Coconut source)
        (abs)(x))  #376 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mignitude)  #369 (line in Coconut source)


@_coconut_tco  #381 (line in Coconut source)
def distance(x: T.Any, y: T.Any) -> T.Any:  #381 (line in Coconut source)
    """
    distance :: (Num a, Ord a) => Interval a -> Interval a -> a
    -- the least one between numbers in two intervals
    """  #385 (line in Coconut source)
    return _coconut_tail_call_of(mignitude)(x - y)  #386 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(distance)  #381 (line in Coconut source)


_coconut_typevar_I_0 = _coconut.typing.TypeVar("_coconut_typevar_I_0", infer_variance=True)  #389 (line in Coconut source)

@_coconut_tco  #392 (line in Coconut source)
def bisect(x: _coconut_typevar_I_0) -> (_coconut.typing.Tuple[_coconut_typevar_I_0, _coconut_typevar_I_0]):  #389 (line in Coconut source)
    """
    bisect :: Fractional a => Interval a -> (Interval a, Interval a)
    """  #392 (line in Coconut source)
    return _coconut_tail_call_of(_halves)(x, midpoint)  #393 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bisect)  #389 (line in Coconut source)


_coconut_typevar_I_1 = _coconut.typing.TypeVar("_coconut_typevar_I_1", infer_variance=True)  #396 (line in Coconut source)

@_coconut_tco  #400 (line in Coconut source)
def bisectIntegral(x: _coconut_typevar_I_1) -> (_coconut.typing.Tuple[_coconut_typevar_I_1, _coconut_typevar_I_1]):  #396 (line in Coconut source)
    """
    bisectIntegral :: Integral a => Interval a -> (Interval a, Interval a)
    -- at an int, or into both ends if there are none between them
    """  #400 (line in Coconut source)
    if null(x) or width(x) >= 2:  #403 (line in Coconut source)
        return _coconut_tail_call_of(_halves)(x, lambda i: inf(i) + (sup(i) - inf(i)) // 2)  #402 (line in Coconut source)
    return (T.cast(T.Any, x)._between(*[inf(x),] * 2),  #405 (line in Coconut source)
            T.cast(T.Any, x)._between(*[sup(x),] * 2))  #406 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bisectIntegral)  #396 (line in Coconut source)


def _halves(x: T.Any, middle: _coconut.typing.Callable[[T.Any], T.Any]) -> (_coconut.typing.Tuple[T.Any, T.Any]):  #411 (line in Coconut source)
    if null(x):  #412 (line in Coconut source)
        return (x, x)  #413 (line in Coconut source)
    m = middle(x)  #414 (line in Coconut source)
    return (x._between(inf(x), m), x._between(m, sup(x)))  #415 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_halves)  #411 (line in Coconut source)


_coconut_typevar_I_2 = _coconut.typing.TypeVar("_coconut_typevar_I_2", infer_variance=True)  #418 (line in Coconut source)

def hull(x: _coconut_typevar_I_2, y: _coconut_typevar_I_2) -> _coconut_typevar_I_2:  #418 (line in Coconut source)
    """
    hull :: Ord a => Interval a -> Interval a -> Interval a
    -- the smallest interval with all of both
    """  #422 (line in Coconut source)
    return y if null(x) else x if null(y) else (  #423 (line in Coconut source)
        T.cast(T.Any, x)._between(min(inf(x), inf(y)), max(sup(x), sup(y))))  #424 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hull)  #418 (line in Coconut source)


_coconut_typevar_I_3 = _coconut.typing.TypeVar("_coconut_typevar_I_3", infer_variance=True)  #428 (line in Coconut source)

def inflate(n: T.Any, x: _coconut_typevar_I_3) -> _coconut_typevar_I_3:  #428 (line in Coconut source)
    """
    inflate :: (Num a, Ord a) => a -> Interval a -> Interval a
    -- with n added at both ends
    """  #432 (line in Coconut source)
    return T.cast(T.Any, x)._map(lambda a, b: T.cast(T.Any, x)._between(a - abs(n), b + abs(n)))  #433 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(inflate)  #428 (line in Coconut source)


_coconut_typevar_I_4 = _coconut.typing.TypeVar("_coconut_typevar_I_4", infer_variance=True)  #436 (line in Coconut source)

def scale(n: T.Any, x: _coconut_typevar_I_4) -> _coconut_typevar_I_4:  #436 (line in Coconut source)
    """
    scale :: (Fractional a, Ord a) => a -> Interval a -> Interval a
    -- n times as wide, with the same midpoint
    """  #440 (line in Coconut source)
    _coconut_where_middle_0 = x if null(x) else midpoint(x)  #442 (line in Coconut source)
    _coconut_where_half_0 = n * width(x) / 2  #443 (line in Coconut source)


    return x if null(x) else T.cast(T.Any, x)._between(_coconut_where_middle_0 - _coconut_where_half_0, _coconut_where_middle_0 + _coconut_where_half_0)  #441 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(scale)  #436 (line in Coconut source)


def contains(x: T.Any, y: T.Any) -> bool:  #446 (line in Coconut source)
    """
    contains :: Ord a => Interval a -> Interval a -> Bool
    -- whether all of the second is in the first
    """  #450 (line in Coconut source)
    return null(y) or not null(x) and inf(x) <= inf(y) and sup(y) <= sup(x)  #451 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(contains)  #446 (line in Coconut source)


@_coconut_tco  #454 (line in Coconut source)
def isSubsetOf(x: T.Any, y: T.Any) -> bool:  #454 (line in Coconut source)
    """
    isSubsetOf :: Ord a => Interval a -> Interval a -> Bool
    """  #457 (line in Coconut source)
    return _coconut_tail_call_of(contains)(y, x)  #458 (line in Coconut source)


# Comparisons that hold for all of the numbers in two intervals:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isSubsetOf)  #454 (line in Coconut source)


@_coconut_tco  #464 (line in Coconut source)
def _for_all(test: _coconut.typing.Callable[[T.Any, T.Any, T.Any, T.Any], bool], x: T.Any, y: T.Any) -> bool:  #464 (line in Coconut source)
    if TYPE_CHECKING:  #465 (line in Coconut source)
        return null(x) or null(y) or test(inf(x), sup(x), inf(y), sup(y))  #465 (line in Coconut source)
    else:  #465 (line in Coconut source)
        _coconut_tail_operand_0 = null(x)  #465 (line in Coconut source)
        if _coconut_tail_operand_0:  #465 (line in Coconut source)
            return _coconut_tail_operand_0  #465 (line in Coconut source)
        _coconut_tail_operand_0 = null(y)  #465 (line in Coconut source)
        if _coconut_tail_operand_0:  #465 (line in Coconut source)
            return _coconut_tail_operand_0  #465 (line in Coconut source)
        return _coconut_tail_call_of(test)(inf(x), sup(x), inf(y), sup(y))  #465 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_for_all)  #464 (line in Coconut source)


@_coconut_tco  #468 (line in Coconut source)
def _for_some(test: _coconut.typing.Callable[[T.Any, T.Any, T.Any, T.Any], bool], x: T.Any, y: T.Any) -> bool:  #468 (line in Coconut source)
    if null(x):  #469 (line in Coconut source)
        return False  #469 (line in Coconut source)
    if null(y):  #469 (line in Coconut source)
        return False  #469 (line in Coconut source)
    return _coconut_tail_call_of(test)(inf(x), sup(x), inf(y), sup(y))  #469 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_for_some)  #468 (line in Coconut source)


_coconut_op_U3c_U21 = _coconut_lambda_partial(_for_all, lambda a, b, c, d: b < c)  #472 (line in Coconut source)
_coconut_op_U3c_U3d_U21 = _coconut_lambda_partial(_for_all, lambda a, b, c, d: b <= c)  #473 (line in Coconut source)
_coconut_op_U3d_U3d_U21 = _coconut_lambda_partial(_for_all, lambda a, b, c, d: b == c and a == d)  #474 (line in Coconut source)
_coconut_op_U2f_U3d_U21 = _coconut_lambda_partial(_for_all, lambda a, b, c, d: b < c or a > d)  #475 (line in Coconut source)
_coconut_op_U3e_U3d_U21 = _coconut_lambda_partial(_for_all, lambda a, b, c, d: a >= d)  #476 (line in Coconut source)
_coconut_op_U3e_U21 = _coconut_lambda_partial(_for_all, lambda a, b, c, d: a > d)  #477 (line in Coconut source)

# … and for some of them:

_coconut_op_U3c_U3f = _coconut_lambda_partial(_for_some, lambda a, b, c, d: a < d)  #481 (line in Coconut source)
_coconut_op_U3c_U3d_U3f = _coconut_lambda_partial(_for_some, lambda a, b, c, d: a <= d)  #482 (line in Coconut source)
_coconut_op_U3d_U3d_U3f = _coconut_lambda_partial(_for_some, lambda a, b, c, d: a <= d and b >= c)  #483 (line in Coconut source)
_coconut_op_U2f_U3d_U3f = _coconut_lambda_partial(_for_some, lambda a, b, c, d: a != d or b != c)  #484 (line in Coconut source)
_coconut_op_U3e_U3d_U3f = _coconut_lambda_partial(_for_some, lambda a, b, c, d: b >= c)  #485 (line in Coconut source)
_coconut_op_U3e_U3f = _coconut_lambda_partial(_for_some, lambda a, b, c, d: b > c)  #486 (line in Coconut source)


@_coconut_tco  #489 (line in Coconut source)
def certainly(op: _coconut.typing.Callable[[T.Any, T.Any], bool], x: T.Any, y: T.Any) -> bool:  #489 (line in Coconut source)
    """
    certainly :: Ord a => (forall b. Ord b => b -> b -> Bool) -> Interval a -> Interval a -> Bool
    -- whether a comparison such as (<) holds for every number in one interval and every
    -- number in another
    """  #494 (line in Coconut source)
    _coconut_case_match_to_0 = (op(0, 1), op(0, 0), op(1, 0))  #495 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #496 (line in Coconut source)
    if not TYPE_CHECKING:  #496 (line in Coconut source)
        _coconut_case_fact_0 = _coconut.len(_coconut_case_match_to_0) if (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0)) else -1  #496 (line in Coconut source)
    if TYPE_CHECKING or _coconut_case_fact_0 == 3:  #496 (line in Coconut source)
        if TYPE_CHECKING:  #496 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #496 (line in Coconut source)
            _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #496 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 3) and (_coconut_case_match_to_0[0] is True) and (_coconut_case_match_to_0[1] is True) and (_coconut_case_match_to_0[2] is True):  #496 (line in Coconut source)
            _coconut_case_match_check_0 = True  #496 (line in Coconut source)
        if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #496 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (True, True, True)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #496 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #496 (line in Coconut source)
        return True  #496 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #497 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 3:  #497 (line in Coconut source)
            if TYPE_CHECKING:  #497 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #497 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #497 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 3) and (_coconut_case_match_to_0[0] is True) and (_coconut_case_match_to_0[1] is True) and (_coconut_case_match_to_0[2] is False):  #497 (line in Coconut source)
                _coconut_case_match_check_0 = True  #497 (line in Coconut source)
            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #497 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (True, True, False)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #497 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #497 (line in Coconut source)
            return _coconut_tail_call_of((_coconut_op_U3c_U3d_U21))(x, y)  #497 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #498 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 3:  #498 (line in Coconut source)
            if TYPE_CHECKING:  #498 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #498 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #498 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 3) and (_coconut_case_match_to_0[0] is True) and (_coconut_case_match_to_0[1] is False) and (_coconut_case_match_to_0[2] is True):  #498 (line in Coconut source)
                _coconut_case_match_check_0 = True  #498 (line in Coconut source)
            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #498 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (True, False, True)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #498 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #498 (line in Coconut source)
            return _coconut_tail_call_of((_coconut_op_U2f_U3d_U21))(x, y)  #498 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #499 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 3:  #499 (line in Coconut source)
            if TYPE_CHECKING:  #499 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #499 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #499 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 3) and (_coconut_case_match_to_0[0] is True) and (_coconut_case_match_to_0[1] is False) and (_coconut_case_match_to_0[2] is False):  #499 (line in Coconut source)
                _coconut_case_match_check_0 = True  #499 (line in Coconut source)
            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #499 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (True, False, False)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #499 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #499 (line in Coconut source)
            return _coconut_tail_call_of((_coconut_op_U3c_U21))(x, y)  #499 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #500 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 3:  #500 (line in Coconut source)
            if TYPE_CHECKING:  #500 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #500 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #500 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 3) and (_coconut_case_match_to_0[0] is False) and (_coconut_case_match_to_0[1] is True) and (_coconut_case_match_to_0[2] is True):  #500 (line in Coconut source)
                _coconut_case_match_check_0 = True  #500 (line in Coconut source)
            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #500 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (False, True, True)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #500 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #500 (line in Coconut source)
            return _coconut_tail_call_of((_coconut_op_U3e_U3d_U21))(x, y)  #500 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #501 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 3:  #501 (line in Coconut source)
            if TYPE_CHECKING:  #501 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #501 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #501 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 3) and (_coconut_case_match_to_0[0] is False) and (_coconut_case_match_to_0[1] is True) and (_coconut_case_match_to_0[2] is False):  #501 (line in Coconut source)
                _coconut_case_match_check_0 = True  #501 (line in Coconut source)
            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #501 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (False, True, False)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #501 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #501 (line in Coconut source)
            return _coconut_tail_call_of((_coconut_op_U3d_U3d_U21))(x, y)  #501 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #502 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 3:  #502 (line in Coconut source)
            if TYPE_CHECKING:  #502 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #502 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #502 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 3) and (_coconut_case_match_to_0[0] is False) and (_coconut_case_match_to_0[1] is False) and (_coconut_case_match_to_0[2] is True):  #502 (line in Coconut source)
                _coconut_case_match_check_0 = True  #502 (line in Coconut source)
            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #502 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (False, False, True)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #502 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #502 (line in Coconut source)
            return _coconut_tail_call_of((_coconut_op_U3e_U21))(x, y)  #502 (line in Coconut source)
    return False  #503 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(certainly)  #489 (line in Coconut source)


@_coconut_tco  #506 (line in Coconut source)
def possibly(op: _coconut.typing.Callable[[T.Any, T.Any], bool], x: T.Any, y: T.Any) -> bool:  #506 (line in Coconut source)
    """
    possibly :: Ord a => (forall b. Ord b => b -> b -> Bool) -> Interval a -> Interval a -> Bool
    -- whether a comparison holds for some number in one interval and some number in another
    """  #510 (line in Coconut source)
    _coconut_case_match_to_1 = (op(0, 1), op(0, 0), op(1, 0))  #511 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #512 (line in Coconut source)
    if not TYPE_CHECKING:  #512 (line in Coconut source)
        _coconut_case_fact_1 = _coconut.len(_coconut_case_match_to_1) if (_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_1, "ndim", 1) != 0)) else -1  #512 (line in Coconut source)
    if TYPE_CHECKING or _coconut_case_fact_1 == 3:  #512 (line in Coconut source)
        if TYPE_CHECKING:  #512 (line in Coconut source)
            _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #512 (line in Coconut source)
            _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_1,)))  #512 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_1) == 3) and (_coconut_case_match_to_1[0] is True) and (_coconut_case_match_to_1[1] is True) and (_coconut_case_match_to_1[2] is True):  #512 (line in Coconut source)
            _coconut_case_match_check_1 = True  #512 (line in Coconut source)
        if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_1, _coconut.str_like_types)):  #512 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (True, True, True)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #512 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #512 (line in Coconut source)
        return True  #512 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #513 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_1 == 3:  #513 (line in Coconut source)
            if TYPE_CHECKING:  #513 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #513 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_1,)))  #513 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_1) == 3) and (_coconut_case_match_to_1[0] is True) and (_coconut_case_match_to_1[1] is True) and (_coconut_case_match_to_1[2] is False):  #513 (line in Coconut source)
                _coconut_case_match_check_1 = True  #513 (line in Coconut source)
            if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_1, _coconut.str_like_types)):  #513 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (True, True, False)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #513 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #513 (line in Coconut source)
            return _coconut_tail_call_of((_coconut_op_U3c_U3d_U3f))(x, y)  #513 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #514 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_1 == 3:  #514 (line in Coconut source)
            if TYPE_CHECKING:  #514 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #514 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_1,)))  #514 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_1) == 3) and (_coconut_case_match_to_1[0] is True) and (_coconut_case_match_to_1[1] is False) and (_coconut_case_match_to_1[2] is True):  #514 (line in Coconut source)
                _coconut_case_match_check_1 = True  #514 (line in Coconut source)
            if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_1, _coconut.str_like_types)):  #514 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (True, False, True)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #514 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #514 (line in Coconut source)
            return _coconut_tail_call_of((_coconut_op_U2f_U3d_U3f))(x, y)  #514 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #515 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_1 == 3:  #515 (line in Coconut source)
            if TYPE_CHECKING:  #515 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #515 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_1,)))  #515 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_1) == 3) and (_coconut_case_match_to_1[0] is True) and (_coconut_case_match_to_1[1] is False) and (_coconut_case_match_to_1[2] is False):  #515 (line in Coconut source)
                _coconut_case_match_check_1 = True  #515 (line in Coconut source)
            if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_1, _coconut.str_like_types)):  #515 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (True, False, False)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #515 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #515 (line in Coconut source)
            return _coconut_tail_call_of((_coconut_op_U3c_U3f))(x, y)  #515 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #516 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_1 == 3:  #516 (line in Coconut source)
            if TYPE_CHECKING:  #516 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #516 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_1,)))  #516 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_1) == 3) and (_coconut_case_match_to_1[0] is False) and (_coconut_case_match_to_1[1] is True) and (_coconut_case_match_to_1[2] is True):  #516 (line in Coconut source)
                _coconut_case_match_check_1 = True  #516 (line in Coconut source)
            if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_1, _coconut.str_like_types)):  #516 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (False, True, True)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #516 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #516 (line in Coconut source)
            return _coconut_tail_call_of((_coconut_op_U3e_U3d_U3f))(x, y)  #516 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #517 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_1 == 3:  #517 (line in Coconut source)
            if TYPE_CHECKING:  #517 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #517 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_1,)))  #517 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_1) == 3) and (_coconut_case_match_to_1[0] is False) and (_coconut_case_match_to_1[1] is True) and (_coconut_case_match_to_1[2] is False):  #517 (line in Coconut source)
                _coconut_case_match_check_1 = True  #517 (line in Coconut source)
            if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_1, _coconut.str_like_types)):  #517 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (False, True, False)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #517 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #517 (line in Coconut source)
            return _coconut_tail_call_of((_coconut_op_U3d_U3d_U3f))(x, y)  #517 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #518 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_1 == 3:  #518 (line in Coconut source)
            if TYPE_CHECKING:  #518 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #518 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_1,)))  #518 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_1) == 3) and (_coconut_case_match_to_1[0] is False) and (_coconut_case_match_to_1[1] is False) and (_coconut_case_match_to_1[2] is True):  #518 (line in Coconut source)
                _coconut_case_match_check_1 = True  #518 (line in Coconut source)
            if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_1, _coconut.str_like_types)):  #518 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (False, False, True)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #518 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #518 (line in Coconut source)
            return _coconut_tail_call_of((_coconut_op_U3e_U3f))(x, y)  #518 (line in Coconut source)
    return False  #519 (line in Coconut source)


# Division of ints:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(possibly)  #506 (line in Coconut source)


_coconut_typevar_I_5 = _coconut.typing.TypeVar("_coconut_typevar_I_5", infer_variance=True)  #525 (line in Coconut source)

def _divided(  #525 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any, T.Any, T.Any, T.Any], (_coconut.typing.Tuple[T.Any, T.Any])],  #526 (line in Coconut source)
    x: _coconut_typevar_I_5,  #527 (line in Coconut source)
    y: T.Any) -> _coconut_typevar_I_5:  #528 (line in Coconut source)
    return T.cast(T.Any, x)._map2(  #530 (line in Coconut source)
        lambda a, b, c, d: T.cast(T.Any, x)._between(*_checked(func, a, b, c, d)), y)  #531 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_divided)  #525 (line in Coconut source)


@_coconut_tco  #535 (line in Coconut source)
def _checked(func: _coconut.typing.Callable[..., (_coconut.typing.Tuple[T.Any, T.Any])], *ends: T.Any) -> (_coconut.typing.Tuple[T.Any, T.Any]):  #535 (line in Coconut source)
    if ends[2] <= 0 <= ends[3]:  #536 (line in Coconut source)
        raise DivideByZero("divide by zero")  #537 (line in Coconut source)
    return _coconut_tail_call_of(func)(*ends)  #538 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_checked)  #535 (line in Coconut source)


_coconut_typevar_I_6 = _coconut.typing.TypeVar("_coconut_typevar_I_6", infer_variance=True)  #541 (line in Coconut source)

@_coconut_tco  #545 (line in Coconut source)
def iquot(x: _coconut_typevar_I_6, y: T.Any) -> _coconut_typevar_I_6:  #541 (line in Coconut source)
    """
    iquot :: Integral a => Interval a -> Interval a -> Interval a
    -- like Haskell's quot, which rounds towards 0
    """  #545 (line in Coconut source)
    return _coconut_tail_call_of(_divided)(_quotients, x, y)  #546 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(iquot)  #541 (line in Coconut source)


def _quotients(a: int, b: int, c: int, d: int) -> (_coconut.typing.Tuple[int, int]):  #549 (line in Coconut source)
    _coconut_where_found_0 = [quot(m, n) for m in (a, b) for n in (c, d)]  #551 (line in Coconut source)


    return (min(_coconut_where_found_0), max(_coconut_where_found_0))  #550 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_quotients)  #549 (line in Coconut source)


_coconut_typevar_I_7 = _coconut.typing.TypeVar("_coconut_typevar_I_7", infer_variance=True)  #554 (line in Coconut source)

@_coconut_tco  #558 (line in Coconut source)
def irem(x: _coconut_typevar_I_7, y: T.Any) -> _coconut_typevar_I_7:  #554 (line in Coconut source)
    """
    irem :: Integral a => Interval a -> Interval a -> Interval a
    -- like Haskell's rem, whose sign is that of the first number
    """  #558 (line in Coconut source)
    return _coconut_tail_call_of(_divided)(_remainders, x, y)  #559 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(irem)  #554 (line in Coconut source)


def _remainders(a: int, b: int, c: int, d: int) -> (_coconut.typing.Tuple[int, int]):  #562 (line in Coconut source)
    _coconut_where_most_0 = max(abs(c), abs(d)) - 1  #564 (line in Coconut source)


    return (min(0, signum(a) * _coconut_where_most_0), max(0, signum(b) * _coconut_where_most_0))  #563 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_remainders)  #562 (line in Coconut source)


_coconut_typevar_I_8 = _coconut.typing.TypeVar("_coconut_typevar_I_8", infer_variance=True)  #567 (line in Coconut source)

@_coconut_tco  #571 (line in Coconut source)
def idiv(x: _coconut_typevar_I_8, y: T.Any) -> _coconut_typevar_I_8:  #567 (line in Coconut source)
    """
    idiv :: Integral a => Interval a -> Interval a -> Interval a
    -- like Haskell's div and Python's //
    """  #571 (line in Coconut source)
    return _coconut_tail_call_of(_divided)(_floors, x, y)  #572 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(idiv)  #567 (line in Coconut source)


def _floors(a: int, b: int, c: int, d: int) -> (_coconut.typing.Tuple[int, int]):  #575 (line in Coconut source)
    _coconut_where_found_1 = [div(m, n) for m in (a, b) for n in (c, d)]  #577 (line in Coconut source)


    return (min(_coconut_where_found_1), max(_coconut_where_found_1))  #576 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_floors)  #575 (line in Coconut source)


_coconut_typevar_I_9 = _coconut.typing.TypeVar("_coconut_typevar_I_9", infer_variance=True)  #580 (line in Coconut source)

@_coconut_tco  #584 (line in Coconut source)
def imod(x: _coconut_typevar_I_9, y: T.Any) -> _coconut_typevar_I_9:  #580 (line in Coconut source)
    """
    imod :: Integral a => Interval a -> Interval a -> Interval a
    -- like Haskell's mod and Python's %, whose sign is that of the second number
    """  #584 (line in Coconut source)
    return _coconut_tail_call_of(_divided)(lambda _, _b, c, d: (min(c + 1, 0), max(0, d - 1)), x, y)  #585 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(imod)  #580 (line in Coconut source)


__all__ = ["_coconut_op_U3c_U21", "_coconut_op_U3c_U3d_U21", "_coconut_op_U3d_U3d_U21", "_coconut_op_U2f_U3d_U21", "_coconut_op_U3e_U3d_U21", "_coconut_op_U3e_U21", "_coconut_op_U3c_U3f", "_coconut_op_U3c_U3d_U3f", "_coconut_op_U3d_U3d_U3f", "_coconut_op_U2f_U3d_U3f", "_coconut_op_U3e_U3d_U3f", "_coconut_op_U3e_U3f",  #588 (line in Coconut source)
    "EmptyInterval",  #601 (line in Coconut source)
    "Enclosure",  #602 (line in Coconut source)
    "inf",  #603 (line in Coconut source)
    "sup",  #604 (line in Coconut source)
    "null",  #605 (line in Coconut source)
    "singular",  #606 (line in Coconut source)
    "width",  #607 (line in Coconut source)
    "midpoint",  #608 (line in Coconut source)
    "member",  #609 (line in Coconut source)
    "notMember",  #610 (line in Coconut source)
    "magnitude",  #611 (line in Coconut source)
    "mignitude",  #612 (line in Coconut source)
    "distance",  #613 (line in Coconut source)
    "bisect",  #614 (line in Coconut source)
    "bisectIntegral",  #615 (line in Coconut source)
    "hull",  #616 (line in Coconut source)
    "inflate",  #617 (line in Coconut source)
    "scale",  #618 (line in Coconut source)
    "contains",  #619 (line in Coconut source)
    "isSubsetOf",  #620 (line in Coconut source)
    "certainly",  #621 (line in Coconut source)
    "possibly",  #622 (line in Coconut source)
    "iquot",  #623 (line in Coconut source)
    "irem",  #624 (line in Coconut source)
    "idiv",  #625 (line in Coconut source)
    "imod"]  #626 (line in Coconut source)
