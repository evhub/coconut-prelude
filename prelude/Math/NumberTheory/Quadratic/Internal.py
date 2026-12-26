#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x76982ace

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../../prelude-source/Math/NumberTheory/Quadratic/Internal.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
What GaussianIntegers and EisensteinIntegers share: arithmetic, division with the nearest
quotient, and factoring by way of the norm.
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)
from heapq import merge as _merge  #7 (line in Coconut source)

from prelude.base.num import quotRem as _quotRem  #9 (line in Coconut source)
from prelude.base.num import signum  #9 (line in Coconut source)
from prelude.base.types import Just  #10 (line in Coconut source)
from prelude.base.types import Maybe  #10 (line in Coconut source)
from prelude.base.types import nothing  #10 (line in Coconut source)
from prelude.Math.NumberTheory.Primes.Internal import primes_from  #11 (line in Coconut source)
from prelude.Math.NumberTheory.Primes.Types import factorise  #12 (line in Coconut source)
from prelude.Math.NumberTheory.Primes.Types import isPrime  #12 (line in Coconut source)
from prelude.Math.NumberTheory.Primes.Types import Prime  #12 (line in Coconut source)


class QuadraticInteger():  #15 (line in Coconut source)
    """
    The base class of a data type with two ints, a + b * w for some w. Its parts are what a type
    defines: _times, conjugate, norm, abs and signum together (_absSignum), and how the primes of
    the ordinary ints factor.
    """  #20 (line in Coconut source)
    __slots__ = ()  #21 (line in Coconut source)

    if T.TYPE_CHECKING:  #23 (line in Coconut source)
        def __init__(self, a: int, b: int) -> None:  #24 (line in Coconut source)
            ...  #24 (line in Coconut source)


        def __iter__(self) -> T.Iterator[int]:  #26 (line in Coconut source)
            ...  #26 (line in Coconut source)

    #: how w is shown

    _symbol: str  #29 (line in Coconut source)

    #: the ordinary prime that's (almost) a square, and the prime that it's the square of
    _ramified: int  #32 (line in Coconut source)

    def _times(self, other: T.Any) -> T.Any:  #34 (line in Coconut source)
        return NotImplemented  #34 (line in Coconut source)


    def _absSignum(self) -> (_coconut.typing.Tuple[T.Any, T.Any]):  #36 (line in Coconut source)
        return NotImplemented  #36 (line in Coconut source)


    def conjugate(self) -> T.Self:  #38 (line in Coconut source)
        return NotImplemented  #38 (line in Coconut source)


    def norm(self) -> int:  #40 (line in Coconut source)
        return NotImplemented  #40 (line in Coconut source)


    def _root(self) -> T.Any:  #42 (line in Coconut source)
        """The prime that divides _ramified."""  #43 (line in Coconut source)
        return NotImplemented  #44 (line in Coconut source)


    def _stays_prime(self, p: int) -> bool:  #46 (line in Coconut source)
        """Whether an ordinary prime is one here too."""  #47 (line in Coconut source)
        return NotImplemented  #48 (line in Coconut source)


    def _above(self, p: int) -> _coconut.typing.Sequence[T.Any]:  #50 (line in Coconut source)
        """The two primes whose product is an ordinary prime that isn't one here."""  #51 (line in Coconut source)
        return NotImplemented  #52 (line in Coconut source)


    @_coconut_tco  #54 (line in Coconut source)
    def _of(self, other: T.Any) -> T.Any:  #54 (line in Coconut source)
        if type(other) is type(self):  #55 (line in Coconut source)
            return other  #55 (line in Coconut source)
        if (isinstance)(other, int):  #56 (line in Coconut source)
            return _coconut_tail_call_of(type(self))(other, 0)  #56 (line in Coconut source)
        return NotImplemented  #57 (line in Coconut source)


    @_coconut_tco  #60 (line in Coconut source)
    def _with(self, func: _coconut.typing.Callable[[T.Any], T.Any], other: T.Any) -> T.Any:  #60 (line in Coconut source)
        _coconut_where_y_0 = self._of(other)  #63 (line in Coconut source)

        if _coconut_where_y_0 is NotImplemented:  #61 (line in Coconut source)
            return NotImplemented  #61 (line in Coconut source)
        return _coconut_tail_call_of(func)(_coconut_where_y_0)  #61 (line in Coconut source)


    @_coconut_tco  #65 (line in Coconut source)
    def _each(self, func: _coconut.typing.Callable[[int], int]) -> T.Self:  #65 (line in Coconut source)
        return _coconut_tail_call_of(type(self))(*map(func, self))  #65 (line in Coconut source)


    @_coconut_tco  #67 (line in Coconut source)
    def _equals(self, other: T.Any) -> bool:  #67 (line in Coconut source)
        return _coconut_tail_call_of(self._with)(  #67 (line in Coconut source)
            lambda y: tuple(self) == tuple(y), other)  #68 (line in Coconut source)


    def _hash(self) -> int:  #71 (line in Coconut source)
        # (an int is equal to itself here, so it has the same hash)
        _coconut_where_a_0, _coconut_where_b_0 = self  #74 (line in Coconut source)

        return hash(_coconut_where_a_0) if _coconut_where_b_0 == 0 else hash((_coconut_where_a_0, _coconut_where_b_0))  #73 (line in Coconut source)


    @_coconut_tco  #76 (line in Coconut source)
    def __add__(self, other: T.Any) -> T.Self:  #76 (line in Coconut source)
        return _coconut_tail_call_of(self._with)(  #76 (line in Coconut source)
            lambda y: type(self)(*map((_coconut.operator.add), self, y)), other)  #77 (line in Coconut source)


    def __radd__(self, other: T.Any) -> T.Self:  #80 (line in Coconut source)
        return self + other  #80 (line in Coconut source)


    @_coconut_tco  #82 (line in Coconut source)
    def __sub__(self, other: T.Any) -> T.Self:  #82 (line in Coconut source)
        return _coconut_tail_call_of(self._with)(lambda y: self + -y, other)  #82 (line in Coconut source)


    def __rsub__(self, other: T.Any) -> T.Self:  #84 (line in Coconut source)
        return -self + other  #84 (line in Coconut source)


    @_coconut_tco  #86 (line in Coconut source)
    def __mul__(self, other: T.Any) -> T.Self:  #86 (line in Coconut source)
        return _coconut_tail_call_of(self._with)(self._times, other)  #86 (line in Coconut source)


    def __rmul__(self, other: T.Any) -> T.Self:  #88 (line in Coconut source)
        return self * other  #88 (line in Coconut source)


    @_coconut_tco  #90 (line in Coconut source)
    def __pow__(self, n: int) -> T.Self:  #90 (line in Coconut source)
        if n < 0:  #91 (line in Coconut source)
            raise ValueError("Negative exponent")  #92 (line in Coconut source)
        if n == 0:  #93 (line in Coconut source)
            return _coconut_tail_call_of(type(self))(1, 0)  #94 (line in Coconut source)
        half = self**(n // 2)  #95 (line in Coconut source)
        return half * half * self if n % 2 else half * half  #96 (line in Coconut source)


    @_coconut_tco  #98 (line in Coconut source)
    def __neg__(self) -> T.Self:  #98 (line in Coconut source)
        return _coconut_tail_call_of(self._each)((_coconut_minus))  #98 (line in Coconut source)


    def __pos__(self) -> T.Self:  #100 (line in Coconut source)
        return self  #100 (line in Coconut source)


    def __bool__(self) -> bool:  #102 (line in Coconut source)
        return any(self)  #102 (line in Coconut source)


    def __abs__(self) -> T.Self:  #104 (line in Coconut source)
        return self._absSignum()[0]  #104 (line in Coconut source)


    def __signum__(self) -> T.Self:  #106 (line in Coconut source)
        return self._absSignum()[1]  #106 (line in Coconut source)


    def __mod__(self, other: T.Any) -> T.Self:  #108 (line in Coconut source)
        return self.__quotRem__(self._of(other))[1]  #108 (line in Coconut source)


    def __floordiv__(self, other: T.Any) -> T.Self:  #110 (line in Coconut source)
        return self.__quotRem__(self._of(other))[0]  #110 (line in Coconut source)


    def __showsPrec__(self, d: int) -> _coconut.typing.Callable[[str], str]:  #112 (line in Coconut source)
        # (Haskell's never has parentheses, whatever it's in)
        _coconut_where_a_1, _coconut_where_b_1 = self  #115 (line in Coconut source)
        _coconut_where_part_0 = self._symbol if abs(_coconut_where_b_1) == 1 else f"{abs(_coconut_where_b_1)}*{self._symbol}"  #116 (line in Coconut source)
        _coconut_where_shown_0 = (  #117 (line in Coconut source)
            str(_coconut_where_a_1) if _coconut_where_b_1 == 0  #118 (line in Coconut source)
            else ("" if _coconut_where_b_1 > 0 else "-") + _coconut_where_part_0 if _coconut_where_a_1 == 0  #119 (line in Coconut source)
            else str(_coconut_where_a_1) + ("+" if _coconut_where_b_1 > 0 else "-") + _coconut_where_part_0)  #120 (line in Coconut source)

        # Semiring, Ring, GcdDomain, and Euclidean:

        return lambda rest: _coconut_where_shown_0 + rest  #114 (line in Coconut source)


    def __plus__(self, other: T.Any) -> T.Self:  #125 (line in Coconut source)
        return self + other  #125 (line in Coconut source)


    def __times__(self, other: T.Any) -> T.Self:  #127 (line in Coconut source)
        return self * other  #127 (line in Coconut source)


    def __negate__(self) -> T.Self:  #129 (line in Coconut source)
        return -self  #129 (line in Coconut source)


    @_coconut_tco  #131 (line in Coconut source)
    def __fromNatural__(self, n: int) -> T.Self:  #131 (line in Coconut source)
        return _coconut_tail_call_of(type(self))(n, 0)  #131 (line in Coconut source)


    @_coconut_tco  #133 (line in Coconut source)
    def __degree__(self) -> int:  #133 (line in Coconut source)
        return _coconut_tail_call_of(self.norm)()  #133 (line in Coconut source)


    @_coconut_tco  #135 (line in Coconut source)
    def __quotRem__(self, other: T.Any) -> (_coconut.typing.Tuple[T.Self, T.Self]):  #135 (line in Coconut source)
        """With the nearest quotient, so that the remainder's norm is less than the other's."""  #136 (line in Coconut source)
        y = self._of(other)  #137 (line in Coconut source)
        c, d = y  #138 (line in Coconut source)
        if d == 0:  #139 (line in Coconut source)
            return _coconut_tail_call_of(self._over)(c)  #140 (line in Coconut source)
        q = (self * y.conjugate())._over(y.norm())[0]  #141 (line in Coconut source)
        return q, self - q * y  #142 (line in Coconut source)


    def _over(self, c: int) -> (_coconut.typing.Tuple[T.Self, T.Self]):  #144 (line in Coconut source)
        if c == 0:  #145 (line in Coconut source)
            raise ZeroDivisionError("divide by zero")  #146 (line in Coconut source)
        half = abs(c) // 2 if abs(c) > 1 else 0  #147 (line in Coconut source)
        parts = [(_quotRem(x + signum(x) * half, c), signum(x) * half) for x in self]  #148 (line in Coconut source)
        return (  #149 (line in Coconut source)
            type(self)(*[q for (q, _), _ in parts]),  #150 (line in Coconut source)
            type(self)(*[r - bump for (_, r), bump in parts]))  #151 (line in Coconut source)

    # UniqueFactorisation:


    @_coconut_tco  #156 (line in Coconut source)
    def __isPrime__(self) -> Maybe[Prime[T.Self]]:  #156 (line in Coconut source)
        n = self.norm()  #157 (line in Coconut source)
        inert = (  #158 (line in Coconut source)
            (list)(  #161 (line in Coconut source)
            (filter)(None,  #160 (line in Coconut source)
            [abs(x) for x in abs(self)])))  #159 (line in Coconut source)
        prime = (  #163 (line in Coconut source)
            (isinstance)(isPrime(n), Just)  #164 (line in Coconut source)
            or not self._stays_prime(n)  #165 (line in Coconut source)
            and len(inert) == 1  #166 (line in Coconut source)
            and self._stays_prime(inert[0])  #167 (line in Coconut source)
            and (isinstance)(isPrime(inert[0]), Just))  #168 (line in Coconut source)
        if prime:  #170 (line in Coconut source)
            return _coconut_tail_call_of(Just)(Prime(self))  #170 (line in Coconut source)
        return nothing  #170 (line in Coconut source)


    def __factorise__(self) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[Prime[T.Self], int])]:  #172 (line in Coconut source)
        """
        From the factors of the norm: an ordinary prime p that stays one gives p ** 2 there, and
        another gives one p for each of the two primes that p is the product of.
        """  #176 (line in Coconut source)

        def split(factor: (_coconut.typing.Tuple[Prime[int], int])) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, int])]:  #178 (line in Coconut source)
            (p,), k = factor  #179 (line in Coconut source)
            if p == self._ramified:  #180 (line in Coconut source)
                return [(self._root(), k),]  #181 (line in Coconut source)
            if self._stays_prime(p):  #182 (line in Coconut source)
                return [(type(self)(p, 0), k // 2),]  #183 (line in Coconut source)
            first, second = self._above(p)  #184 (line in Coconut source)
            times = _times_divides(first, self, k)  #185 (line in Coconut source)
            return [(first, times), (second, k - times)]  #186 (line in Coconut source)

        if not TYPE_CHECKING: _coconut_lazy_annotate_def(split, None, lambda: {"_coconut": lambda: _coconut, "Prime": lambda: Prime, "int": lambda: int, "T": lambda: T})  #178 (line in Coconut source)


        return [(Prime(p), k)  #189 (line in Coconut source)
            for factor in (factorise(self.norm()) if self else [])  #190 (line in Coconut source)
            for p, k in split(factor)  #191 (line in Coconut source)
            if k > 0]  #192 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #188 (line in Coconut source)

@_coconut_tco  #196 (line in Coconut source)
def _times_divides(p: T.Any, x: T.Any, most: int, k: int=0) -> int:  #196 (line in Coconut source)
    """How many times p divides x, up to the most that it can."""  #197 (line in Coconut source)
    while True:  #196 (line in Coconut source)
        if k == most:  #198 (line in Coconut source)
            return k  #199 (line in Coconut source)
        q, r = x.__quotRem__(p)  #200 (line in Coconut source)
        if r:  #201 (line in Coconut source)
            return k  #201 (line in Coconut source)
        try:  #201 (line in Coconut source)
            _coconut_tre_check_0 = _times_divides is _coconut_recursive_func_0  #201 (line in Coconut source)
        except _coconut.NameError:  #201 (line in Coconut source)
            _coconut_tre_check_0 = False  #201 (line in Coconut source)
        if not TYPE_CHECKING and _coconut_tre_check_0:  #201 (line in Coconut source)
            (p, x, most, k,) = (p, q, most, k + 1,)  #201 (line in Coconut source)
            continue  #201 (line in Coconut source)
        else:  #201 (line in Coconut source)
            return _coconut_tail_call_of(_times_divides)(p, q, most, k + 1)  #201 (line in Coconut source)
        return None  #196 (line in Coconut source)


_coconut_recursive_func_0 = _times_divides  #196 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_times_divides)  #196 (line in Coconut source)


_coconut_typevar_Q_0 = _coconut.typing.TypeVar("_coconut_typevar_Q_0", infer_variance=True)  #204 (line in Coconut source)

def primes_of(example: _coconut_typevar_Q_0) -> _coconut.typing.Iterable[Prime[_coconut_typevar_Q_0]]:  #204 (line in Coconut source)
    """All of the primes of a type, up to units, by their norms."""  #205 (line in Coconut source)
    quadratic: T.Any = example  #206 (line in Coconut source)
    kind: T.Any = type(example)  #207 (line in Coconut source)
    inert = (  #208 (line in Coconut source)
        (map)(lambda p: kind(p, 0), (filter)(quadratic._stays_prime, primes_from(2))))  #209 (line in Coconut source)
    split = (  #211 (line in Coconut source)
        (flatten)(  #215 (line in Coconut source)
        (map)(quadratic._above,  #214 (line in Coconut source)
        (filter)(lambda p: p != quadratic._ramified and not quadratic._stays_prime(p),  #213 (line in Coconut source)
        primes_from(2)))))  #212 (line in Coconut source)
    @_coconut_tco  #217 (line in Coconut source)
    def by_norm(x: T.Any) -> int:  #217 (line in Coconut source)
        return _coconut_tail_call_of(x.norm)()  #217 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(by_norm, None, lambda: {"T": lambda: T, "int": lambda: int})  #217 (line in Coconut source)


    return (map)(Prime, reiterable(_coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in  #219 (line in Coconut source)
        (lambda: (quadratic._root(),), lambda: _merge(inert, split, key=by_norm))))))  #220 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(primes_of)  #204 (line in Coconut source)
